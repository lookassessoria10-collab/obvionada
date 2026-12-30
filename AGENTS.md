# Instruções para agentes de programação

Vale para Codex e outros agentes. **Leia também o `CLAUDE.md`**: ele guarda as regras editoriais, de segurança e o histórico de decisões, e se aplica a você. O `README.md` traz arquitetura, comandos e instalação. A intenção original do dono está em `documentacao/briefing.md`.

Responda em português brasileiro. O dono pede em linguagem natural e espera o trabalho feito, não instruções. Não crie site, painel, SaaS nem serviço hospedado.

## Primeiros passos
1. `ferramentas/venv` não existe? Rode `python3 ferramentas/instalar.py` (precisa de rede: PyPI, npm, GitHub Releases; baixa ~700 MB só de modelos).
2. Confirme: `python3 automacoes/estudio.py narrar 001` deve terminar em cerca de 89,7 s de áudio e 40 legendas.
3. Confirme: `python3 automacoes/estudio.py quadros 001 8,40` deve dizer `erros: 0`. Abra os PNGs em `projetos/001-*/revisao/quadros/`.
4. `ferramentas/venv/bin/python testes/testar_travas.py` deve dizer `travas ok`.

Um clone novo não traz MP4 nem WAV. `revisar 001` falha até você rodar `narrar` e `render`.

## Skills
Cada etapa tem instruções em `.claude/skills/<nome>/SKILL.md`. No Claude Code são comandos; se o seu ambiente não os carrega, **abra o arquivo e siga-o** quando o pedido corresponder. `$ARGUMENTS` é o texto do pedido; `/outra-skill` significa "siga aquele SKILL.md".

| Pedido | Arquivo |
|---|---|
| Vídeo completo | `produzir` (encadeia as demais) |
| Tema, tendências, concorrência | `pesquisar`, `concorrentes`, `pautas`, `proximo` |
| Texto e cenas | `roteiro`, `storyboard` |
| Voz e legendas | `narrar` |
| Cenas, miniaturas, vertical | `animar`, `thumbnail`, `shorts` |
| Exportar e conferir | `renderizar`, `revisar` |
| YouTube | `publicar`, `analisar` |

`automatico` só com pedido explícito.

## Contratos do código
**`roteiro.md`**
- `## bloco: id` abre um bloco de áudio, com cache próprio. O id não pode repetir o nome de uma marca.
- `{marca}` antes de uma palavra registra o instante dela em `tempos.marcas`.
- `[tela|fala]` separa legenda e pronúncia: `[94 mil|noventa e quatro mil]`. Números sempre assim.
- Pronúncias recorrentes vão em `configuracoes/pronuncias.json`.

**`narracao/tempos.json`** (gerado; não edite): `duracao`, `marcas{nome: s}`, `blocos{id: [ini, fim]}`, `palavras[]`, `legendas[]`.

**`composicao/cena.js`**
- Chama `palco({ L, A, tempos, montar })`; `montar` devolve `desenhar(t, { renderer, g })`.
- `desenhar` é função pura de `t`. Proibido: `Math.random`, `Date`, `requestAnimationFrame`, acumular estado entre quadros. Use `sorte(semente)`, `prog`, `entra`, `vai`, `chaves`.
- Nunca segundos fixos: ancore em `tempos.marcas` ou `tempos.blocos`.
- Textos passam por `g.texto`, `g.placa`, `g.legenda` ou `g.fonteDado`, que registram a caixa usada pela revisão. Texto desenhado direto no canvas escapa do controle de qualidade.
- `rende(renderer, cena, camera, sombraViva)`: deixe `sombraViva` falso se nada que projeta sombra se move; sem GPU é o maior custo.

**`sons.json`**: lista de `{som, em, dt, db, pan}`. `em` é marca, bloco, `<bloco>_fim` ou `FIM`. Os sons são sintetizados em `automacoes/efeitos.py`.

**Shorts**: `novo slug --vertical --base 001`. O arquivo `.vertical` na pasta troca a saída para 1080x1920. Recomponha a cena; não recorte a horizontal.

## Fluxo seguro de mudança
1. Mudou cena ou componente: veja `quadros` nos cortes, no meio das cenas e ao longo do caminho da câmera. O texto pode estar certo e um poste cobrir o letreiro.
2. Teste um trecho: `render 001 --inicio 10 --fim 15`.
3. Renderize inteiro e rode `revisar`. Pronto = `APROVADO` **e** `folha-de-contato.jpg` vista por você.
4. Mudou `componentes-visuais/`, `narrar.py` ou `efeitos.py`: confira que o episódio 001 continua correto.
5. Mudou `youtube.py`: rode `testar_travas.py`. Não enfraqueça uma trava para o teste passar.

O render leva vários minutos: rode no recurso de segundo plano do seu ambiente ou com limite de tempo folgado. Com `nohup ... &` o HyperFrames cancela ao perder o processo pai.

## Armadilhas conhecidas
- Rede restrita: Hugging Face, YouTube e sites de notícias podem estar bloqueados. Diga o que não conseguiu abrir; não apresente trecho de busca como fonte lida.
- faster-whisper está instalado sem modelo; a revisão usa Whisper small via sherpa-onnx.
- Agentes não ouvem áudio: transcrição correta não prova voz natural. Isso é avaliação do dono.
- Windows e macOS não foram testados. Mantenha `pathlib` e o tratamento de `.cmd` em `comum.rodar`.
- O lint do HyperFrames acusa `Math.random` e `requestAnimationFrame` dentro do Three.js; não são usados.

## Limites
- Nunca publique, agende ou use `publicar --enviar` sem "sim" explícito do dono para aquele episódio. Nunca mude `publicacao_autorizada` por conta própria.
- Nunca peça nem grave senha, token ou `client_secret`. Nada pago, nenhum modelo acima de 1 GB, nenhuma rotina agendada sem autorização.
- Não clone vozes. Todo recurso novo entra em `licencas.md`; todo número novo, em `fontes.md`.
- O repositório é **público**. Antes de cada commit confira `git status` e o diff; não versione MP4, WAV, modelos nem credenciais.

## Onde melhorar
- Testar a instalação em Windows e macOS.
- Produzir o primeiro Short e o primeiro longo de 8 a 15 min; medir o tempo de render.
- Ampliar `mundo.js` com ambientes além da rua comercial, para os episódios não ficarem parecidos.
- Testar OAuth, envio privado e relatórios com um canal real, quando existir.
- Criar testes para `narrar.py` (marcas, legendas) e `montar.py`.

Decisão relevante tomada? Registre uma linha no histórico do `CLAUDE.md`.
