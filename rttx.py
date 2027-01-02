#!/usr/bin/env python3
"""rttx — vídeo curto 9:16 com o Nei em cima e abertura tipo thumb.

  rttx.py novo <nome>            cria videos/<nome>/ com a ficha modelo e fala.txt
  rttx.py checar <nome>          confere fala, gancho, manchetes e texto de publicação (não gasta nada)
  rttx.py imagens <nome> [img…]  gera a abertura e as cenas que faltam (Codex, assinatura)
  rttx.py avatar <nome> [--de mp4]  envia a fala ao estúdio HeyGen uma vez e baixa; --de reaproveita um avatar pronto
  rttx.py avatar-enviar <nome> · avatar-conferir <nome>   as duas metades do avatar, para a produção do bot
  rttx.py montar <nome> [--sem-abertura]  monta entrega/<nome>.mp4 e a folha de quadros
  rttx.py revisar <nome>         medidas do arquivo + revisor independente
  rttx.py enviar <nome>          manda ao v3 para o Nei ver (uma vez por versão do arquivo)
  rttx.py fila <nome>            põe na fila do x3; exige PUBLICAR.txt com a frase do Nei
  rttx.py fazer <nome> [--de mp4]   checar → imagens + avatar → montar → revisar (não envia nem publica)

Regras do formato: PADRAO.md. Voz do Nei: ~/projetos/inema-design/regras/voz-nei.md"""
import hashlib, json, os, re, shutil, sqlite3, subprocess as sp, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
R = Path(__file__).resolve().parent; H = Path.home(); PJ = H / 'projetos'
VENV = PJ / 'inemavox/venv/bin/python'                 # tem Pillow e yaml
if Path(sys.prefix).resolve() != (PJ / 'inemavox/venv').resolve() and VENV.exists(): os.execv(VENV, [str(VENV), __file__, *sys.argv[1:]])
import yaml
from capas import ESTILOS, PEDIDO, CENA
VIDEOS = Path(os.environ.get('RTTX_VIDEOS', R / 'videos')); ELENCO = PJ / 'wifi/figuras-humanas/elenco-agnes'
ENV = {**os.environ, 'PATH': f"{H}/.npm-global/bin:{H}/.local/bin:{os.environ['PATH']}"}


def falha(m): raise SystemExit(f'Falhou: {m}')


def abre(nome):
    p = Path(nome).resolve() if '/' in nome else VIDEOS / nome
    if not (p / 'ficha.yaml').exists(): falha(f'não existe {p}/ficha.yaml')
    return p, yaml.safe_load((p / 'ficha.yaml').read_text())


def novo(nome):
    if not re.fullmatch(r'[a-z0-9-]+', nome): falha('o nome usa só minúsculas, números e hífen')
    p = VIDEOS / nome
    if p.exists(): falha(f'{p} já existe')
    for d in ('media', 'avatar', 'montagem', 'entrega'): (p / d).mkdir(parents=True)
    for a in ('ficha.yaml', 'fala.txt'): shutil.copy(R / 'modelo' / a, p / a)
    print(p)


# ---------- conferência ----------
RESSALVA = ['são estimativas', 'minha leitura', 'neste vídeo', 'raio-x', 'para contextualizar', 'divisor de águas', 'vamos resumir']


def problemas(p, f):
    e = []; fala = (p / 'fala.txt').read_text().strip(); pal = fala.split(); n = lambda s: re.sub(r'[^\wà-ú]', '', s.lower()); N = [n(x) for x in pal]
    if re.search(r'\d', fala): e.append('fala: número em algarismo; o avatar lê errado, escreva por extenso')
    if m := re.findall(r'\b(tu|teu|tua|teus|tuas|contigo)\b', fala.lower()): e.append(f'fala: usa "{m[0]}"; a fala dele é em "você" (D54)')
    if re.search(r'\bia\b', fala): e.append('fala: "ia" minúsculo; a voz lê "inteligência artificial". Use "iria"')
    if re.search(r'inema\.club', fala.lower()): e.append('fala: escreva "inema ponto club"')
    if 'inema ponto club' not in fala.lower(): e.append('fala: falta o convite "inema ponto club"')
    if m := [x for x in RESSALVA if x in fala.lower()]: e.append(f'fala: "{m[0]}" é ressalva ou texto de IA (D52, D53)')
    if not 110 <= len(pal) <= 230: e.append(f'fala: {len(pal)} palavras; o formato pede de 110 a 230 (40 a 75 s)')

    def pos(t, onde):
        if t is None: return len(N)
        if not t: return 0
        q = [n(x) for x in t.split()]; r = [i for i in range(len(N)) if N[i:i + len(q)] == q]
        if len(r) != 1: e.append(f'{onde}: "{t}" aparece {len(r)} vezes na fala; tem de aparecer uma'); return None
        return r[0]
    a = f.get('abertura') or {}
    if not a.get('gancho') or not a.get('cena'): e.append('abertura: faltam gancho e cena (a thumb do primeiro quadro)')
    else:
        g = a['gancho']
        if g != g.upper() or len(g.split()) > 5 or len(g) > 24: e.append(f'abertura: "{g}" tem de ser MAIÚSCULO, até 5 palavras e 24 letras')
        if a.get('estilo') not in ESTILOS: e.append(f'abertura: estilo tem de ser um de {", ".join(ESTILOS)}')
    if len(f.get('titulo') or []) != 3: e.append('titulo: são 3 linhas (apoio, palavra forte, explicação)')
    cs = [(c['img'], pos(c['de'], f'cena {c["img"]}')) for c in f['cenas']]; ms = [(pos(m['de'], 'manchete'), pos(m.get('ate'), 'manchete')) for m in f['manchetes']]
    if e and any(x is None for _, x in cs): return e
    if [x for _, x in cs] != sorted(x for _, x in cs) or cs[0][1] != 0: e.append('cenas: a primeira começa em "" e as outras seguem a ordem da fala')
    for i, (k, ini) in enumerate(cs):
        fim = cs[i + 1][1] if i + 1 < len(cs) else len(N)
        if not any(a is not None and b is not None and a < fim and b > ini for a, b in ms): e.append(f'cena {k}: sem manchete (crítica do Nei, 29/12)')
        if fim - ini > 26: e.append(f'cena {k}: {fim - ini} palavras na mesma imagem (uns 9 s); divida')
        if not f['cenas'][i].get('cena') and not (p / f'media/{k}.png').exists(): e.append(f'cena {k}: sem descrição e sem imagem pronta')
    for x in [a, *f['cenas']]:
        for r in x.get('ref') or []:
            if not (ELENCO / f'{r}.png').exists(): e.append(f'elenco: não existe {r}')
    pub = f.get('publicar') or {}
    if not pub.get('titulo') or len(pub['titulo']) > 100: e.append('publicar: título vazio ou com mais de 100 letras')
    if 'inema.club' not in (pub.get('descricao') or ''): e.append('publicar: a descrição tem de citar inema.club')
    if re.search(r'bill gates|gartner|mit\b|openai|anthropic|google', fala.lower()) and not re.search(r'fontes?:', (pub.get('descricao') or '').lower()): e.append('publicar: a fala cita alguém; a fonte e a ressalva vão na descrição ("Fonte: …")')
    return e


def checar(nome):
    p, f = abre(nome); e = problemas(p, f)
    if e: falha('ficha com problema\n  - ' + '\n  - '.join(e))
    print(f'{p.name}: ficha certa')


# ---------- imagens ----------
def imagens(nome, so=()):
    p, f = abre(nome); a = f['abertura']; fila = []
    arte = (a.get('arte') or 'abertura.png')[:-4]
    fila.append((arte, PEDIDO.format(gancho=a['gancho'], cena=a['cena'], estilo=ESTILOS[a['estilo']], ref='{ref}'), a.get('ref') or []))
    fila += [(c['img'], CENA.format(cena=c.get('cena', ''), ref='{ref}'), c.get('ref') or []) for c in f['cenas']]
    fila = [x for x in {x[0]: x for x in fila}.values() if (not so or x[0] in so) and not (p / f'media/{x[0]}.png').exists()]

    def gera(x):
        k, ped, refs = x; w = p / 'media/work' / k; w.mkdir(parents=True, exist_ok=True); (w / 'arte.png').unlink(missing_ok=True)
        r = 'As fotos anexadas mostram as pessoas da cena, na ordem citada: mantenha o mesmo rosto, cabelo e idade; mude roupa, pose, luz e expressão conforme a cena.\n' if refs else ''
        cmd = ['codex', 'exec', '--skip-git-repo-check', '--dangerously-bypass-approvals-and-sandbox'] + [y for z in refs for y in ('-i', str(ELENCO / f'{z}.png'))]
        try: s = sp.run(cmd + ['-'], input=ped.replace('{ref}', r), cwd=w, capture_output=True, text=True, timeout=1500, env=ENV)
        except sp.TimeoutExpired: return k, 'FALHOU: passou de 25 min'
        (w / 'codex.log').write_text(s.stdout + s.stderr)
        if not (w / 'arte.png').exists(): return k, 'FALHOU: ' + (s.stderr or s.stdout)[-200:]
        os.replace(w / 'arte.png', p / f'media/{k}.png'); return k, 'ok'
    ruins = []
    with ThreadPoolExecutor(6) as ex:
        for k, s in ex.map(gera, fila):
            print(k, s, flush=True); ruins += [k] * (s != 'ok')
    if ruins: falha(f'imagens que não saíram: {", ".join(ruins)} (Codex falhou: parar e avisar o Nei, sem trocar de gerador)')
    print(f'{p.name}: imagens prontas ({len(fila)} novas)')


# ---------- avatar ----------
def avatar_enviar(nome):
    """um envio ao estúdio, nunca repetido; devolve na hora com avatar/video_id.txt gravado"""
    p, f = abre(nome); av = p / 'avatar'; log = av / 'envio.log'; vid = av / 'video_id.txt'
    if (av / 'avatar.mp4').exists() or vid.exists(): return
    checar(nome)
    if log.exists(): falha('já houve um envio ao estúdio sem id (avatar/envio.log). Confira no HeyGen antes; nunca reenviar às cegas')
    ok = av / 'APROVADO_HEYGEN'
    if not ok.exists(): ok.write_text('Regra do Nei de 12/11/2026: criar avatar pelo estúdio (assinatura) não precisa de permissão.\n')
    shutil.copy(p / 'fala.txt', av / 'fala-enviada.txt')
    with open(log, 'w') as lg: sp.run(['node', 'engine/heygen-studio.mjs', '--titulo', f'RTTX-{p.name}', '--fala-arquivo', str(av / 'fala-enviada.txt'), '--perfil', str(H / '.cache/inemaccbot/perfil-heygen'), '--template', 'TEMPLATE-AVATAR16'], cwd=PJ / 'explicavideos', env={**ENV, 'DISPLAY': ':99'}, stdout=lg, stderr=sp.STDOUT, timeout=12000)
    t = log.read_text(); m = re.search(r'create-v4/([0-9a-f]{32})', t)
    if c := re.search(r'ERRO: (COTA_DIARIA|TETO_LOTE)', t):   # sem cota do HeyGen ou teto de lote: nada foi enviado, pode tentar depois
        log.rename(av / f'envio-cota-{int(log.stat().st_mtime)}.log'); falha(f'{c[1]}: o estúdio está sem cota para este envio; nada foi enviado')
    if not m or 'ERRO:' in t: falha('o estúdio não confirmou o envio (avatar/envio.log)')
    vid.write_text(m[1])


def avatar_baixar(nome, minutos=290):
    """espera até `minutos` e baixa; True quando o avatar está na pasta"""
    p, _ = abre(nome); av = p / 'avatar'; mp4 = av / 'avatar.mp4'
    if mp4.exists(): return True
    r = sp.run(['node', 'engine/heygen-estudio-baixar.mjs', '--id', (av / 'video_id.txt').read_text().strip(), '--saida', str(mp4), '--minutos', str(minutos), '--intervalo', '60'], cwd=PJ / 'explicavideos', env={**ENV, 'DISPLAY': ':99'}, capture_output=True, text=True)
    (av / 'baixar.log').write_text(r.stdout + r.stderr); return mp4.exists()


def avatar(nome, de=None):
    p, f = abre(nome); av = p / 'avatar'; mp4 = av / 'avatar.mp4'
    if mp4.exists(): print('avatar já existe'); return
    if de: shutil.copy(de, mp4); (av / 'ORIGEM.txt').write_text(f'Reaproveitado de {de} (nenhum envio novo ao HeyGen).\n'); return
    avatar_enviar(nome)
    if not avatar_baixar(nome): falha('avatar não baixou: ' + (av / 'baixar.log').read_text()[-300:])


def tempos(p):
    """tempo de cada palavra pelo Whisper da casa (o mesmo caminho do r7ex)"""
    arq = p / 'montagem/palavras.json'
    if arq.exists() and arq.stat().st_mtime >= (p / 'avatar/avatar.mp4').stat().st_mtime: return
    sys.path.insert(0, str(PJ / 'r7ex/r7ex')); import whisper as W
    ws = W.transcrever(p / 'avatar/avatar.mp4', p / 'montagem/whisper', palavras=True)
    arq.write_text(json.dumps([((w.get('word') or w.get('text')).strip(), w['start'], w['end']) for w in ws], ensure_ascii=False))


# ---------- montagem e revisão ----------
def montar(nome, abertura=True):
    from montar import Montagem
    p, f = abre(nome); checar(nome); tempos(p); m = Montagem(p, f, abertura); out = p / f'entrega/{p.name}.mp4'
    print('ouvida diferente:', m.diferente or 'nada'); m.render(out); m.folha(out, p / 'montagem/folha.png')
    print(f'{out} · {m.dur:.2f} s · abertura até {m.T:.2f} s · legenda até {m.larg_leg} px\nolhe {p}/montagem/folha.png')


def sha(a): return hashlib.sha256(a.read_bytes()).hexdigest()


def revisar(nome):
    from montar import duracao
    p, f = abre(nome); out = p / f'entrega/{p.name}.mp4'; j = json.loads(sp.check_output(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,width,height', '-of', 'json', str(out)]))['streams']; e = []
    v = next(s for s in j if s['codec_type'] == 'video')
    if (v['width'], v['height']) != (1080, 1920): e.append('tamanho diferente de 1080x1920')
    if not any(s['codec_type'] == 'audio' for s in j): e.append('sem áudio')
    if abs(duracao(out) - duracao(p / 'avatar/avatar.mp4')) > .2: e.append('duração diferente da do avatar')
    vol = float(re.search(r'mean_volume: (-?[\d.]+)', sp.run(['ffmpeg', '-i', str(out), '-af', 'volumedetect', '-vn', '-f', 'null', '-'], capture_output=True, text=True).stderr)[1])
    if not -24 < vol < -10: e.append(f'volume médio {vol} dB')
    if e: falha('; '.join(e))
    ped = ('Revisão final de um vídeo curto em português, já aprovado pelo dono. Regra dele: nas redes vale o choque e a informação direta; a manchete provoca e a fala esclarece; fonte e ressalva ficam só na descrição. '
           'NÃO opine sobre estilo, tom, exagero ou número redondo. Aponte SÓ: erro de português, erro de grafia na tela (confira letra por letra o gancho da abertura), texto cobrindo rosto ou cortado, fato falso ou fala inventada atribuída a alguém que a descrição não esclareça. '
           f'A imagem é a folha de quadros, em ordem. Responda na 1ª linha APROVADO ou REPROVADO e depois no máximo 5 linhas.\n\nGANCHO DA ABERTURA: {f["abertura"]["gancho"]}\n\nTÍTULO:\n{f["publicar"]["titulo"]}\n\nDESCRIÇÃO:\n{f["publicar"]["descricao"]}\n\nFALA (já gravada, não muda):\n{(p / "fala.txt").read_text()}')
    r = sp.run(['python3', str(PJ / 'wifi/scripts/revisor.py'), '--autor', 'claude', '--pasta', str(p), '-i', 'montagem/folha.png', '--timeout', '170', '--estado', 'montagem/revisao.json'], input=ped, capture_output=True, text=True, cwd=p, env=ENV)
    (p / 'montagem/revisao.txt').write_text(r.stdout); (p / 'montagem/revisao.sha').write_text(sha(out))
    print(f'medidas certas ({vol} dB) · revisor (saída {r.returncode}):\n{r.stdout.strip() or r.stderr[-300:]}')
    if not re.match(r'\W*APROVADO', r.stdout): falha('revisor não aprovou: corrija, ou escreva em RESSALVA.txt por que segue, e registre em wifi/scripts/revisor-nota.py')


def enviar(nome):
    p, f = abre(nome); out = p / f'entrega/{p.name}.mp4'; reg = p / 'entrega/ENVIADO.txt'; h = sha(out)
    if reg.exists() and h in reg.read_text(): falha('este arquivo já foi ao v3')
    if out.stat().st_size > 48e6: falha('mais de 48 MB')
    r = sp.run([str(PJ / 'wifi/scripts/envia-v3-arquivo.sh'), str(out), f'rttx · {f["publicar"]["titulo"]}. Para você ver, nada publicado.'], capture_output=True, text=True)
    print(r.stdout.strip())
    if 'HTTP 200' not in r.stdout: falha('o v3 não confirmou')
    with open(reg, 'a') as a: a.write(f'{r.stdout.strip()} · {h}\n')


def fila(nome):
    p, f = abre(nome); out = p / f'entrega/{p.name}.mp4'; pub = f['publicar']; canal = pub.get('canal', 'lives1'); ok = p / 'PUBLICAR.txt'
    if not ok.exists(): falha('falta PUBLICAR.txt com a frase do Nei mandando publicar este vídeo')
    if (p / 'entrega/x3.txt').exists(): falha('já está na fila (entrega/x3.txt)')
    rev = p / 'montagem/revisao.txt'
    if not rev.exists() or (p / 'montagem/revisao.sha').read_text() != sha(out): falha('este arquivo ainda não foi revisado')
    if not re.match(r'\W*APROVADO', rev.read_text()) and not (p / 'RESSALVA.txt').exists(): falha('revisor reprovou e não há RESSALVA.txt')
    con = sqlite3.connect(f'file:{PJ}/yt-pub-x3/data/x3.db?mode=ro', uri=True)
    if con.execute("SELECT 1 FROM itens i JOIN entregas e ON e.item_id=i.id WHERE i.canal=? AND i.titulo=? AND e.status<>'ignorado'", (canal, pub['titulo'])).fetchone(): falha('já existe vídeo com este título no canal; use outro')
    r = sp.run(['./yt-pub-x3', 'enviar-arquivo', str(out), '--canal', canal, '--titulo', pub['titulo'], '--descricao', pub['descricao'], '--tags', pub.get('tags', 'inteligência artificial,INEMA,Nei Maldaner'), '--origem', f'rttx/{p.name}-{canal}'], cwd=PJ / 'yt-pub-x3', capture_output=True, text=True)
    print((r.stdout + r.stderr).strip())
    if 'na fila: item' not in r.stdout: falha('o x3 não confirmou')
    (p / 'entrega/x3.txt').write_text(r.stdout)


def fazer(nome, de=None):
    checar(nome)
    with ThreadPoolExecutor(2) as ex:
        a, b = ex.submit(imagens, nome), ex.submit(avatar, nome, de); a.result(); b.result()
    montar(nome); revisar(nome); print('Terminei: olhe a folha de quadros e depois `enviar`')


def main(a):
    if len(a) < 2: sys.exit(__doc__)
    de = a[a.index('--de') + 1] if '--de' in a else None; c, n = a[0], a[1]
    if c == 'imagens': imagens(n, a[2:])
    elif c in ('avatar', 'fazer'): globals()[c](n, de)
    elif c == 'avatar-enviar': avatar_enviar(n); print('enviado')
    elif c == 'avatar-conferir': print('pronto' if avatar_baixar(n, 2) else 'esperando')
    elif c == 'montar': montar(n, '--sem-abertura' not in a)
    elif c in ('novo', 'checar', 'revisar', 'enviar', 'fila'): globals()[c](n)
    else: sys.exit(__doc__)


if __name__ == '__main__': main(sys.argv[1:])
