# rttx

Vídeo curto 9:16 com o Nei em cima, manchete e cena de filme embaixo, e uma abertura com força de thumb. Junta o que foi aprendido nos vídeos do 2-20, do assalto e da Gartner, e melhora a cada pedido do Nei.

Não é o `rtex` (reel de N peças) nem o `r7ex` (7 etapas de gatilho).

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

## Quanto custa

Nada por vídeo: imagem pelo Codex e avatar pelo estúdio HeyGen, os dois nas assinaturas; o resto roda na máquina.
