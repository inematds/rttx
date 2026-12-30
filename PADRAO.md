# Padrão rttx — o que aprendemos, num lugar só

Cada linha nasceu de um pedido ou de uma crítica do Nei. Mudou alguma coisa → muda aqui, no `checar` quando dá para medir, e na tabela "Ajustes".
Regra de design que vale para outros motores mora no kit `~/projetos/inema-design`; aqui fica o que é deste formato.

## 1. A tela

| Quando | O que aparece |
|---|---|
| **Abertura** (0 s até uma pausa da fala, entre 3 e 5,5 s) | Tela cheia. O Nei já falando em cima (0–800), dissolvendo na arte. **Um gancho só, gigante, desenhado dentro da imagem.** Sem título, sem legenda, sem etiqueta. |
| **Resto** | Título no topo (0–330), o Nei (330–1040), fio branco de 22 px na divisão, imagem com manchete grande (até 1920), legenda sobre o peito dele. |

**Nenhum texto abaixo de 1530 px**: os 20% de baixo da tela são cobertos pelo app (descrição, botões) e ninguém lê. O fio só divide: sem texto e sem amarelo.

## 2. Abertura tipo thumb (30/12/2026)

- Tem de parar o dedo em meio segundo: um assunto, enorme, perto da câmera, com emoção extrema.
- Gancho de até 5 palavras, em maiúsculas, que uma pessoa leiga entende na hora: "VEM AÍ SOFRIMENTO", "ISTO É UM ASSALTO", "A IA FRACASSOU?".
- A manchete provoca; a fala esclarece logo depois (D34). Pergunta quando a fala desmente ("A IA FRACASSOU?").
- Letra desenhada pelo Codex dentro da cena, nunca colada por cima. Cinco estilos em `capas.py`; não repetir o do vídeo anterior.
- O Nei aparece no primeiro quadro (reprovado sem ele em 28/12). O rosto dele é sempre o do avatar: nunca gerar nem mudar o rosto dele na arte.
- Entra com uma pancada curta de zoom e segue num empurrão lento.
- Sem arma à mostra, sem famoso gerado.

## 3. Fala

- Manda o `voz-nei.md`: novidade, choque, de que lado ele está, por quê, faça, cutucada. "Você", nunca "tu".
- Sem ressalva na fala e sem ficha de fonte (D52). Fonte e "é leitura do Nei" vão na descrição.
- Número por extenso e redondo: "dois, três anos".
- Sigla com letra e número vai por extenso na fala ("xis quatro vê") e a legenda escreve a sigla ("X4V"): a troca fica em `montar.py`, `_legenda`.
- "iria" no lugar do verbo "ia": a voz do estúdio lê "inteligência artificial".
- "inema ponto club" perto do fim; a última coisa é a cutucada.
- Nunca inventar opinião, número nem história do Nei.

## 4. Imagem

- Cena = quadro de filme: lugar real, luz da própria cena, três planos, gente flagrada. Cara de banco de imagem foi reprovada em 29/12.
- Toda cena tem manchete, grande, em cima da imagem; acaba em 1530 px. Uma linha quando há rosto na cena; duas só em cena sem rosto ou com folga.
- A cena 3:2 entra inteira, colada no fio, e some no preto embaixo: assim o rosto fica acima da letra. Uma linha quando a de cima cobriria boca, celular ou rosto.
- No máximo 26 palavras (uns 9 s) por imagem; melhor 2 a 5 s.
- Pouco movimento: 5% de zoom na cena toda, num sentido só. Troca em 0,12 s (0,4 s misturava dois rostos).
- Pessoas do elenco aprovado (D47). Se o Codex falhar, parar e avisar; não trocar de gerador.

## 5. Legenda (D55, em ajuste)

Montserrat Black 86, maiúsculas, branca com contorno preto, palavra falada em verde, centro 58 px acima da emenda, até 3 palavras e 940 px. Tabela de ajustes: `inema-design/video/legenda.md`.

## 6. Publicação

- Só com o sim do Nei, escrito em `PUBLICAR.txt`. **O `/rttx` no bot já é o sim** (Nei, 30/12/2026: "publica direto como o /r7ex").
- Vídeos do mesmo assunto vão para canais diferentes (Nei, 30/12/2026).
- Sempre pela fila do x3; nada fura a fila.
- Título próprio em cada vídeo, mesmo quando a fala é parecida. Evitar dois vídeos do mesmo assunto no mesmo dia.
- O revisor é outro motor (quem escreveu não revisa) e só aponta português, grafia, texto cobrindo rosto e fato falso.

## Ajustes

| Data | Era | Ficou | Pedido do Nei |
|---|---|---|---|
| 29/12/2026 | Nei numa faixa no meio | Nei em cima, título no topo, imagem profissional embaixo | "faz outras colocar eu em cima, pode ter títulos no topo e as imagens embaixo" |
| 29/12/2026 | Legenda 68 na emenda | 86, sobre o peito | "um pouco pra cima, pode ser maior um pouco e em maiúsculo" |
| 29/12/2026 | Foto de campanha, 5 de 11 cenas sem manchete | Quadro de filme e manchete em toda cena | "as imagens muito amadora, faltou também manchete junto com as fotos" |
| 30/12/2026 | Nei e cena colados, sem divisão | Fio branco de 22 px (testados e recusados: faixa com a manchete dentro, amarelo, vermelho, azul) | "teria que ter uma faixa na divisão"; "como estava é mais impactante, a faixa poderia ser apenas para dividir, e não quero amarelo"; "mantém o branco" |
| 30/12/2026 | Manchete acabava em 1645 px | Acaba em 1530 px | "nunca texto bem embaixo porque não dá para ver" |
| 30/12/2026 | Primeiro quadro com título, legenda e manchete ao mesmo tempo | Abertura tipo thumb, tela cheia, um gancho só | "a imagem inicial tem que ser impactante como os thumb do pessoal" |
