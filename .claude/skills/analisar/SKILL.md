---
name: analisar
description: Consulta o desempenho dos vídeos publicados e gera relatórios. Use quando o usuário pedir métricas, resultados ou desempenho do canal.
argument-hint: "[--receita]"
---

1. Rode `python3 automacoes/estudio.py analisar $ARGUMENTS`. Sem canal conectado, diga isso e pare: não há dado para inventar.
2. Leia cada vídeo em 24 h, 72 h, 7 e 30 dias. Compare só com vídeos de idade e formato semelhantes.
3. Localize no `roteiro.md` o que acontecia nas quedas e picos da curva de retenção.
4. Separe **observação** de **hipótese** e diga o tamanho da amostra. Com menos de 10 vídeos, não conclua.
5. CTR e impressões: se a API não devolver, peça o CSV do YouTube Studio em `relatorios/`.
6. Escreva em `relatorios/` as próximas ações para título, thumb, gancho e tema.
