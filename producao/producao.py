#!/usr/bin/env python3
"""Produção do /rttx no inemaccbot: leva um vídeo com ficha pronta até a fila do canal, sem ninguém no meio.

  producao.py --add <pasta>        entra na produção (exige PUBLICAR.txt com o pedido do Nei)
  producao.py                      uma rodada (o timer rttx-producao chama a cada 5 min)
  producao.py --status
  producao.py --retomar <nome>     depois de consertar o que parou

enviar (imagens + envio do avatar) → esperando_avatar → montar → revisar → publicar (v3 e fila) → na_fila; erro → parado.
O avatar é enviado uma vez só. Estúdio sem cota: tenta de novo em 30 min. Reprovado pelo revisor nunca vai para a fila."""
import fcntl, json, os, subprocess as sp, sys, time
from datetime import datetime
from pathlib import Path
R = Path(__file__).resolve().parent.parent
ESTADO = Path(os.environ.get('RTTX_ESTADO', R / 'producao/estado.json')); CMD = os.environ.get('RTTX_CMD', str(R / 'rttx.py'))
TETO_AVATAR_H, ESPERA_S, TENTATIVAS = 24, 1800, 3
PASSAGEIRO = ('COTA_DIARIA', 'TETO_LOTE', 'sem cota', 'out of memory', 'Cannot allocate', 'gpu ocupada', 'tempo esgotado')
agora = lambda: datetime.now().strftime('%Y-%m-%d %H:%M')


class Estado:
    """abre, muda e grava o estado sem duas rodadas se atropelarem"""
    def __enter__(self):
        self.t = open(str(ESTADO) + '.lock', 'w'); fcntl.flock(self.t, fcntl.LOCK_EX)
        self.d = json.loads(ESTADO.read_text()) if ESTADO.exists() else {}; return self.d
    def __exit__(self, e, *_):
        if not e: tmp = Path(str(ESTADO) + '.tmp'); tmp.write_text(json.dumps(self.d, ensure_ascii=False, indent=1)); tmp.replace(ESTADO)
        self.t.close()


def muda(k, st, **x):
    with Estado() as d: d[k] = {**{a: b for a, b in d[k].items() if a not in ('tentar_apos', 'tentativas', 'motivo')}, 'estado': st, 'desde': agora(), **x}
    print(f'{agora()} {Path(k).name}: {st}' + (f" — {x['motivo']}" if 'motivo' in x else ''), flush=True)


def roda(c, k, teto):
    try: r = sp.run([CMD, c, k], capture_output=True, text=True, timeout=teto, env={**os.environ, 'HEYGEN_PEDIDO_DIRETO': '1'}); rc, out = r.returncode, (r.stdout + r.stderr).strip()
    except sp.TimeoutExpired: rc, out = 124, f'tempo esgotado em {c}'
    with open(Path(k) / 'producao.log', 'a') as a: a.write(f'\n=== {agora()} {c} (rc {rc})\n{out}\n')
    return rc, out


def erro(k, it, c, out):
    cota = 'COTA_DIARIA' in out or 'sem cota' in out; n = it.get('tentativas', 0) + (not cota)
    if any(x in out for x in PASSAGEIRO) and n <= TENTATIVAS:
        with Estado() as d: d[k].update(tentativas=n, tentar_apos=time.time() + ESPERA_S)
        print(f'{agora()} {Path(k).name}: {c} de novo em {ESPERA_S // 60} min', flush=True)
    else: muda(k, 'parado', motivo=f'{c}: {out[-500:]}', parou_em=it['estado'])


def passo(k, it):
    """avança um passo; True se andou"""
    st = it['estado']
    if time.time() < it.get('tentar_apos', 0): return False
    if st == 'enviar':
        for c, teto in (('imagens', 5400), ('avatar-enviar', 12600)):
            rc, out = roda(c, k, teto)
            if rc: erro(k, it, c, out); return False
        muda(k, 'esperando_avatar'); return True
    if st == 'esperando_avatar':
        rc, out = roda('avatar-conferir', k, 900)
        if not rc and out.splitlines()[-1:] == ['pronto']: muda(k, 'montar'); return True
        if (datetime.now() - datetime.strptime(it['desde'], '%Y-%m-%d %H:%M')).total_seconds() > TETO_AVATAR_H * 3600:
            muda(k, 'parado', motivo=f'o HeyGen não entregou o avatar em {TETO_AVATAR_H} h (procure RTTX-{Path(k).name} no estúdio)', parou_em=st)
        return False
    seg = {'montar': ('montar', 3600, 'revisar'), 'revisar': ('revisar', 900, 'publicar')}
    if st in seg:
        c, teto, prox = seg[st]; rc, out = roda(c, k, teto)
        if rc: erro(k, it, c, out); return False
        muda(k, prox); return True
    if st == 'publicar':
        if not it.get('enviado_v3'):
            rc, out = roda('enviar', k, 900)
            if rc and 'já foi ao v3' not in out: erro(k, it, 'enviar', out); return False
            with Estado() as d: d[k]['enviado_v3'] = True
        rc, out = roda('fila', k, 300)
        if rc and 'já está na fila' not in out: erro(k, it, 'fila', out); return False
        muda(k, 'na_fila'); return True
    return False


def rodada():
    trava = open(str(ESTADO) + '.rodada', 'w')
    try: fcntl.flock(trava, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError: return print('outra rodada trabalhando')
    with Estado() as d: ks = [k for k, v in d.items() if v['estado'] not in ('na_fila', 'parado')]
    for k in ks:
        while True:
            with Estado() as d: it = dict(d[k])
            if not passo(k, it): break


def main(a):
    if not a: return rodada()
    if a[0] == '--status':
        with Estado() as d: print('\n'.join(f"{v['estado']:17} {v['desde']}  {Path(k).name}  {v.get('motivo', '')[:160]}" for k, v in d.items()) or 'vazia'); return
    if len(a) < 2: sys.exit(__doc__)
    if a[0] == '--add':
        p = Path(a[1]).resolve()
        if not (p / 'PUBLICAR.txt').exists(): sys.exit('Falhou: falta PUBLICAR.txt com o pedido do Nei')
        r = sp.run([CMD, 'checar', str(p)], capture_output=True, text=True)
        if r.returncode: sys.exit((r.stdout + r.stderr).strip())
        with Estado() as d:
            if str(p) in d: sys.exit(f"Falhou: {p.name} já está na produção ({d[str(p)]['estado']})")
            d[str(p)] = {'estado': 'enviar', 'desde': agora()}
        return print(f'na produção: {p}')
    if a[0] == '--retomar':
        with Estado() as d: k = next((k for k in d if Path(k).name == a[1]), None); it = dict(d.get(k) or {})
        if it.get('estado') != 'parado': sys.exit(f'Falhou: {a[1]} não está parado')
        return muda(k, it['parou_em'])
    sys.exit(__doc__)


if __name__ == '__main__': main(sys.argv[1:])
