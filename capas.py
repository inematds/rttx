"""capas.py — a arte da abertura: thumb vertical com UM gancho desenhado dentro pelo Codex image_gen (assinatura)."""
ESTILOS = {
 'manchete':       'Letras sans condensadas extra-bold, brancas, com a palavra-chave em amelo-vivo #FACC15; sombra dura; cena escura com um frio e um quente.'.replace('amelo','amarelo'),
 'poster-filme':   'Pôster de filme de suspense: letras pesadas enormes de ponta a ponta, vermelho-sangue e branco, luz dramática de cima, pretos profundos.',
 'numero-gigante': 'O número ou a palavra-chave é um objeto 3D enorme (metal, concreto ou vidro) dentro da cena, com peso, sombra e reflexo reais; o resto do gancho em branco menor, colado nele.',
 'tarja':          'O gancho em duas tarjas inclinadas sólidas, uma amarela #FACC15 com letras pretas e outra vermelha com letras brancas, como fita de isolamento sobre a cena.',
 'letreiro':       'O gancho é feito de matéria da própria cena (pichado no muro, aceso em letreiro, rasgado no metal), gigante, com a luz dele batendo nas pessoas.',
}
PEDIDO = """Use a ferramenta de geração de imagem (image_gen) para criar UMA imagem VERTICAL 2:3 (1024x1536): a capa de um vídeo curto, no nível das thumbs dos maiores canais do YouTube. Ela tem de PARAR o dedo de quem rola o feed, em meio segundo, numa tela de celular.

GANCHO escrito na imagem, com esta grafia exata, acentos incluídos: "{gancho}"
Nenhum outro texto, número, logotipo ou marca em lugar nenhum.

Cena: {cena}

Estilo do gancho: {estilo}

Composição obrigatória, de cima para baixo:
- 0% a 30% da altura: só fundo escuro e quase vazio, continuação da cena (ali entra outra imagem por cima). Nenhuma letra e nenhum rosto.
- 32% a 56%: o GANCHO, gigante, em no máximo duas linhas, ocupando perto de 85% da largura, inteiro dentro da margem, sem nada cobrindo as letras.
- 56% a 86%: o assunto, enorme e perto da câmera, com emoção extrema e verdadeira. UM assunto só.
- 86% a 100%: chão ou sombra, nada importante.
Contraste altíssimo, uma cor dominante, fundo simples: se a imagem virar um selo de 2 cm, o gancho e a emoção ainda se leem.
Fotografia de cinema real: pele com poros, luz motivada pela cena, expressão flagrada e não posada. Nada de banco de imagem, plástico, CGI, holograma, cérebro digital, pessoa famosa ou excesso de objetos. Robô, se houver, é humanoide industrial realista com visor preto, nunca fofo.
{ref}Salve o arquivo final exatamente como ./arte.png neste diretório e responda só com o texto que ficou escrito na imagem."""

# cenas de dentro do vídeo: quadro de filme, não banco de imagem (crítica do Nei, 29/12/2026)
CENA = """Use a ferramenta de geração de imagem (image_gen) para criar UMA imagem horizontal 3:2 (1536x1024).
Estilo: quadro de longa-metragem premiado, fotografado por um grande diretor de fotografia, no nível de um comercial de cinema. Câmera de cinema full frame, lente 35 a 85 mm, pouca profundidade de campo, três planos de profundidade (algo na frente, o herói, o fundo). Lugar real, com objetos e marcas de uso; luz motivada pela própria cena, contraste alto, sombras com detalhe, cor de cinema com um frio e um quente. Pele com poros e imperfeições; roupa amassada de verdade.
Atuação: flagrante de um momento de verdade, emoção no rosto. Ninguém posa, ninguém sorri para a câmera. Nada de cara de banco de imagem, montagem recortada, fundo liso de estúdio, brilho de plástico ou aparência de CGI.
Composição: um assunto grande e claro, entendido em 1 segundo na tela de um celular. Assunto e rostos nos 60% centrais da largura; rostos inteiros nos 40% de cima da altura, com uma folga pequena acima da cabeça; da metade para baixo é escuro e simples, sem rosto nem mão importante, porque ali entra uma manchete grande.
Proibido: qualquer texto, letra, número, placa legível, logotipo, marca ou marca d'água; holograma, cérebro digital, circuito; pessoa famosa.
{ref}Salve o arquivo final exatamente como ./arte.png neste diretório e responda só 'ok'.

Cena: {cena}"""
