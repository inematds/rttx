# rttx

[![rttx: the short video that starts with the image that makes you stop scrolling](guia/assets/banner-en.jpg)](https://inematds.github.io/rttx/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

rttx is a free kit that turns a topic, or your unscripted talk, into a short vertical video, the kind you see on Reels, TikTok and Shorts. The video opens with a strong scene and a hook of up to five words. Then you talk, with a film scene, a headline and captions. It's for people who have something to say and watch their videos get scrolled past. You need Claude Code or Codex and your avatar, or a video of your own.

## 📖 User guide

Full guide, no commands: **https://inematds.github.io/rttx/guia/en/** · Build it from scratch: [PLAYBOOK.en.md](PLAYBOOK.en.md)

## Ask your AI

> Read the repository https://github.com/inematds/rttx (README, PADRAO, COMO-PEDIR and PLAYBOOK) and explain to me in plain language what it does. Check what already exists on this computer and list what's missing. Don't install, spend or publish anything without my yes. Then help me make the first video.

## How much it costs

The kit is free and doesn't charge per video. To use everything, you need a subscription that includes Codex, for the images, and one for the HeyGen avatar studio. With a recorded video of your own, the avatar drops off the bill. The checking, word timing and editing run on your machine. Check the prices on the official websites.

## What's in the kit

This kit helps you turn a topic into a short video with a strong opening. For that, you get:

**What the program does**

- **Creates the spec sheet** (`novo`): opens a new video with the fields ready.
- **Checks** (`checar`): flags speech, hook, scene and description that don't meet the standard.
- **Requests the images** (`imagens`): opening in five styles and film scenes.
- **Handles the avatar** (`avatar`): makes a single submission or reuses a finished video (`--de`).
- **Edits** (`montar`): puts together voice, scenes, headline, white divider line and captions.
- **Reviews** (`revisar`): measures the file and calls another AI.
- **Queues it** (`fila`): only with your written authorization.

**And what comes with it**

- **PADRAO.md**: the format rules and the table of what changed and why.
- **modelo/**: blank spec sheet and script.
- **COMO-PEDIR.md**: example requests.
- **skill/**: teaches Claude Code and Codex to use the kit.
- **PLAYBOOK.en.md**: how to build a system like this from scratch.
- **FALHAS.md**: what has broken and how it was fixed.

---

## The process, from start to finish

1. 🧠 **Idea.** Nei sends the topic or the unscripted talk.
2. 🧠 **Spec sheet.** `./rttx.py novo <nome>` creates `videos/<nome>/`. The session writes `fala.txt` and `ficha.yaml` (opening, title, scenes, headlines, publishing) following `PADRAO.md`, and shows the script to Nei when the topic is his opinion.
3. ⚙️ **Check.** `./rttx.py checar <nome>`: rejects "tu", digits in the script, a long hook, a scene without a headline, a description without a source.
4. ⚙️ **Images.** `./rttx.py imagens <nome>`: opening and scenes through the subscription's Codex, six at a time.
5. ⚙️ **Avatar.** `./rttx.py avatar <nome>`: one submission to the HeyGen studio (never repeats) and download. `--de <mp4>` reuses one.
6. ⚙️ **Editing.** `./rttx.py montar <nome>`: word timing through the in-house Whisper and video through ffmpeg, in about 1 minute.
7. 🤖 **Review.** `./rttx.py revisar <nome>`: measures the file and calls the independent reviewer. The session looks at `montagem/folha.png`.
8. ⚙️ **Watch.** `./rttx.py enviar <nome>` sends it to v3.
9. 🧠 **Nei's yes.** His sentence goes into `videos/<nome>/PUBLICAR.txt`.
10. ⚙️ **Queue.** `./rttx.py fila <nome>`: x3 → YouTube, TikTok, Instagram and Facebook.

Shortcut for steps 3 to 7: `./rttx.py fazer <nome>`.

Long wait (HeyGen): write `CONTINUAR.md` in the video folder and register it in the `continua` watcher.

## Parts

| File | What it's for |
|---|---|
| `rttx.py` | the command |
| `montar.py` | the editing: measurements, opening, captions |
| `capas.py` | the image requests: opening (5 styles) and scenes |
| `PADRAO.md` | the rules and the table of adjustments |
| `modelo/` | blank spec sheet and script |
| `skill/` | the `/rttx` skill |
| `videos/` | one per folder; stays only on this machine |

Depends on: `inemavox` (Python and Whisper), `r7ex/r7ex/whisper.py`, `explicavideos/engine` (HeyGen), `wifi/scripts` (reviewer and v3), `yt-pub-x3` (queue).

## Technical installation

Tested on Linux, with Python 3.12 and ffmpeg. **It is not an installer:** the kit was born on the INEMA machine and connects to parts that live next to it, in `~/projetos`.

| Stage | Part | Where it connects | To swap it |
|---|---|---|---|
| Python with Pillow and PyYAML | `inemavox/venv` | `VENV` in `rttx.py` | point it to your environment |
| Fonts | Anton and Montserrat Black in `~/.local/share/fonts` | `ANTON` and `MONT` in `montar.py` | download both from Google Fonts |
| Word timing | `r7ex/r7ex/whisper.py` | `tempos()` in `rttx.py` | write `montagem/palavras.json` with `[word, start, end]` |
| Images | `codex exec` with `image_gen` | `imagens()` | put the PNGs in `media/` yourself |
| Avatar | `explicavideos/engine` | `avatar()` | `avatar <nome> --de <video.mp4>` |
| Face framing | avatar crop | `nei` and `render()` in `montar.py` | adjust it to your 1920x1080 video |
| Review | `wifi/scripts/revisor.py` | `revisar()` | any AI that answers APROVADO (approved) or REPROVADO (rejected) |
| Publishing queue | [`yt-pub-x3`](https://github.com/inematds/yt-pub-x3) | `fila()` | your own publisher |

```bash
git clone https://github.com/inematds/rttx.git && cd rttx
./rttx.py novo teste       # creates videos/teste
./rttx.py checar teste     # the blank script is rejected: fill in fala.txt and ficha.yaml
```

## Parts

| File | What it's for |
|---|---|
| `rttx.py` | the command |
| `montar.py` | the editing: measurements, opening, captions |
| `capas.py` | the image requests: opening (5 styles) and scenes |
| `PADRAO.md` | the rules and the table of adjustments |
| `modelo/` | blank spec sheet and script |
| `skill/` | the `/rttx` skill |
| `videos/` | one per folder; stays only on this machine |

## Measured

Editing (`time ./rttx.py montar <nome>`), on 30/12/2026, with images, avatar and word timing ready:

| Video | Duration | Editing time |
|---|---|---|
| apavorado | 58,93 s | 41,8 s |
| gartner, in a clean copy of the repository | 58,03 s | 48,3 s |

## License

MIT. A project by [INEMA.CLUB](https://inema.club).
