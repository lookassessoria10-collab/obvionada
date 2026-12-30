---
name: publicar
description: Prepara ou realiza o upload autorizado no YouTube, sempre como privado.
argument-hint: "[episódio]"
---

Episódio: $ARGUMENTS

1. Rode `python3 automacoes/estudio.py publicar $ARGUMENTS` (simulação: valida e monta o pacote, não envia nada). Mostre título, descrição, thumb e declarações.
2. Só envie com `--enviar` depois de um "sim" explícito do usuário **nesta conversa** e para **este** episódio. O upload é sempre privado.
3. Tornar público ou agendar (`agendar_utc` + `publicacao_autorizada`) exige outra autorização explícita. Nunca altere esses campos por conta própria.
4. Sem canal conectado: siga `documentacao/conectar-youtube.md`. Nunca peça senha, token ou client_secret no chat.
5. "Upload duplicado bloqueado" não se contorna: confira o YouTube Studio com o usuário.
