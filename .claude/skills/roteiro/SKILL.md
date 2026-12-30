---
name: roteiro
description: Escreve roteiro original e pesquisado em português brasileiro. Use quando o usuário pedir roteiro, texto ou narração de um vídeo.
argument-hint: "[tema ou episódio]"
---

Tema: $ARGUMENTS

1. Se não houver pasta, crie: `python3 automacoes/estudio.py novo slug-do-tema`.
2. Pesquise e preencha `fontes.md` ANTES de escrever: cada número, data e fato com link, data e nível (primária / secundária / não confirmado). Prefira fonte primária. O que não confirmar, corte.
3. Escreva `roteiro.md` no formato do modelo (`## bloco: id`, `{marca}` onde a imagem reage, `[tela|fala]` para números). Exemplo completo: `projetos/001-farmacias-na-mesma-rua/roteiro.md`.
4. Estrutura: pergunta central, gancho nos 5 s iniciais, promessa até 30 s, contexto, descobertas progressivas, dado verificável, exemplo concreto, virada, conclusão que responde à pergunta, ponte para outro vídeo (quando existir).
5. Longos: 8 a 15 min só se o assunto sustentar. Cerca de 155 palavras por minuto na velocidade atual.
6. Tom: conversa inteligente, frases curtas, "pra" e "a gente" quando natural. Proibido: "você não vai acreditar", "neste vídeo vamos", frase motivacional, repetição, pedido de inscrição antes de entregar valor. Simulação e hipótese são ditas como tal.
7. Leia em voz alta mentalmente, corte 10% e confira cada afirmação contra `fontes.md`.
