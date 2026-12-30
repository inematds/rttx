"""Produção com um rttx.py falso: nada vai ao HeyGen, ao v3 nem à fila. Rodar: python3 tests/teste_producao.py"""
import json, os, stat, subprocess as sp, sys, tempfile, unittest
from pathlib import Path
R = Path(__file__).resolve().parent.parent
FALSO = """#!/bin/sh
echo "$1" >> "$2/chamadas.txt"
[ -f "$2/falha-$1" ] && { cat "$2/falha-$1"; exit 1; }
[ "$1" = avatar-conferir ] && { [ -f "$2/tem-avatar" ] && echo pronto || echo esperando; }
exit 0
"""


class T(unittest.TestCase):
    def setUp(self):
        self.t = Path(tempfile.mkdtemp()); self.c = self.t / 'rttx-falso'; self.c.write_text(FALSO); self.c.chmod(self.c.stat().st_mode | stat.S_IEXEC)
        self.p = self.t / 'video'; self.p.mkdir(); (self.p / 'PUBLICAR.txt').write_text('ok'); self.env = {**os.environ, 'RTTX_ESTADO': str(self.t / 'estado.json'), 'RTTX_CMD': str(self.c)}
    def prod(self, *a): return sp.run([sys.executable, str(R / 'producao/producao.py'), *a], env=self.env, capture_output=True, text=True)
    def st(self): return json.loads((self.t / 'estado.json').read_text())[str(self.p)]
    def chamadas(self): return (self.p / 'chamadas.txt').read_text().split()

    def test_caminho_feliz_e_um_envio_so(self):
        self.prod('--add', str(self.p)); self.prod(); self.prod(); self.assertEqual(self.st()['estado'], 'esperando_avatar')
        (self.p / 'tem-avatar').touch(); self.prod(); self.prod(); self.assertEqual(self.st()['estado'], 'na_fila')
        for c in ('avatar-enviar', 'montar', 'revisar', 'enviar', 'fila'): self.assertEqual(self.chamadas().count(c), 1, c)

    def test_reprovado_nao_vai_para_a_fila_e_retoma(self):
        (self.p / 'tem-avatar').touch(); (self.p / 'falha-revisar').write_text('Falhou: revisor não aprovou'); self.prod('--add', str(self.p)); self.prod()
        self.assertEqual(self.st()['estado'], 'parado'); self.assertNotIn('fila', self.chamadas()); self.assertNotIn('enviar', self.chamadas())
        (self.p / 'falha-revisar').unlink(); self.prod('--retomar', 'video'); self.prod(); self.assertEqual(self.st()['estado'], 'na_fila')
        self.assertEqual(self.chamadas().count('avatar-enviar'), 1)

    def test_sem_cota_espera(self):
        (self.p / 'falha-avatar-enviar').write_text('Falhou: COTA_DIARIA'); self.prod('--add', str(self.p)); self.prod(); self.prod()
        self.assertEqual(self.st()['estado'], 'enviar'); self.assertEqual(self.chamadas().count('avatar-enviar'), 1)

    def test_sem_autorizacao_nao_entra(self):
        (self.p / 'PUBLICAR.txt').unlink(); self.assertNotEqual(self.prod('--add', str(self.p)).returncode, 0); self.assertFalse((self.t / 'estado.json').exists())

    def test_repetido_nao_entra(self):
        self.prod('--add', str(self.p)); self.assertNotEqual(self.prod('--add', str(self.p)).returncode, 0)


unittest.main(verbosity=1)
