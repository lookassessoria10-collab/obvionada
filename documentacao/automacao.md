# Automação recorrente (preparada, NADA ativado)

Só ligar após aprovar o piloto e autorizar explicitamente.

| Opção | Computador ligado? | Sessão aberta? | Arquivos | Serve para |
|---|---|---|---|---|
| Tarefa agendada na nuvem do Claude Code | Não | Não | Precisa de repositório no GitHub | Pesquisa diária, pautas |
| Tarefa agendada no app desktop | Sim, acordado e com o app aberto | Não | Locais | **Produção e renderização** |
| `/loop` | Sim | Sim | Locais | Acompanhar algo durante a sessão |
| Agendador do Windows / cron + `estudio.py` | Sim | Não | Locais | Só etapas sem IA: renderizar, analisar |

Plano sugerido: pesquisa diária 7h40 (`/pesquisar`); domingo, 10 pautas (`/pautas`); terça e sexta, um episódio (`/produzir`) com 2 Shorts; diariamente, `/analisar` após conectar o canal. Consome a franquia do plano do Claude; não exige API paga.

Comece com 1 longo por semana. O gargalo é a revisão humana, não a máquina.
