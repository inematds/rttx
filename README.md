# rttx

[![rttx: o vídeo curto que começa pela imagem que faz parar](guia/assets/banner.jpg)](https://inematds.github.io/rttx/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O rttx é um kit gratuito que transforma um tema, ou a sua fala solta, em vídeo curto vertical, desses de Reels, TikTok e Shorts. O vídeo abre com uma cena forte e um gancho de até cinco palavras. Depois você fala, com uma cena de filme, uma manchete e a legenda. Serve para quem tem o que dizer e vê os seus vídeos passarem batido. Precisa do Claude Code ou do Codex e do seu avatar, ou de um vídeo seu.

## 📖 Guia de uso

Guia completo, sem comando: **https://inematds.github.io/rttx/guia/** · Construir do zero: [PLAYBOOK.md](PLAYBOOK.md)

## Peça para a sua IA

> Leia o repositório https://github.com/inematds/rttx (README, PADRAO, COMO-PEDIR e PLAYBOOK) e me explique em linguagem simples o que ele faz. Confira o que já existe neste computador e liste o que falta. Não instale, não gaste e não publique nada sem o meu sim. Depois me ajude a fazer o primeiro vídeo.

## Quanto custa

O kit é grátis e não cobra por vídeo. Para usar tudo, você precisa de uma assinatura que inclua o Codex, para as imagens, e de uma do estúdio de avatar HeyGen. Com um vídeo seu, gravado, o avatar sai da conta. A conferência, a marcação das palavras e a montagem rodam na sua máquina. Confira os preços nos sites oficiais.

## O que vem no kit

Este kit serve para você transformar um tema em vídeo curto com abertura forte. Para isso, você recebe:

**O que o programa faz**

- **Cria a ficha** (`novo`): abre um vídeo novo com os campos prontos.
- **Confere** (`checar`): aponta fala, gancho, cena e descrição fora do padrão.
- **Pede as imagens** (`imagens`): abertura em cinco estilos e cenas de filme.
- **Cuida do avatar** (`avatar`): faz um envio só ou aproveita um vídeo pronto (`--de`).
- **Monta** (`montar`): junta voz, cenas, manchete, fio e legenda.
- **Revisa** (`revisar`): mede o arquivo e chama outra IA.
- **Põe na fila** (`fila`): só com a sua autorização escrita.

**E o que vem junto**

- **PADRAO.md**: as regras do formato e a tabela do que mudou e por quê.
- **modelo/**: ficha e fala em branco.
- **COMO-PEDIR.md**: exemplos de pedido.
- **skill/**: ensina o Claude Code e o Codex a usar o kit.
- **PLAYBOOK.md**: como montar um sistema assim do zero.
- **FALHAS.md**: o que já quebrou e como foi corrigido.

---

## O processo, do início ao fim

1. 🧠 **Ideia.** O Nei manda o tema ou a fala solta.
2. 🧠 **Ficha.** `./rttx.py novo <nome>` cria `videos/<nome>/`. A sessão escreve `fala.txt` e `ficha.yaml` (abertura, título, cenas, manchetes, publicação) seguindo o `PADRAO.md`, e mostra a fala ao Nei quando o tema é opinião dele.
3. ⚙️ **Conferência.** `./rttx.py checar <nome>`: reprova "tu", algarismo na fala, gancho comprido, cena sem manchete, descrição sem fonte.
4. ⚙️ **Imagens.** `./rttx.py imagens <nome>`: abertura e cenas pelo Codex da assinatura, seis por vez.
5. ⚙️ **Avatar.** `./rttx.py avatar <nome>`: um envio ao estúdio HeyGen (nunca repete) e download. `--de <mp4>` reaproveita.
6. ⚙️ **Montagem.** `./rttx.py montar <nome>`: tempo das palavras pelo Whisper da casa e vídeo pelo ffmpeg, em cerca de 1 minuto.
7. 🤖 **Revisão.** `./rttx.py revisar <nome>`: mede o arquivo e chama o revisor independente. A sessão olha `montagem/folha.png`.
8. ⚙️ **Ver.** `./rttx.py enviar <nome>` manda ao v3.
9. 🧠 **Sim do Nei.** A frase dele vai para `videos/<nome>/PUBLICAR.txt`.
10. ⚙️ **Fila.** `./rttx.py fila <nome>`: x3 → YouTube, TikTok, Instagram e Facebook.

Atalho dos passos 3 a 7: `./rttx.py fazer <nome>`.

Espera longa (HeyGen): escrever `CONTINUAR.md` na pasta do vídeo e registrar no vigia `continua`.

### Pelo bot

`/rttx <tema ou fala>` no [inemaccbot](https://github.com/inematds/inemaccbot) faz os passos 2 a 10 sem parar: 🤖 uma sessão escreve a ficha (`prompts/bot-ficha.md`) e ⚙️ o timer `rttx-producao` leva até a fila (`producao/producao.py`). O comando já vale como autorização. Reprovado pelo revisor, para.

```bash
cp producao/systemd/rttx-producao.* ~/.config/systemd/user/ && systemctl --user daemon-reload && systemctl --user enable --now rttx-producao.timer
python3 producao/producao.py --status
python3 tests/teste_producao.py      # 5 testes, sem HeyGen e sem publicar
```

## Peças

| Arquivo | Para quê |
|---|---|
| `rttx.py` | o comando |
| `montar.py` | a montagem: medidas, abertura, legenda |
| `capas.py` | os pedidos de imagem: abertura (5 estilos) e cenas |
| `PADRAO.md` | as regras e a tabela de ajustes |
| `modelo/` | ficha e fala em branco |
| `skill/` | a skill `/rttx` |
| `videos/` | um por pasta; fica só nesta máquina |

Depende de: `inemavox` (Python e Whisper), `r7ex/r7ex/whisper.py`, `explicavideos/engine` (HeyGen), `wifi/scripts` (revisor e v3), `yt-pub-x3` (fila).

## Instalação técnica

Testado em Linux, com Python 3.12 e ffmpeg. **Não é um instalador:** o kit nasceu na máquina do INEMA e se liga a peças que moram ao lado dele, em `~/projetos`.

| Etapa | Peça | Onde se liga | Para trocar |
|---|---|---|---|
| Python com Pillow e PyYAML | `inemavox/venv` | `VENV` em `rttx.py` | aponte para o seu ambiente |
| Fontes | Anton e Montserrat Black em `~/.local/share/fonts` | `ANTON` e `MONT` em `montar.py` | baixe as duas no Google Fonts |
| Tempo das palavras | `r7ex/r7ex/whisper.py` | `tempos()` em `rttx.py` | grave `montagem/palavras.json` com `[palavra, início, fim]` |
| Imagens | `codex exec` com `image_gen` | `imagens()` | ponha você mesmo os PNG em `media/` |
| Avatar | `explicavideos/engine` | `avatar()` | `avatar <nome> --de <video.mp4>` |
| Enquadramento do rosto | corte do avatar | `nei` e `render()` em `montar.py` | ajuste ao seu vídeo 1920x1080 |
| Revisão | `wifi/scripts/revisor.py` | `revisar()` | qualquer IA que responda APROVADO ou REPROVADO |
| Fila de publicação | [`yt-pub-x3`](https://github.com/inematds/yt-pub-x3) | `fila()` | o seu publicador |

```bash
git clone https://github.com/inematds/rttx.git && cd rttx
./rttx.py novo teste       # cria videos/teste
./rttx.py checar teste     # a fala em branco é recusada: preencha fala.txt e ficha.yaml
```

## Medido

Montagem (`time ./rttx.py montar <nome>`), em 30/12/2026, com imagens, avatar e tempo das palavras prontos:

| Vídeo | Duração | Tempo de montagem |
|---|---|---|
| apavorado | 58,93 s | 41,8 s |
| gartner, numa cópia limpa do repositório | 58,03 s | 48,3 s |

## Licença

MIT. Projeto do [INEMA.CLUB](https://inema.club).
