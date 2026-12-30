# Playbook: from empty folder to finished video

**[Português](PLAYBOOK.md) · [English](PLAYBOOK.en.md) · [Español](PLAYBOOK.es.md)** · [README](README.en.md) · [Guide](https://inematds.github.io/rttx/guia/en/)

## 1. What you are going to build

An engine that turns a text spec sheet into a short vertical video (1080x1920, 40 to 75 seconds), with a full-screen opening, you on screen, a scene, a headline and captions. It runs when you call it and only publishes with your written authorization.

```
topic → fala.txt + ficha.yaml → checar ─┬→ images (opening + scenes) ─┐
                                        └→ avatar or your video ──────┴→ montar → revisar → you watch → PUBLICAR.txt → queue
```

## 2. Before you start

- Tested on Linux, with Python 3.12.3 and ffmpeg 6.1.1, on 30/12/2026.
- Pillow and PyYAML in Python; Anton and Montserrat Black fonts in `~/.local/share/fonts`, named `Anton-Regular.ttf` and `Montserrat-Black-full.ttf`.
- Claude Code or Codex, through your subscription.
- A video of yourself in 1920x1080 or an avatar that is yours. The kit is free; check subscription prices on the official websites.

## 3. The final tree

```
rttx/
├── rttx.py            the command: novo, checar, imagens, avatar, montar, revisar, enviar, fila, fazer
├── montar.py          the assembly: screen measurements, opening, captions
├── capas.py           the image requests: opening in 5 styles and scenes
├── PADRAO.md          the format rules and the adjustments table
├── COMO-PEDIR.md      request examples
├── modelo/            blank ficha.yaml and fala.txt
├── skill/SKILL.md     teaches the AI to use the kit
└── videos/<nome>/     fala.txt, ficha.yaml, media/, avatar/, montagem/, entrega/ (outside git)
```

## 4. Steps

### Step 1. Write the standard before the program

🧠 you · Note down what each part of the screen does. Without this, the AI invents a new format for every video.

Prompt:

> Create PADRAO.md for 1080x1920 vertical videos. Full-screen opening with a hook of up to 5 words, lasting until the first pause in the speech between 3 and 5.5 s. After that: title from 0 to 330 px, person from 330 to 1040, a 22 px white line, scene with the headline at the bottom. No text below 1530 px. End with an "Adjustments" table: date, how it was, how it is now, why.

Check: `grep -c "1530" PADRAO.md` → 1 or more.

### Step 2. Create the spec sheet

🤖 AI · A video is a text file, not a new program. Each scene starts at an excerpt of the speech (`de`), not at a second on the clock. That way, the speech can change pace without breaking the video.

```yaml
abertura:
  gancho: THIS IS A HOLDUP
  estilo: tarja
  cena: "A single subject, huge, with extreme emotion."
titulo:
- [HAVE YOU EVER BEEN, 80, branco]
- ["ROBBED?", 150, amarelo]
- [AI ALREADY WARNED, 58, branco]
cenas:
- {de: "", img: cena1, cena: "Real place, the scene's lighting, one emotion."}
manchetes:
- {de: "", ate: null, linhas: [[IT WARNED, 150, amarelo]]}
```

The complete template is in `modelo/ficha.yaml`.

Check: `./rttx.py novo teste` → path to `videos/teste`.

### Step 3. Check before spending

⚙️ script · `checar` reads the spec sheet and rejects whatever can be measured.

Prompt:

> Write the function `problemas(pasta, ficha)`. It returns a list of sentences, one per error: number written in digits in the speech, hook with more than 5 words or 24 letters, scene without a headline, scene with more than 26 words, excerpt that does not appear exactly once in the speech, description without a source when the script mentions someone. An empty list means the spec sheet is correct.

Check: `./rttx.py checar teste` with the blank template → `Falhou: ficha com problema` (Failed: spec sheet has a problem) and the list.

### Step 4. Generate the images

🤖 AI · `./rttx.py imagens <nome>` requests the opening and the scenes, six at a time, and skips the ones that already exist. The requests are in `capas.py`: the opening one includes the hook; the scene one forbids text, because the headline is added later.

Check: `ls videos/<nome>/media/*.png` → one image per scene, plus the opening.

### Step 5. Add your voice

🧠 you · `./rttx.py avatar <nome> --de meu-video.mp4` uses a ready-made video. With an avatar, `./rttx.py avatar <nome>` makes a submission and saves its number. If there is a submission without a number, the program stops, so as not to spend twice.

Check: `ls videos/<nome>/avatar/avatar.mp4` → the file.

### Step 6. Assemble

⚙️ script · `./rttx.py montar <nome>`

1. marks the second of each word;
2. compares what was heard with the written speech, to find each excerpt;
3. draws the scene, the line and the headline frame by frame;
4. joins avatar, captions and sound in ffmpeg.

The measurements are at the beginning of `montar.py`:

```python
NY, NH = 330, 710        # person on screen
BASE_TX = 1530           # no text below this
FIO = 22                 # white line between the person and the scene
AB_MIN, AB_MAX = 3.0, 5.5  # opening duration
```

Check: `videos/<nome>/montagem/folha.png` shows one frame per scene. See whether any headline covers a face. Measured on 30/12/2026: 42 to 48 s for videos of 58 and 59 s.

### Step 7. Have it reviewed by someone who didn't write it

🤖 another AI · `./rttx.py revisar <nome>` measures size, sound and duration and sends the frame sheet to another AI, which answers APROVADO (APPROVED) or REPROVADO (REJECTED).

Check: `medidas certas` (measurements correct) and `APROVADO` (APPROVED).

### Step 8. Require written approval before publishing

🧠 you · Watch it. If you liked it, write your authorization in `videos/<nome>/PUBLICAR.txt`. Then, `./rttx.py fila <nome>`.

Check: without the file, `./rttx.py fila <nome>` → `Falhou: falta PUBLICAR.txt` (Failed: PUBLICAR.txt is missing).

## 5. Scheduling and tracking

rttx has no scheduling of its own, on purpose: each video starts with a request from you. What spreads the publications throughout the day is the queue, in our case [yt-pub-x3](https://github.com/inematds/yt-pub-x3). The avatar can take hours; the record is kept in `videos/<nome>/avatar/envio.log`.

## 6. When things go wrong

| Sign | Fix |
|---|---|
| The opening ends in the middle of a sentence | use `ate:` in the spec sheet, with the excerpt where it should end |
| The headline disappears under the app buttons | keep `BASE_TX` at 1530 |
| The headline covers a face | reduce it to one line |
| `"trecho" aparece 2 vezes na fala` ("excerpt" appears 2 times in the speech) | copy more words of the excerpt |
| The face is off center | adjust the crop in `nei` and in `render()`, in `montar.py` |

The living list is in [FALHAS.md](FALHAS.md).

## 7. Next steps

- Change colors, fonts and measurements in `montar.py` and record it in `PADRAO.md`.
- Turn each of your criticisms that can be measured into a `checar` rule.
- Test two openings for the same speech: the avatar is the same, only the art changes.
