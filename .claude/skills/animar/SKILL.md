---
name: animar
description: Cria animações 2D e 3D por código para um episódio. Use quando o usuário pedir animação, cena, gráfico, mapa ou simulação.
argument-hint: "[episódio] [cena]"
---

Pedido: $ARGUMENTS

1. Leia `storyboard.md`, `identidade-visual/guia.md` e a API em `componentes-visuais/nucleo.js` (tempo, placa, legenda, porta) e `componentes-visuais/mundo.js` (predio, farmacia, rua, multidao, carro, luz, ceu).
2. Edite `composicao/cena.js`. **Tudo é função pura de `t`**: sem Math.random (use `sorte(semente)`), sem relógio, sem requestAnimationFrame, sem estado acumulado entre quadros.
3. Sincronize com `tempos.marcas` e `tempos.blocos`, nunca com segundos fixos. Assim, mudar a narração não quebra a cena.
4. Legendas ocupam a faixa inferior: não ponha informação abaixo de 80% da altura. Texto só por `g.texto` ou `g.placa` (é o que o controle de qualidade enxerga).
5. Peça útil para outros episódios vai para `componentes-visuais/`. Efeitos sonoros: `sons.json` (sons em `automacoes/efeitos.py`).
6. Inspecione SEMPRE: `python3 automacoes/estudio.py quadros 001 1.5,8,20` e veja as imagens. Olhe início, meio e fim de cada cena e os cortes.
7. Sem GPU: até ~700 ms por quadro é aceitável. Use InstancedMesh para multidões e sombra parada quando nada se move.
