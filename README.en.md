# rttx

[![rttx: the short video that starts with the image that makes you stop scrolling](guia/assets/banner-en.jpg)](https://inematds.github.io/rttx/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

rttx is a free kit that turns a topic, or your loose talk, into a short vertical video, the kind you see on Reels, TikTok and Shorts. The video opens with a strong scene and a hook of up to five words. Then you speak, with a film scene, a headline and captions. It is for people who have something to say and watch their videos get scrolled past. It requires Claude Code or Codex and your avatar, or a video of yourself.

## 📖 User guide

Complete guide, no commands: **https://inematds.github.io/rttx/guia/en/** · Build from scratch: [PLAYBOOK.md](PLAYBOOK.en.md)

## Ask your AI

> Read the repository https://github.com/inematds/rttx (README, PADRAO, COMO-PEDIR and PLAYBOOK) and explain to me in plain language what it does. Check what already exists on this computer and list what is missing. Do not install, spend or publish anything without my yes. Then help me make the first video.

## How much it costs

The kit is free and does not charge per video. To use everything, you need a subscription that includes Codex, for the images, and one for the HeyGen avatar studio. With a recorded video of your own, the avatar drops off the bill. The checking, word timing and editing run on your machine. Check the prices on the official websites.

## What's in the kit

This kit is for turning a topic into a short video with a strong opening. For that, you get:

**What the program does**

- **Creates the spec sheet** (`novo`): opens a new video with the fields ready.
- **Checks** (`checar`): flags speech, hook, scene and description that are off standard.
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
- **PLAYBOOK.md**: how to build a system like this from scratch.
- **FALHAS.md**: what has broken and how it was fixed.

---

## The process, from start to finish

1. 🧠 **Idea.** Nei sends the topic or the loose talk.
2. 🧠 **Spec sheet.** `./rttx.py novo <nome>` creates `videos/<nome>/`. The session writes `fala.txt` and `ficha.yaml` (opening, title, scenes, headlines, publication) following `PADRAO.md`, and shows the script to Nei when the topic is Nei's own opinion.
3. ⚙️ **Check.** `./rttx.py checar <nome>`: rejects "tu" (informal "you"), digits in the script, a long hook, a scene without a headline, a description without a source.
4. ⚙️ **Images.** `./rttx.py imagens <nome>`: opening and scenes through the subscription's Codex, six at a time.
5. ⚙️ **Avatar.** `./rttx.py avatar <nome>`: one submission to the HeyGen studio (never repeats) and download. `--de <mp4>` reuses a video.
6. ⚙️ **Editing.** `./rttx.py montar <nome>`: word timing by the in-house Whisper and video by ffmpeg, in about 1 minute.
7. 🤖 **Review.** `./rttx.py revisar <nome>`: measures the file and calls the independent reviewer. The session looks at `montagem/folha.png`.
8. ⚙️ **Watch.** `./rttx.py enviar <nome>` sends it to v3.
9. 🧠 **Nei's yes.** Nei's sentence goes into `videos/<nome>/PUBLICAR.txt`.
10. ⚙️ **Queue.** `./rttx.py fila <nome>`: x3 → YouTube, TikTok, Instagram and Facebook.

Shortcut for steps 3 to 7: `./rttx.py fazer <nome>`.

Long wait (HeyGen): write `CONTINUAR.md` in the video folder and register it with the `continua` watcher.

### Through the bot

`/rttx <tema ou fala>` in [inemaccbot](https://github.com/inematds/inemaccbot) runs steps 2 to 10 without stopping: 🤖 a session writes the spec sheet (`prompts/bot-ficha.md`) and ⚙️ the `rttx-producao` timer takes it to the queue (`producao/producao.py`). The command itself counts as authorization. If the reviewer rejects it, the process stops.

```bash
cp producao/systemd/rttx-producao.* ~/.config/systemd/user/ && systemctl --user daemon-reload && systemctl --user enable --now rttx-producao.timer
python3 producao/producao.py --status
python3 tests/teste_producao.py      # 5 tests, without HeyGen and without publishing
```

## Parts

| File | What for |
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
| Word timing | `r7ex/r7ex/whisper.py` | `tempos()` in `rttx.py` | write `montagem/palavras.json` with `[palavra, início, fim]` (word, start, end) |
| Images | `codex exec` with `image_gen` | `imagens()` | put the PNGs in `media/` yourself |
| Avatar | `explicavideos/engine` | `avatar()` | `avatar <nome> --de <video.mp4>` |
| Face framing | avatar crop | `nei` and `render()` in `montar.py` | adjust to your 1920x1080 video |
| Review | `wifi/scripts/revisor.py` | `revisar()` | any AI that answers APROVADO (APPROVED) or REPROVADO (REJECTED) |
| Publishing queue | [`yt-pub-x3`](https://github.com/inematds/yt-pub-x3) | `fila()` | your own publisher |

```bash
git clone https://github.com/inematds/rttx.git && cd rttx
./rttx.py novo teste       # creates videos/teste
./rttx.py checar teste     # the blank script is rejected: fill in fala.txt and ficha.yaml
```

## Measured

Editing (`time ./rttx.py montar <nome>`), on 30/12/2026, with images, avatar and word timing ready:

| Video | Duration | Editing time |
|---|---|---|
| apavorado | 58,93 s | 41,8 s |
| gartner, on a clean copy of the repository | 58,03 s | 48,3 s |

## License

MIT. A project by [INEMA.CLUB](https://inema.club).
