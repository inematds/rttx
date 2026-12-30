# Playbook: da pasta vazia ao vídeo pronto

**[Português](PLAYBOOK.md) · [English](PLAYBOOK.en.md) · [Español](PLAYBOOK.es.md)** · [README](README.md) · [Guia](https://inematds.github.io/rttx/guia/)

## 1. O que você vai construir

Um motor que transforma uma ficha de texto em vídeo curto vertical (1080x1920, 40 a 75 segundos), com abertura em tela cheia, você na tela, cena, manchete e legenda. Ele roda quando você chama e só publica com a sua autorização escrita.

```
tema → fala.txt + ficha.yaml → checar ─┬→ imagens (abertura + cenas) ─┐
                                       └→ avatar ou vídeo seu ────────┴→ montar → revisar → você assiste → PUBLICAR.txt → fila
```

## 2. Antes de começar

- Testado em Linux, com Python 3.12.3 e ffmpeg 6.1.1, em 30/12/2026.
- Pillow e PyYAML no Python; fontes Anton e Montserrat Black em `~/.local/share/fonts`, com os nomes `Anton-Regular.ttf` e `Montserrat-Black-full.ttf`.
- Claude Code ou Codex, pela sua assinatura.
- Um vídeo seu em 1920x1080 ou um avatar que seja seu. O kit é grátis; confira o preço das assinaturas nos sites oficiais.

## 3. A árvore final

```
rttx/
├── rttx.py            o comando: novo, checar, imagens, avatar, montar, revisar, enviar, fila, fazer
├── montar.py          a montagem: medidas da tela, abertura, legenda
├── capas.py           os pedidos de imagem: abertura em 5 estilos e cenas
├── PADRAO.md          as regras do formato e a tabela de ajustes
├── COMO-PEDIR.md      exemplos de pedido
├── modelo/            ficha.yaml e fala.txt em branco
├── skill/SKILL.md     ensina a IA a usar o kit
└── videos/<nome>/     fala.txt, ficha.yaml, media/, avatar/, montagem/, entrega/ (fora do git)
```

## 4. Passos

### Passo 1. Escreva o padrão antes do programa

🧠 você · Anote o que cada pedaço da tela faz. Sem isso, a IA inventa um formato novo a cada vídeo.

Prompt:

> Crie PADRAO.md para vídeos verticais de 1080x1920. Abertura em tela cheia com um gancho de até 5 palavras, até a primeira pausa da fala entre 3 e 5,5 s. Depois: título de 0 a 330 px, pessoa de 330 a 1040, fio branco de 22 px, cena com manchete embaixo. Nenhum texto abaixo de 1530 px. Termine com uma tabela "Ajustes": data, como era, como ficou, por quê.

Confere: `grep -c "1530" PADRAO.md` → 1 ou mais.

### Passo 2. Crie a ficha

🤖 IA · Um vídeo é um arquivo de texto, não um programa novo. Cada cena começa num trecho da fala (`de`), e não num segundo do relógio. Assim, a fala pode mudar de ritmo sem quebrar o vídeo.

```yaml
abertura:
  gancho: ISTO É UM ASSALTO
  estilo: tarja
  cena: "Um assunto só, enorme, com emoção extrema."
titulo:
- [VOCÊ JÁ FOI, 80, branco]
- ["ASSALTADO?", 150, amarelo]
- [A IA JÁ AVISOU, 58, branco]
cenas:
- {de: "", img: cena1, cena: "Lugar real, luz da cena, uma emoção."}
manchetes:
- {de: "", ate: null, linhas: [[ELA AVISOU, 150, amarelo]]}
```

O modelo completo está em `modelo/ficha.yaml`.

Confere: `./rttx.py novo teste` → caminho de `videos/teste`.

### Passo 3. Confira antes de gastar

⚙️ script · `checar` lê a ficha e recusa o que dá para medir.

Prompt:

> Escreva a função `problemas(pasta, ficha)`. Ela devolve uma lista de frases, uma por erro: número em algarismo na fala, gancho com mais de 5 palavras ou 24 letras, cena sem manchete, cena com mais de 26 palavras, trecho que não aparece exatamente uma vez na fala, descrição sem fonte quando a fala cita alguém. Lista vazia quer dizer ficha certa.

Confere: `./rttx.py checar teste` com o modelo em branco → `Falhou: ficha com problema` e a lista.

### Passo 4. Gere as imagens

🤖 IA · `./rttx.py imagens <nome>` pede a abertura e as cenas, seis por vez, e pula as que já existem. Os pedidos estão em `capas.py`: o da abertura leva o gancho; o da cena proíbe texto, porque a manchete entra depois.

Confere: `ls videos/<nome>/media/*.png` → uma imagem por cena, mais a abertura.

### Passo 5. Ponha a sua voz

🧠 você · `./rttx.py avatar <nome> --de meu-video.mp4` aproveita um vídeo pronto. Com avatar, `./rttx.py avatar <nome>` faz um envio e guarda o número dele. Se houver envio sem número, o programa para, para não gastar duas vezes.

Confere: `ls videos/<nome>/avatar/avatar.mp4` → o arquivo.

### Passo 6. Monte

⚙️ script · `./rttx.py montar <nome>`

1. marca o segundo de cada palavra;
2. compara o que foi ouvido com a fala escrita, para achar cada trecho;
3. desenha quadro a quadro a cena, o fio e a manchete;
4. junta avatar, legenda e som no ffmpeg.

As medidas ficam no começo de `montar.py`:

```python
NY, NH = 330, 710        # pessoa na tela
BASE_TX = 1530           # nenhum texto abaixo disto
FIO = 22                 # fio branco entre a pessoa e a cena
AB_MIN, AB_MAX = 3.0, 5.5  # duração da abertura
```

Confere: `videos/<nome>/montagem/folha.png` mostra um quadro por cena. Olhe se há manchete sobre rosto. Medido em 30/12/2026: 42 a 48 s para vídeos de 58 e 59 s.

### Passo 7. Revise com quem não escreveu

🤖 outra IA · `./rttx.py revisar <nome>` mede tamanho, som e duração e manda a folha de quadros para outra IA, que responde APROVADO ou REPROVADO.

Confere: `medidas certas` e `APROVADO`.

### Passo 8. Feche a porta da publicação

🧠 você · Assista. Se gostou, escreva a sua autorização em `videos/<nome>/PUBLICAR.txt`. Depois, `./rttx.py fila <nome>`.

Confere: sem o arquivo, `./rttx.py fila <nome>` → `Falhou: falta PUBLICAR.txt`.

## 5. Agendamento e acompanhamento

O rttx não tem agendamento próprio, de propósito: cada vídeo começa num pedido seu. Quem espalha as publicações pelo dia é a fila, no nosso caso o [yt-pub-x3](https://github.com/inematds/yt-pub-x3). O avatar pode levar horas; o registro fica em `videos/<nome>/avatar/envio.log`.

## 6. Quando der errado

| Sinal | Correção |
|---|---|
| A abertura sai no meio da frase | use `ate:` na ficha, com o trecho em que ela deve sair |
| A manchete some embaixo dos botões do app | mantenha `BASE_TX` em 1530 |
| A manchete tapa um rosto | reduza para uma linha |
| `"trecho" aparece 2 vezes na fala` | copie mais palavras do trecho |
| O rosto fica fora do centro | ajuste o corte em `nei` e em `render()`, em `montar.py` |

A lista viva está em [FALHAS.md](FALHAS.md).

## 7. Próximos passos

- Trocar cores, letras e medidas em `montar.py` e registrar em `PADRAO.md`.
- Transformar cada crítica sua que dê para medir numa regra do `checar`.
- Testar duas aberturas para a mesma fala: o avatar é o mesmo, só a arte muda.
