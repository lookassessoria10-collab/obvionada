---
name: pautas
description: Gera e classifica ideias de vídeo de 0 a 100. Use quando o usuário pedir pautas, ideias de vídeo ou o que produzir.
argument-hint: "[quantidade] [tema]"
---

Pedido: $ARGUMENTS (padrão: 10 pautas).

1. Leia `pesquisas/`, `tendencias/`, `concorrentes/`, `relatorios/` recentes e `projetos/` (não repita tema). Se a pesquisa tiver mais de 7 dias, faça /pesquisar antes.
2. Grave `pautas/AAAA-MM-DD.json`: lista de {"titulo","justificativa","fontes":[urls],"notas":{...}}. Notas de 0 a 1 em: crescimento, acima_da_media, curiosidade, comercial, oportunidade_pt, originalidade, facilidade, longo_prazo. **Sem evidência, use null** (não chute): vale 0 e reduz a confiança.
3. Rode `python3 automacoes/estudio.py pontuar pautas/AAAA-MM-DD.json`. Apresente as melhores com pontos, confiança, motivo e fontes, e recomende uma.
