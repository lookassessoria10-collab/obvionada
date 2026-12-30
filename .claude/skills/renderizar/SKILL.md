---
name: renderizar
description: Gera o MP4 final e a prévia de um episódio. Use quando o usuário pedir para renderizar ou exportar.
argument-hint: "[episódio]"
---

Rode `python3 automacoes/estudio.py render $ARGUMENTS` **em segundo plano pela ferramenta Bash** (run_in_background). `nohup` e `&` não servem: o HyperFrames cancela quando o shell de origem termina.

- Trecho de teste: `python3 automacoes/estudio.py render 001 --inicio 10 --fim 15`.
- Referência sem GPU, 4 núcleos: cerca de 9,6 s de máquina por segundo de vídeo (90 s levaram 14 min). Um vídeo de 10 min leva proporcionalmente mais; avise o usuário.
- Terminou? Rode /revisar. Renderização concluída não é vídeo aprovado.
