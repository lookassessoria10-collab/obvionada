---
name: pesquisar
description: Pesquisa tendências, assuntos e oportunidades de audiência para o canal. Use quando o usuário pedir para pesquisar um tema, buscar tendências ou descobrir o que está em alta.
argument-hint: "[tema ou nicho]"
---

Tema: $ARGUMENTS (vazio = nicho em `configuracoes/estudio.json`).

1. Pesquise na web em janelas de 24 h, 7, 30 e 90 dias: notícias, Google Trends, relatórios de empresas, sites oficiais, artigos científicos, comunidades e perguntas recorrentes.
2. Com o canal ou a API conectados, rode `python3 automacoes/estudio.py buscar "termo" --dias 30` para achar vídeos acima da mediana do próprio canal. Sem isso, use só o que for visível em busca pública e diga o que ficou sem dado.
3. Marque cada informação como **dado público**, **estimativa** ou **hipótese**. Nunca invente audiência, retenção, receita ou crescimento.
4. Salve em `pesquisas/AAAA-MM-DD-tema.md` (ou `tendencias/` para radar geral): achados, links, datas, lacunas e 3 a 5 ângulos ainda não explorados em português.
