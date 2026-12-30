#!/usr/bin/env python3
"""Última fase do /rttx no bot: só acompanha producao/estado.json. na_fila → recibo e saída 0; parado → motivo e saída 1.
Uso: esperar.py <pasta> [intervalo em segundos]. O teto de tempo é do bot (flow.json)."""
import json, os, sys, time
from datetime import datetime
from pathlib import Path
import yaml
R = Path(__file__).resolve().parent; ESTADO = Path(os.environ.get('RTTX_ESTADO', R / 'estado.json'))
if len(sys.argv) < 2: sys.exit(__doc__)
p = Path(sys.argv[1]).resolve(); intervalo = int(sys.argv[2]) if len(sys.argv) > 2 else 60
while True:
    try: it = json.loads(ESTADO.read_text()).get(str(p))
    except (OSError, ValueError): it = {'estado': 'lendo'}
    if not it: sys.exit(f'erro: {p.name} não está na produção (producao.py --add não rodou?)')
    if it['estado'] == 'na_fila':
        pub = yaml.safe_load((p / 'ficha.yaml').read_text())['publicar']; fim = p / 'BOT-FIM.md'
        fim.write_text(f"Terminei: rttx {p.name} revisado e na fila do {pub.get('canal', 'lives1')}\nTítulo: {pub['titulo']}\nSai no próximo horário livre do canal.\n")
        print(f'pasta: {p}\nestado: na_fila\nfim: {fim}', flush=True); sys.exit(0)
    if it['estado'] == 'parado': sys.exit(f"erro: produção parou — {it.get('motivo', '')}\n(depois de corrigir: python3 producao/producao.py --retomar {p.name})")
    print(f"{datetime.now():%H:%M} {it['estado']}", flush=True); time.sleep(intervalo)
