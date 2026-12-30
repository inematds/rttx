# rttx

[![rttx: el video corto que empieza con la imagen que hace detener el scroll](guia/assets/banner-es.jpg)](https://inematds.github.io/rttx/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

rttx es un kit gratuito que transforma un tema, o lo que digas de forma espontánea, en un video corto vertical, como los de Reels, TikTok y Shorts. El video abre con una escena fuerte y un gancho de hasta cinco palabras. Después hablas tú, con una escena de película, un titular y los subtítulos. Es para quien tiene algo que decir y ve que sus videos pasan desapercibidos. Necesitas Claude Code o Codex y tu avatar, o un video tuyo.

## 📖 Guía de uso

Guía completa, sin comandos: **https://inematds.github.io/rttx/guia/es/** · Construir desde cero: [PLAYBOOK.es.md](PLAYBOOK.es.md)

## Pídeselo a tu IA

> Lee el repositorio https://github.com/inematds/rttx (README, PADRAO, COMO-PEDIR y PLAYBOOK) y explícame en lenguaje sencillo qué hace. Revisa lo que ya existe en esta computadora y haz una lista de lo que falta. No instales, no gastes y no publiques nada sin mi sí. Después ayúdame a hacer el primer video.

## Cuánto cuesta

El kit es gratis y no cobra por video. Para usar todo, necesitas una suscripción que incluya Codex, para las imágenes, y una del estudio de avatares HeyGen. Si usas un video que ya grabaste, no necesitas pagar la suscripción a HeyGen. La verificación, el marcado de las palabras y el montaje se ejecutan en tu máquina. Consulta los precios en los sitios oficiales.

## Qué incluye el kit

Este kit te sirve para transformar un tema en un video corto con una apertura fuerte. Para eso, recibes:

**Lo que hace el programa**

- **Crea la ficha** (`novo`): abre un video nuevo con los campos listos.
- **Verifica** (`checar`): señala el texto hablado, el gancho, la escena y la descripción que estén fuera del estándar.
- **Pide las imágenes** (`imagens`): apertura en cinco estilos y escenas de película.
- **Se encarga del avatar** (`avatar`): hace un solo envío o aprovecha un video ya listo (`--de`).
- **Monta** (`montar`): une voz, escenas, titular, línea blanca y subtítulos.
- **Revisa** (`revisar`): mide el archivo y llama a otra IA.
- **Lo pone en la cola** (`fila`): solo con tu autorización escrita.

**Y lo que viene incluido**

- **PADRAO.md**: las reglas del formato y la tabla de lo que cambió y por qué.
- **modelo/**: ficha y texto hablado en blanco.
- **COMO-PEDIR.md**: ejemplos de pedidos.
- **skill/**: enseña a Claude Code y a Codex a usar el kit.
- **PLAYBOOK.md**: cómo armar un sistema así desde cero.
- **FALHAS.md**: lo que ya falló y cómo se corrigió.

---

## El proceso, de principio a fin

1. 🧠 **Idea.** Nei envía el tema o lo que quiera decir de forma espontánea.
2. 🧠 **Ficha.** `./rttx.py novo <nome>` crea `videos/<nome>/`. La sesión escribe `fala.txt` y `ficha.yaml` (apertura, título, escenas, titulares, publicación) siguiendo el `PADRAO.md`, y le muestra el texto hablado a Nei cuando el tema es una opinión de Nei.
3. ⚙️ **Verificación.** `./rttx.py checar <nome>`: rechaza "tu", cifras en el texto hablado, gancho largo, escena sin titular, descripción sin fuente.
4. ⚙️ **Imágenes.** `./rttx.py imagens <nome>`: apertura y escenas mediante el Codex de la suscripción, de seis en seis.
5. ⚙️ **Avatar.** `./rttx.py avatar <nome>`: un envío al estudio HeyGen (nunca se repite) y descarga. `--de <mp4>` reutiliza.
6. ⚙️ **Montaje.** `./rttx.py montar <nome>`: tiempos de las palabras con el Whisper propio y video con ffmpeg, en cerca de 1 minuto.
7. 🤖 **Revisión.** `./rttx.py revisar <nome>`: mide el archivo y llama al revisor independiente. La sesión mira `montagem/folha.png`.
8. ⚙️ **Ver.** `./rttx.py enviar <nome>` lo manda a v3.
9. 🧠 **El sí de Nei.** La frase de Nei va a `videos/<nome>/PUBLICAR.txt`.
10. ⚙️ **Cola.** `./rttx.py fila <nome>`: x3 → YouTube, TikTok, Instagram y Facebook.

Atajo para los pasos 3 a 7: `./rttx.py fazer <nome>`.

Espera larga (HeyGen): escribir `CONTINUAR.md` en la carpeta del video y registrarlo en el vigilante `continua`.

## Piezas

| Archivo | Para qué |
|---|---|
| `rttx.py` | el comando |
| `montar.py` | el montaje: medidas, apertura, subtítulos |
| `capas.py` | los pedidos de imagen: apertura (5 estilos) y escenas |
| `PADRAO.md` | las reglas y la tabla de ajustes |
| `modelo/` | ficha y texto hablado en blanco |
| `skill/` | la skill `/rttx` |
| `videos/` | uno por carpeta; se queda solo en esta máquina |

Depende de: `inemavox` (Python y Whisper), `r7ex/r7ex/whisper.py`, `explicavideos/engine` (HeyGen), `wifi/scripts` (revisor y v3), `yt-pub-x3` (cola).

## Instalación técnica

Probado en Linux, con Python 3.12 y ffmpeg. **No es un instalador:** el kit nació en la máquina de INEMA y se conecta con piezas que están junto a él, en `~/projetos`.

| Etapa | Pieza | Dónde se conecta | Para cambiarla |
|---|---|---|---|
| Python con Pillow y PyYAML | `inemavox/venv` | `VENV` en `rttx.py` | apunta a tu entorno |
| Fuentes tipográficas | Anton y Montserrat Black en `~/.local/share/fonts` | `ANTON` y `MONT` en `montar.py` | descarga las dos en Google Fonts |
| Tiempos de las palabras | `r7ex/r7ex/whisper.py` | `tempos()` en `rttx.py` | guarda `montagem/palavras.json` con `[palavra, início, fim]` |
| Imágenes | `codex exec` con `image_gen` | `imagens()` | pon tú mismo los PNG en `media/` |
| Avatar | `explicavideos/engine` | `avatar()` | `avatar <nome> --de <video.mp4>` |
| Encuadre del rostro | recorte del avatar | `nei` y `render()` en `montar.py` | ajústalo a tu video 1920x1080 |
| Revisión | `wifi/scripts/revisor.py` | `revisar()` | cualquier IA que responda APROVADO (aprobado) o REPROVADO (rechazado) |
| Cola de publicación | [`yt-pub-x3`](https://github.com/inematds/yt-pub-x3) | `fila()` | tu propio publicador |

```bash
git clone https://github.com/inematds/rttx.git && cd rttx
./rttx.py novo teste       # crea videos/teste
./rttx.py checar teste     # el texto hablado en blanco se rechaza: completa fala.txt y ficha.yaml
```

## Piezas

| Archivo | Para qué |
|---|---|
| `rttx.py` | el comando |
| `montar.py` | el montaje: medidas, apertura, subtítulos |
| `capas.py` | los pedidos de imagen: apertura (5 estilos) y escenas |
| `PADRAO.md` | las reglas y la tabla de ajustes |
| `modelo/` | ficha y texto hablado en blanco |
| `skill/` | la skill `/rttx` |
| `videos/` | uno por carpeta; se queda solo en esta máquina |

## Medido

Montaje (`time ./rttx.py montar <nome>`), el 30/12/2026, con las imágenes, el avatar y los tiempos de las palabras listos:

| Video | Duración | Tiempo de montaje |
|---|---|---|
| apavorado | 58,93 s | 41,8 s |
| gartner, en una copia limpia del repositorio | 58,03 s | 48,3 s |

## Licencia

MIT. Proyecto de [INEMA.CLUB](https://inema.club).
