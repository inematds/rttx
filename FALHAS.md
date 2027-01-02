# Falhas

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 02/01/2027 | Teto de 75 envios de lote (`TETO_LOTE`, código 5) barrou 5 vídeos sem enviar nada, e o `envio.log` que ficou impedia tentar de novo (só `COTA_DIARIA` era tratada) | `avatar_enviar` trata os dois do mesmo jeito: guarda o log e libera nova tentativa | infra |
| 30/12/2026 | O Whisper pulou 4 s do fim (`x4v-chegou`: "Nada sai antes… é só entrar") e a legenda desse trecho ficou até 0,6 s adiantada; a montagem só avisa em "ouvida diferente" | transcrever só o trecho final e juntar em `montagem/palavras.json`; montar de novo | infra |
| 30/12/2026 | Recorte do painel com texto cortado na direita (`x4v-dorme`, canais e lista); o revisor reprovou duas vezes | recortar na borda da coluna, com 3% de folga para o zoom | prompt |
| 30/12/2026 | Manchete acabava em 1645 px, dentro dos 20% de baixo que o app cobre (o kit já proibia) | `BASE_TX` 1530 | prompt |
| 30/12/2026 | A capa saía no meio da frase (teto de 5,5 s cortando) | sai na pausa da fala entre 3 e 5,5 s; `ate:` na ficha quando não há pausa | prompt |
| 30/12/2026 | O dissolvido do peito apagava o topo do gancho na Gartner | Nei até 800 em vez de 840 | prompt |
