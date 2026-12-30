---
name: thumbnail
description: Cria três miniaturas distintas e três títulos. Use quando o usuário pedir thumbnail, capa, miniatura ou título.
argument-hint: "[episódio]"
---

Episódio: $ARGUMENTS

1. Defina 3 conceitos realmente diferentes (ex.: pergunta, contraste, consequência). Até 3 palavras ou 1 número; título e imagem se completam, não se repetem.
2. Edite `miniaturas/miniaturas.js` (modelo: episódio 001), reaproveitando as cenas exportadas de `composicao/cena.js` com câmera própria.
3. Rode `python3 automacoes/estudio.py thumbs 001` e VEJA `thumbnails/_leitura-celular.png`. Se não dá para ler a 336 px, refaça.
4. Saída: 3840x2160 JPEG abaixo de 2 MB. Nada falso ou que o vídeo não entregue.
5. Registre os 3 títulos em `publicacao.json` > `titulos_alternativos`.
