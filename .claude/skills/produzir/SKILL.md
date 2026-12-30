---
name: produzir
description: Executa a produção completa de um vídeo, da pesquisa ao MP4 revisado. Use quando o usuário pedir para produzir ou criar um vídeo sobre um tema.
argument-hint: "[tema]"
---

Tema: $ARGUMENTS

Execute sem parar entre etapas, seguindo cada skill: /roteiro, /storyboard, /narrar, /animar, /thumbnail, /renderizar, /revisar. Depois, /shorts se o vídeo passar de 3 min.

- Inspecione quadros antes de renderizar tudo; corrija o que a revisão apontar e renderize de novo.
- Preencha `publicacao.json` (3 títulos, descrição com fontes, declaração de conteúdo sintético), `licencas.md` e o checklist de `documentacao/monetizacao.md`.
- Copie o MP4 aprovado para `videos-finalizados/` e registre a decisão relevante no histórico do CLAUDE.md.
- Entregue: MP4, thumbs, SRT, relatório, tempo e custo. Não publique nada.
