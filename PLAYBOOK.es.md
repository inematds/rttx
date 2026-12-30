# Playbook: de la carpeta vacía al video terminado

**[Português](PLAYBOOK.md) · [English](PLAYBOOK.en.md) · [Español](PLAYBOOK.es.md)** · [README](README.es.md) · [Guía](https://inematds.github.io/rttx/guia/es/)

## 1. Qué vas a construir

Un motor que convierte una ficha de texto en un video corto vertical (1080x1920, 40 a 75 segundos), con apertura a pantalla completa, tú en pantalla, escena, titular y subtítulos. Se ejecuta cuando lo llamas y solo publica con tu autorización escrita.

```
tema → fala.txt + ficha.yaml → checar ─┬→ imagens (apertura + escenas) ─┐
                                       └→ avatar o video tuyo ──────────┴→ montar → revisar → tú lo ves → PUBLICAR.txt → fila
```

## 2. Antes de empezar

- Probado en Linux, con Python 3.12.3 y ffmpeg 6.1.1, el 30/12/2026.
- Pillow y PyYAML en Python; fuentes Anton y Montserrat Black en `~/.local/share/fonts`, con los nombres `Anton-Regular.ttf` y `Montserrat-Black-full.ttf`.
- Claude Code o Codex, con tu suscripción.
- Un video tuyo en 1920x1080 o un avatar que sea tuyo. El kit es gratis; consulta el precio de las suscripciones en los sitios oficiales.

## 3. El árbol final

```
rttx/
├── rttx.py            el comando: novo, checar, imagens, avatar, montar, revisar, enviar, fila, fazer
├── montar.py          el montaje: medidas de la pantalla, apertura, subtítulos
├── capas.py           los pedidos de imagen: apertura en 5 estilos y escenas
├── PADRAO.md          las reglas del formato y la tabla de ajustes
├── COMO-PEDIR.md      ejemplos de pedidos
├── modelo/            ficha.yaml y fala.txt en blanco
├── skill/SKILL.md     enseña a la IA a usar el kit
└── videos/<nome>/     fala.txt, ficha.yaml, media/, avatar/, montagem/, entrega/ (fuera de git)
```

## 4. Pasos

### Paso 1. Escribe el estándar antes que el programa

🧠 tú · Anota qué hace cada parte de la pantalla. Sin esto, la IA inventa un formato nuevo en cada video.

Prompt:

> Crea PADRAO.md para videos verticales de 1080x1920. Apertura a pantalla completa con un gancho de hasta 5 palabras, hasta la primera pausa de la locución entre 3 y 5,5 s. Después: título de 0 a 330 px, persona de 330 a 1040, línea blanca de 22 px, escena con titular abajo. Ningún texto por debajo de 1530 px. Termina con una tabla "Ajustes": fecha, cómo era, cómo quedó, por qué.

Verifica: `grep -c "1530" PADRAO.md` → 1 o más.

### Paso 2. Crea la ficha

🤖 IA · Un video es un archivo de texto, no un programa nuevo. Cada escena empieza en un fragmento de la locución (`de`), y no en un segundo del reloj. Así, la locución puede cambiar de ritmo sin romper el video.

```yaml
abertura:
  gancho: ESTO ES UN ASALTO
  estilo: tarja
  cena: "Un solo tema, enorme, con emoción extrema."
titulo:
- [¿YA TE HAN, 80, branco]
- ["ASALTADO?", 150, amarelo]
- [LA IA YA AVISÓ, 58, branco]
cenas:
- {de: "", img: cena1, cena: "Lugar real, luz de la escena, una emoción."}
manchetes:
- {de: "", ate: null, linhas: [[ELLA AVISÓ, 150, amarelo]]}
```

El modelo completo está en `modelo/ficha.yaml`.

Verifica: `./rttx.py novo teste` → ruta de `videos/teste`.

### Paso 3. Revisa antes de gastar

⚙️ script · `checar` lee la ficha y rechaza lo que se puede medir.

Prompt:

> Escribe la función `problemas(pasta, ficha)`. Devuelve una lista de frases, una por error: número en cifras en la locución, gancho con más de 5 palabras o 24 letras, escena sin titular, escena con más de 26 palabras, fragmento que no aparece exactamente una vez en la locución, descripción sin fuente cuando la locución cita a alguien. Una lista vacía significa que la ficha está correcta.

Verifica: `./rttx.py checar teste` con el modelo en blanco → `Falhou: ficha com problema` (Falló: la ficha tiene un problema) y la lista.

### Paso 4. Genera las imágenes

🤖 IA · `./rttx.py imagens <nome>` pide la apertura y las escenas, de seis en seis, y omite las que ya existen. Los pedidos están en `capas.py`: el de la apertura lleva el gancho; el de la escena prohíbe el texto, porque el titular se agrega después.

Verifica: `ls videos/<nome>/media/*.png` → una imagen por escena, más la apertura.

### Paso 5. Pon tu voz

🧠 tú · `./rttx.py avatar <nome> --de meu-video.mp4` aprovecha un video ya hecho. Con avatar, `./rttx.py avatar <nome>` hace un envío y guarda su número. Si hay un envío sin número, el programa se detiene para no gastar dos veces.

Verifica: `ls videos/<nome>/avatar/avatar.mp4` → el archivo.

### Paso 6. Monta

⚙️ script · `./rttx.py montar <nome>`

1. marca el segundo de cada palabra;
2. compara lo que se escuchó con la locución escrita, para encontrar cada fragmento;
3. dibuja cuadro por cuadro la escena, la línea y el titular;
4. une avatar, subtítulos y sonido en ffmpeg.

Las medidas están al principio de `montar.py`:

```python
NY, NH = 330, 710        # persona en pantalla
BASE_TX = 1530           # ningún texto por debajo de esto
FIO = 22                 # línea blanca entre la persona y la escena
AB_MIN, AB_MAX = 3.0, 5.5  # duración de la apertura
```

Verifica: `videos/<nome>/montagem/folha.png` muestra un cuadro por escena. Mira si hay algún titular sobre un rostro. Medido el 30/12/2026: 42 a 48 s para videos de 58 y 59 s.

### Paso 7. Haz que revise alguien que no lo escribió

🤖 otra IA · `./rttx.py revisar <nome>` mide tamaño, sonido y duración y envía la hoja de cuadros a otra IA, que responde `APROVADO` (APROBADO) o `REPROVADO` (RECHAZADO).

Verifica: `medidas certas` (medidas correctas) y `APROVADO` (APROBADO).

### Paso 8. Cierra la puerta de la publicación

🧠 tú · Mira el video. Si te gustó, escribe tu autorización en `videos/<nome>/PUBLICAR.txt`. Después, `./rttx.py fila <nome>`.

Verifica: sin el archivo, `./rttx.py fila <nome>` → `Falhou: falta PUBLICAR.txt` (Falló: falta PUBLICAR.txt).

## 5. Programación y seguimiento

rttx no tiene programación propia, a propósito: cada video empieza con un pedido tuyo. Quien distribuye las publicaciones a lo largo del día es la cola, en nuestro caso [yt-pub-x3](https://github.com/inematds/yt-pub-x3). El avatar puede tardar horas; el registro queda en `videos/<nome>/avatar/envio.log`.

## 6. Cuando algo salga mal

| Señal | Corrección |
|---|---|
| La apertura se quita a mitad de la frase | usa `ate:` en la ficha, con el fragmento en el que debe quitarse |
| El titular desaparece debajo de los botones de la app | mantén `BASE_TX` en 1530 |
| El titular tapa un rostro | redúcelo a una línea |
| `"trecho" aparece 2 vezes na fala` ("fragmento" aparece 2 veces en la locución) | copia más palabras del fragmento |
| El rostro queda fuera del centro | ajusta el recorte en `nei` y en `render()`, en `montar.py` |

La lista actualizada está en [FALHAS.md](FALHAS.md).

## 7. Próximos pasos

- Cambiar colores, letras y medidas en `montar.py` y registrarlo en `PADRAO.md`.
- Convertir cada crítica tuya que se pueda medir en una regla de `checar`.
- Probar dos aperturas para la misma locución: el avatar es el mismo, solo cambia el arte.
