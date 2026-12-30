---
name: rttx
description: >-
  Tema ou fala do Nei → vídeo curto 9:16 no formato rttx: abertura tipo thumb em tela cheia (um gancho desenhado na arte, o Nei já no primeiro
  quadro), depois título no topo, o Nei em cima, cena de filme com manchete embaixo e legenda grande. Fala no jeito dele (voz-nei). Entrega no v3
  e, com o sim dele, fila do x3. Gatilho: "/rttx", "faz um rttx", "no formato novo", "vídeo comigo em cima". Não é o rtex (N peças) nem o r7ex (7 etapas).
---

# rttx

Projeto `~/projetos/rttx`. **Leia `PADRAO.md` e `~/projetos/inema-design/regras/voz-nei.md` antes de escrever.** Passos completos no `README.md`.

1. `cd ~/projetos/rttx && ./rttx.py novo <nome>`; escreva `fala.txt` e `ficha.yaml`. Tema de opinião sem a posição do Nei no pedido: mostre a fala e espere o sim. Fala que ele mesmo mandou: só tire o tropeço.
2. Abertura: escreva 3 ganchos, fique com o que um leigo entende em meio segundo e que dá uma cena com emoção. Estilo diferente do vídeo anterior.
3. `./rttx.py checar <nome>` até passar.
4. `./rttx.py fazer <nome>` (avatar pelo estúdio, sem pedir OK). O HeyGen demora: grave `CONTINUAR.md` na pasta e registre no vigia `continua`.
5. **Abra `montagem/folha.png`**: gancho com a grafia certa, nada cobrindo rosto, imagem combinando com a fala. Refazer só a abertura: apague a arte dela e rode `imagens` e `montar`.
6. `./rttx.py enviar <nome>`. Publicar só com a frase do Nei em `PUBLICAR.txt`: `./rttx.py fila <nome>`.
7. Pedido ou crítica dele → tabela "Ajustes" do `PADRAO.md` e, se der para medir, regra no `checar`.
