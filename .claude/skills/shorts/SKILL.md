---
name: shorts
description: Produz vídeos verticais originais derivados de um episódio. Use quando o usuário pedir Shorts, Reels ou versão vertical.
argument-hint: "[episódio]"
---

Origem: $ARGUMENTS

1. Escolha 2 ou 3 ideias que se sustentem sozinhas. Para cada uma: `python3 automacoes/estudio.py novo slug-short --vertical --base 001`.
2. Roteiro novo de 20 a 60 s: abertura própria no primeiro segundo, desenvolvimento, conclusão. Não é recorte do longo.
3. Recomponha as cenas em 1080x1920: câmera própria e assunto no centro. Evite 15% no topo, 25% embaixo e 12% à direita (botões do YouTube). Legenda em `y` por volta de 1250.
4. `python3 automacoes/estudio.py tudo NNN`, inspecione quadros e copie para `shorts/`.
5. Aponte para o vídeo completo só quando fizer sentido.
