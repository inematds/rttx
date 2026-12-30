# rttx

[![rttx: el video corto que empieza con la imagen que te hace dejar de deslizar](guia/assets/banner-es.jpg)](https://inematds.github.io/rttx/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

rttx es un kit gratuito que transforma un tema, o tus ideas dichas sin orden, en un video corto vertical, de esos de Reels, TikTok y Shorts. El video abre con una escena fuerte y un gancho de hasta cinco palabras. Después hablas tú, con una escena de película, un titular y los subtítulos. Es para quien tiene algo que decir y ve que sus videos pasan desapercibidos. Necesitas Claude Code o Codex y tu avatar, o un video tuyo.

## 📖 Guía de uso

Guía completa, sin comandos: **https://inematds.github.io/rttx/guia/es/** · Construir desde cero: [PLAYBOOK.es.md](PLAYBOOK.es.md)

## Pídeselo a tu IA

> Lee el repositorio https://github.com/inematds/rttx (README, PADRAO, COMO-PEDIR y PLAYBOOK) y explícame en lenguaje sencillo qué hace. Revisa qué hay ya en esta computadora y haz una lista de lo que falta. No instales, no gastes ni publiques nada sin mi sí. Después ayúdame a hacer el primer video.

## Cuánto cuesta

El kit es gratis y no cobra por video. Para usar todo, necesitas una suscripción que incluya Codex, para las imágenes, y otra del estudio de avatares HeyGen. Con un video tuyo, grabado, el avatar deja de ser necesario. La verificación, el marcado de las palabras y el montaje se ejecutan en tu máquina. Consulta los precios en los sitios oficiales.

## Qué incluye el kit

Este kit sirve para que transformes un tema en un video corto con una apertura fuerte. Para eso, recibes:

**Lo que hace el programa**

- **Crea la ficha** (`novo`): abre un video nuevo con los campos listos.
- **Verifica** (`checar`): señala el guion hablado, el gancho, la escena y la descripción que se salen del estándar.
- **Pide las imágenes** (`imagens`): apertura en cinco estilos y escenas de película.
- **Se encarga del avatar** (`avatar`): hace un solo envío o aprovecha un video ya listo (`--de`).
- **Monta** (`montar`): une voz, escenas, titular, hilo y subtítulos.
- **Revisa** (`revisar`): mide el archivo y llama a otra IA.
- **Pone en la cola** (`fila`): solo con tu autorización por escrito.

**Y lo que viene además**

- **PADRAO.md**: las reglas del formato y la tabla de lo que cambió y por qué.
- **modelo/**: ficha y guion hablado en blanco.
- **COMO-PEDIR.md**: ejemplos de cómo pedir.
- **skill/**: enseña a Claude Code y a Codex a usar el kit.
- **PLAYBOOK.md**: cómo armar un sistema así desde cero.
- **FALHAS.md**: lo que ya se rompió y cómo se corrigió.

---

## El proceso, de principio a fin

1. 🧠 **Idea.** Nei envía el tema o sus ideas dichas sin orden.
2. 🧠 **Ficha.** `./rttx.py novo <nome>` crea `videos/<nome>/`. La sesión escribe `fala.txt` y `ficha.yaml` (apertura, título, escenas, titulares, publicación) siguiendo `PADRAO.md`, y le muestra el guion hablado a Nei cuando el tema es una opinión suya.
3. ⚙️ **Verificación.** `./rttx.py checar <nome>`: rechaza "tu", cifras en el guion hablado, gancho largo, escena sin titular, descripción sin fuente.
4. ⚙️ **Imágenes.** `./rttx.py imagens <nome>`: apertura y escenas con el Codex de la suscripción, seis a la vez.
5. ⚙️ **Avatar.** `./rttx.py avatar <nome>`: un envío al estudio HeyGen (nunca se repite) y descarga. `--de <mp4>` lo reutiliza.
6. ⚙️ **Montaje.** `./rttx.py montar <nome>`: tiempos de las palabras con el Whisper propio y video con ffmpeg, en cerca de 1 minuto.
7. 🤖 **Revisión.** `./rttx.py revisar <nome>`: mide el archivo y llama al revisor independiente. La sesión mira `montagem/folha.png`.
8. ⚙️ **Ver.** `./rttx.py enviar <nome>` lo manda a v3.
9. 🧠 **Sí de Nei.** Su frase va a `videos/<nome>/PUBLICAR.txt`.
10. ⚙️ **Cola.** `./rttx.py fila <nome>`: x3 → YouTube, TikTok, Instagram y Facebook.

Atajo de los pasos 3 a 7: `./rttx.py fazer <nome>`.

Espera larga (HeyGen): escribir `CONTINUAR.md` en la carpeta del video y registrarlo en el vigilante `continua`.

## Piezas

| Archivo | Para qué |
|---|---|
| `rttx.py` | el comando |
| `montar.py` | el montaje: medidas, apertura, subtítulos |
| `capas.py` | los pedidos de imagen: apertura (5 estilos) y escenas |
| `PADRAO.md` | las reglas y la tabla de ajustes |
| `modelo/` | ficha y guion hablado en blanco |
| `skill/` | la skill `/rttx` |
| `videos/` | uno por carpeta; se queda solo en esta máquina |

Depende de: `inemavox` (Python y Whisper), `r7ex/r7ex/whisper.py`, `explicavideos/engine` (HeyGen), `wifi/scripts` (revisor y v3), `yt-pub-x3` (cola).

## Instalación técnica

Probado en Linux, con Python 3.12 y ffmpeg. **No es un instalador:** el kit nació en la máquina de INEMA y se conecta con piezas que están junto a él, en `~/projetos`.

| Etapa | Pieza | Dónde se conecta | Para cambiarla |
|---|---|---|---|
| Python con Pillow y PyYAML | `inemavox/venv` | `VENV` en `rttx.py` | apunta a tu entorno |
| Fuentes tipográficas | Anton y Montserrat Black en `~/.local/share/fonts` | `ANTON` y `MONT` en `montar.py` | descarga las dos en Google Fonts |
| Tiempos de las palabras | `r7ex/r7ex/whisper.py` | `tempos()` en `rttx.py` | graba `montagem/palavras.json` con `[palavra, início, fim]` |
| Imágenes | `codex exec` con `image_gen` | `imagens()` | pon tú mismo los PNG en `media/` |
| Avatar | `explicavideos/engine` | `avatar()` | `avatar <nome> --de <video.mp4>` |
| Encuadre del rostro | recorte del avatar | `nei` y `render()` en `montar.py` | ajústalo a tu video 1920x1080 |
| Revisión | `wifi/scripts/revisor.py` | `revisar()` | cualquier IA que responda APROVADO (aprobado) o REPROVADO (rechazado) |
| Cola de publicación | [`yt-pub-x3`](https://github.com/inematds/yt-pub-x3) | `fila()` | tu publicador |

```bash
git clone https://github.com/inematds/rttx.git && cd rttx
./rttx.py novo teste       # crea videos/teste
./rttx.py checar teste     # el guion en blanco se rechaza: completa fala.txt y ficha.yaml
```

## Piezas

| Archivo | Para qué |
|---|---|
| `rttx.py` | el comando |
| `montar.py` | el montaje: medidas, apertura, subtítulos |
| `capas.py` | los pedidos de imagen: apertura (5 estilos) y escenas |
| `PADRAO.md` | las reglas y la tabla de ajustes |
| `modelo/` | ficha y guion hablado en blanco |
| `skill/` | la skill `/rttx` |
| `videos/` | uno por carpeta; se queda solo en esta máquina |

## Licencia

MIT. Proyecto de [INEMA.CLUB](https://inema.club).
