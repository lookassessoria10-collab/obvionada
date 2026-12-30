---
name: revisar
description: Controle de qualidade completo do vídeo final. Use quando o usuário pedir revisão, conferência ou validação de um episódio.
argument-hint: "[episódio]"
---

1. Rode `python3 automacoes/estudio.py revisar $ARGUMENTS`. Verifica codec, duração, telas pretas, congelamento, silêncio, volume, textos cortados ou sobrepostos, sincronia por transcrição, legendas e pendências.
2. **Veja** `revisao/folha-de-contato.jpg` e quadros nos cortes. A automação não julga beleza nem clareza.
3. Editorial: cada afirmação do roteiro bate com `fontes.md`? A simulação está rotulada? A thumb promete algo que o vídeo entrega?
4. Complete o checklist de `documentacao/monetizacao.md`.
5. Corrija, renderize de novo se preciso e reporte com honestidade o que falhou.
