---
name: narrar
description: Gera narração em português brasileiro, tempos por palavra, legendas SRT e mixagem. Use quando o usuário pedir para narrar, trocar a voz ou corrigir pronúncia.
argument-hint: "[episódio]"
---

Rode `python3 automacoes/estudio.py narrar $ARGUMENTS`.

- Só blocos alterados são refeitos (cache por conteúdo e voz).
- Pronúncia errada: adicione em `configuracoes/pronuncias.json` e rode de novo.
- Voz, velocidade e pausas: `configuracoes/estudio.json` > `voz` (pf_dora, pm_alex, pm_santa). Amostras: `python3 automacoes/estudio.py vozes`.
- Você não ouve o áudio: confira por transcrição (/revisar) e peça ao usuário o julgamento de naturalidade.
- Nunca clone voz de terceiros nem use serviço pago sem autorização.
