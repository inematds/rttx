"""montar.py — a montagem do rttx: abertura tipo thumb, título no topo, o Nei em cima, imagem com manchete embaixo, legenda na emenda."""
import difflib, json, math, re, subprocess as sp
from multiprocessing import Pool
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
NY, NH = 330, 710; PY = NY + NH; PH = H - PY          # Nei 330–1040, imagem 1040–1920
BASE_TX = 1530                                        # nenhum texto abaixo disto: o app cobre os 20% de baixo (inema-design/video/style.md)
FIO = 22                                              # fio branco que divide o Nei da cena
IH = 720                                              # a cena 3:2 inteira, colada no fio: rosto acima da manchete; embaixo some no preto
LEG, LEG_Y, LEG_W = 86, PY - 58, 940                  # legenda D55 (inema-design/video/legenda.md)
AB_NH, AB_FADE, AB_ARTE = 800, 230, 300               # abertura: Nei 0–800 dissolvendo na arte, que começa em 300
AB_MIN, AB_MAX = 3.0, 5.5                             # a capa fica até o fim da 1ª frase, nunca menos de 3 s (D17, D30)
FD = Path.home() / '.local/share/fonts'
ANTON, MONT = str(FD / 'Anton-Regular.ttf'), str(FD / 'Montserrat-Black-full.ttf')
COR = {'amarelo': (250, 204, 21), 'branco': (255, 255, 255), 'vermelho': (255, 59, 47)}
PRETO = (12, 12, 16)
norma = lambda s: re.sub(r'[^\wà-ú]', '', s.lower())
ff = lambda *a, **k: sp.check_call(['ffmpeg', '-v', 'error', '-y', *map(str, a)], **k)


def duracao(p):
    return float(sp.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)]))


def fonte(arq, s, t, larg):
    f = ImageFont.truetype(arq, s)
    while f.getlength(t) > larg:
        s -= 2; f = ImageFont.truetype(arq, s)
    return f


class Montagem:
    def __init__(self, pasta, ficha, abertura=True):
        self.p = Path(pasta).resolve(); self.f = ficha; self.o = self.p / 'montagem'; self.o.mkdir(exist_ok=True)
        self.av = self.p / 'avatar/avatar.mp4'
        self.tx = (self.p / 'fala.txt').read_text().split(); self.N = [norma(x) for x in self.tx]
        self.dur = duracao(self.av); self._tempos()
        self.G = [(c['img'], self.em(c['de'])) for c in ficha['cenas']]
        self.F = [self.G[i + 1][1] if i + 1 < len(self.G) else self.dur for i in range(len(self.G))]
        self.X = [(self.em(m['de']), self.em(m.get('ate')), self._bloco(m['linhas'])) for m in ficha['manchetes']]
        g = Image.new('L', (1, PH)); g.putdata([int(150 * min(1, max(0, (y - PH * .3) / (PH * .4)))) for y in range(PH)])
        self.sombra = Image.merge('RGBA', [Image.new('L', (W, PH), 0)] * 3 + [g.resize((W, PH))])
        fio = Image.new('RGBA', (W, PH), (0, 0, 0, 0)); d = ImageDraw.Draw(fio); d.rectangle((0, 0, W, FIO - 1), fill=(255, 255, 255, 255))
        for k in range(40): d.line((0, FIO + k, W, FIO + k), fill=(0, 0, 0, int(170 * (1 - k / 40) ** 1.5)))
        self.fio = fio
        g = Image.new('L', (1, IH)); g.putdata([min(255, (IH - y) * 255 // 170) for y in range(IH)]); self.some = g.resize((W, IH))
        self.B = {}
        for k, _ in self.G:
            i = Image.open(self.p / f'media/{k}.png').convert('RGB'); r = max(W / i.width, IH / i.height) * 1.06
            self.B[k] = i.resize((round(i.width * r), round(i.height * r)), Image.LANCZOS)
        self.T = self._fim_abertura() if abertura and ficha.get('abertura') else 0
        self._fundo(); self._legenda()

    # ---------- tempo das palavras ----------
    def _tempos(self):
        wh = json.loads((self.p / 'montagem/palavras.json').read_text()); tx, N = self.tx, self.N
        tm = [None] * len(tx); m = difflib.SequenceMatcher(None, N, [norma(x[0]) for x in wh], autojunk=False)
        for a, b, k in m.get_matching_blocks():
            for i in range(k): tm[a + i] = (wh[b + i][1], wh[b + i][2])
        self.diferente = [(' '.join(tx[a:b]), ' '.join(w[0] for w in wh[c:e])) for op, a, b, c, e in m.get_opcodes() if op != 'equal']
        i = 0
        while i < len(tm):                            # palavra que o Whisper escreveu diferente: divide o vão
            if tm[i] is None:
                j = i
                while j < len(tm) and tm[j] is None: j += 1
                a = tm[i - 1][1] if i else 0; b = tm[j][0] if j < len(tm) else self.dur
                for k in range(i, j): tm[k] = (a + (b - a) * (k - i) / (j - i), a + (b - a) * (k - i + 1) / (j - i))
                i = j
            else: i += 1
        self.tm = tm

    def em(self, trecho):
        """segundo em que o trecho da fala começa; '' = início; None = fim"""
        if trecho is None: return self.dur + 1
        if not trecho: return 0
        q = [norma(x) for x in trecho.split()]; r = [i for i in range(len(self.N)) if self.N[i:i + len(q)] == q]
        if len(r) != 1: raise SystemExit(f'"{trecho}" aparece {len(r)} vezes na fala; tem de aparecer uma')
        return self.tm[r[0]][0]

    def _fim_abertura(self):
        ate = self.f['abertura'].get('ate')
        if ate: return min(self.em(ate), AB_MAX)
        pausas = [(self.tm[i + 1][0], w) for i, w in enumerate(self.tx[:-1]) if re.search(r'[.!?:,]"?$', w) and AB_MIN <= self.tm[i + 1][0] <= AB_MAX]
        frase = [t for t, w in pausas if not re.search(r',"?$', w)]
        if frase: return frase[0]                     # fim de frase; sem ele, a última vírgula da janela
        if pausas: return pausas[-1][0]
        return AB_MIN

    # ---------- peças ----------
    def _fundo(self):
        im = Image.new('RGB', (W, H), PRETO); d = ImageDraw.Draw(im)
        for (t, s, c), y in zip(self.f['titulo'], (70, 184, 290)):
            d.text((W // 2, y), t, font=fonte(ANTON, s, t, 1000), fill=COR[c], anchor='mm')
        im.save(self.o / 'fundo.png')

    def _bloco(self, linhas):
        fs = [(t, fonte(ANTON, s, t, 1000), COR[c]) for t, s, c in linhas]; hs = [f.getbbox(t)[3] - f.getbbox(t)[1] for t, f, c in fs]
        y = BASE_TX - PY - sum(hs) - 24 * (len(hs) - 1); pos = []
        for (t, f, c), h in zip(fs, hs): pos.append((t, f, c, y - f.getbbox(t)[1])); y += h + 24
        s = Image.new('RGBA', (W, PH), (0, 0, 0, 0)); x = lambda f, t: (W - f.getlength(t)) / 2
        for t, f, c, yy in pos: ImageDraw.Draw(s).text((x(f, t), yy), t, font=f, fill=(0, 0, 0, 255), stroke_width=16, stroke_fill=(0, 0, 0, 255))
        s = s.filter(ImageFilter.GaussianBlur(14))
        for t, f, c, yy in pos: ImageDraw.Draw(s).text((x(f, t), yy), t, font=f, fill=c + (255,), stroke_width=4, stroke_fill=(0, 0, 0, 255))
        return s

    def _quadro(self, i, t):
        k, a = self.G[i]; b = self.B[k]; z = 1 + .05 * min(1, max(0, (t - a) / max(self.F[i] + .4 - a, 1)))   # 5% na cena toda, um sentido só
        cw, ch = W * 1.05 / z, IH * 1.05 / z
        q = b.transform((W, IH), Image.AFFINE, (cw / W, 0, (b.width - cw) / 2, 0, ch / IH, (b.height - ch) * .4), Image.BICUBIC)
        s = Image.new('RGB', (W, PH), PRETO); s.paste(q, (0, FIO), self.some); return s

    def painel(self, t):
        G = self.G; i = max(j for j, (k, a) in enumerate(G) if t >= a or j == 0); q = self._quadro(i, t)
        if i and t - G[i][1] < .12: q = Image.blend(self._quadro(i - 1, t), q, (t - G[i][1]) / .12)   # curta: 0,4 s misturava dois rostos
        q = q.convert('RGBA'); com = [(a, p) for a, b, p in self.X if a <= t < b]
        if com:
            a, p = com[-1]; l = min(1, (t - a) / .2) if a else 1; q = Image.alpha_composite(q, self.sombra)
            if l < 1:
                r_, g_, b_, al = p.split(); p = Image.merge('RGBA', (r_, g_, b_, al.point(lambda x: int(x * l))))
            q = Image.alpha_composite(q, p)
        return Image.alpha_composite(q, self.fio).convert('RGB')

    def _legenda(self):
        tx, tm = self.tx, self.tm; pal = []; k = 0
        while k < len(tx):
            if norma(tx[k]) == 'inema' and k + 2 < len(tx) and norma(tx[k + 1]) == 'ponto':
                pal.append(('INEMA.CLUB', tm[k][0], tm[k + 2][1], True)); k += 3
            elif [norma(x) for x in tx[k:k + 3]] == ['xis', 'quatro', 'vê']:      # nome falado por extenso, escrito como sigla
                pal.append(('X4V' + re.sub(r'\w', '', tx[k + 2]), tm[k][0], tm[k + 2][1], bool(re.search(r'[.!?,:]"?$', tx[k + 2])))); k += 3
            elif [norma(x) for x in tx[k:k + 4]] == ['erre', 'tê', 'tê', 'xis']:
                pal.append(('RTTX' + re.sub(r'\w', '', tx[k + 3]), tm[k][0], tm[k + 3][1], bool(re.search(r'[.!?,:]"?$', tx[k + 3])))); k += 4
            else: pal.append((tx[k], *tm[k], bool(re.search(r'[.!?,:]"?$', tx[k])))); k += 1
        ts = lambda t: f'{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}'
        lim = lambda s: s if s == 'INEMA.CLUB' else re.sub(r'[.,:"]+$|^"', '', s).upper()
        FL = ImageFont.truetype(MONT, round(LEG / 1.219)); larg = lambda q: FL.getlength(' '.join(lim(x[0]) for x in q)) + 16
        gr, gg = [], []
        for p in pal:
            if gg and larg(gg + [p]) > LEG_W: gr.append(gg); gg = []
            gg.append(p)
            if len(gg) == 3 or p[3]: gr.append(gg); gg = []
        if gg: gr.append(gg)
        self.larg_leg = round(max(map(larg, gr)))
        ass = (f'[Script Info]\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: 2\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\n'
               f'Style: L,Montserrat Black,{LEG},&H00FFFFFF,&H00000000,&H00000000,0,1,8,0,5,40,40,0\n[Events]\nFormat: Layer,Start,End,Style,Text\n')
        for gi, q in enumerate(gr):
            if q[0][1] < self.T - .05: continue       # na abertura só existe o gancho da arte
            fg = gr[gi + 1][0][1] if gi + 1 < len(gr) else self.dur
            for i, p in enumerate(q):
                a = p[1]; b = q[i + 1][1] if i + 1 < len(q) else min(fg, p[2] + .5)
                ass += f"Dialogue: 0,{ts(a)},{ts(max(b, a + .05))},L,{{\\pos({W // 2},{LEG_Y})}}" + ' '.join((r'{\c&H80DE4A&}' + lim(x[0]) + r'{\c&HFFFFFF&}') if j == i else lim(x[0]) for j, x in enumerate(q)) + '\n'
        (self.o / 'legenda.ass').write_text(ass)

    # ---------- abertura ----------
    def arte_abertura(self):
        a = Image.open(self.p / 'media' / (self.f['abertura'].get('arte') or 'abertura.png')).convert('RGB')
        ah = H - AB_ARTE; r = max(W / a.width, ah / a.height); a = a.resize((round(a.width * r), round(a.height * r)), Image.LANCZOS)
        x = (a.width - W) // 2; a = a.crop((x, 0, x + W, ah))
        im = Image.new('RGB', (W, H), PRETO); m = Image.new('L', (1, ah)); m.putdata([min(255, y * 255 // 160) for y in range(ah)])
        im.paste(a, (0, AB_ARTE), m.resize((W, ah))); return im

    def quadro_abertura(self, i):
        t = i / FPS; z = 1 + .04 * t / self.T + .035 * math.exp(-((t - .13) / .07) ** 2)   # pancada na entrada e empurrão lento
        b = self._arte; cw, ch = W / z, H / z
        return b.transform((W, H), Image.AFFINE, (cw / W, 0, (W - cw) / 2, 0, ch / H, (H - ch) * .6), Image.BICUBIC)

    def video_abertura(self):
        self._arte = self.arte_abertura(); n = math.ceil(self.T * FPS) + 2; arq = self.o / 'abertura.mkv'
        m = Image.new('L', (1, AB_NH)); m.putdata([255 if y < AB_NH - AB_FADE else round(255 * (.5 + .5 * math.cos(math.pi * (y - AB_NH + AB_FADE) / AB_FADE))) for y in range(AB_NH)])
        m.resize((W, AB_NH)).save(self.o / 'mascara.png')
        e = sp.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '8', '-preset', 'veryfast', '-pix_fmt', 'yuv444p', str(arq)], stdin=sp.PIPE)
        for i in range(n): e.stdin.write(self.quadro_abertura(i).tobytes())
        e.stdin.close(); assert e.wait() == 0
        return arq

    # ---------- saída ----------
    @property
    def nei(self): return f'fps={FPS},crop=1643:1080:300:0,scale={W}:{NH},setsar=1'

    def render(self, out, cpus=5):
        fc = f"[1:v]loop=-1:1[bg];[bg][0:v]overlay=0:{PY}:shortest=1[a];"
        ent = ['-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{PH}', '-r', str(FPS), '-i', '-', '-framerate', str(FPS), '-i', self.o / 'fundo.png', '-i', self.av]
        if self.T:
            lw = round(W * 1080 / AB_NH / 2) * 2; x = 1115 - lw // 2          # 1115 = centro do rosto no template do estúdio
            ent += ['-i', self.video_abertura(), '-loop', '1', '-framerate', str(FPS), '-i', self.o / 'mascara.png']; on = f"enable='lt(t,{self.T:.3f})'"
            fc += (f"[2:v]split[n1][n2];[n1]{self.nei}[n];[a][n]overlay=0:{NY}:shortest=1[b0];[b0][3:v]overlay=0:0:eof_action=pass:{on}[b1];"
                   f"[n2]fps={FPS},crop={lw}:1080:{x}:0,scale={W}:{AB_NH},setsar=1,format=yuva444p[ng];[4:v]format=gray[mk];[ng][mk]alphamerge=shortest=1[ny];[b1][ny]overlay=0:0:eof_action=pass:{on}[b];")
        else: fc += f"[2:v]{self.nei}[n];[a][n]overlay=0:{NY}:shortest=1[b];"
        fc += f"[b]ass={self.o}/legenda.ass:fontsdir={FD}[v];[2:a]loudnorm=I=-14:TP=-1.5:LRA=11[s]"
        e = sp.Popen(['ffmpeg', '-v', 'error', '-y', *map(str, ent), '-filter_complex', fc, '-map', '[v]', '-map', '[s]', '-t', str(self.dur), '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
                      '-threads', '5', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '48000', '-b:a', '160k', '-movflags', '+faststart', str(out)], stdin=sp.PIPE)
        global _M; _M = self
        with Pool(cpus) as P:
            for b in P.imap(_bytes, range(int(self.dur * FPS) + 2), chunksize=8):
                try: e.stdin.write(b)
                except BrokenPipeError: break
            P.terminate()
        try: e.stdin.close()
        except BrokenPipeError: pass
        if e.wait(): raise SystemExit('o ffmpeg falhou na montagem')

    def folha(self, video, out, extra=()):
        """um quadro por cena (a 80% dela) + a abertura em 0 s e 1 s, tirados do vídeo pronto"""
        ts = [0, 1] * bool(self.T) + [t for t in (min(a + (f - a) * .8, self.dur - .2) for (k, a), f in zip(self.G, self.F)) if t > self.T]
        with Pool(6) as P: ims = P.starmap(_quadro_de, [(str(video), t) for t in ts])
        c = 6; w, h = ims[0].size; S = Image.new('RGB', (w * c, h * ((len(ims) + c - 1) // c)))
        for i, x in enumerate(ims): S.paste(x, (w * (i % c), h * (i // c)))
        S.save(out)


def _bytes(i): return _M.painel(i / FPS).tobytes()


def _quadro_de(video, t):
    r = sp.check_output(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', video, '-frames:v', '1', '-vf', 'scale=360:640', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
    return Image.frombytes('RGB', (360, 640), r)
