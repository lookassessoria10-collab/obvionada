# Estúdio de vídeos para YouTube

Produção de documentários e Shorts em português brasileiro, sem apresentador, inteiramente por código: pesquisa, roteiro, narração, animação 3D, renderização, revisão e pacote de publicação. Quem opera é um agente de programação (Claude Code ou Codex), em linguagem natural. Não há site, painel nem serviço pago.

**Estado:** o piloto (episódio 001, "Por que existem tantas farmácias na mesma rua?", 89,7 s) está pronto e aprovado na revisão automática. O canal ainda não existe e nada foi publicado. O envio ao YouTube só foi testado em simulação. Nenhum Short foi produzido.

## Instalação
Requisitos no sistema:

| Programa | Versão |
|---|---|
| Python | 3.12 a 3.14 |
| Node.js | 22.19 ou mais novo |
| FFmpeg e ffprobe | testado com 6.1.1 |
| Google Chrome ou Chromium | outro caminho: variável `CHROME_ESTUDIO` |

```bash
git clone https://github.com/lookassessoria10-collab/obvionada
```
```bash
cd obvionada
```
```bash
python3 ferramentas/instalar.py
```

O instalador cria tudo dentro do projeto (cerca de 1,7 GB em disco), confere a soma SHA-256 dos arquivos do Kokoro e repete downloads interrompidos. Baixa de PyPI, npm e GitHub Releases. Levou de 2 a 3 minutos em Linux; Windows e macOS são previstos no código, mas **não foram testados**.

Teste rápido:
```bash
python3 automacoes/estudio.py narrar 001
```
```bash
python3 automacoes/estudio.py quadros 001 8,40
```

## Arquitetura
```
roteiro.md ──narrar.py──> narracao/tempos.json ──montar.py──> composicao/index.html ──HyperFrames──> _bruto.mp4
                │              legendas.srt            ▲                                                │
                └─> narracao.wav ──efeitos.py──> mix.wav │                                             FFmpeg
                                      ▲                  │                                                │
                                  sons.json     cena.js + componentes-visuais/        saida/NNN-slug.mp4 + previa.mp4
                                                                                                          │
                                                       relatorio-tecnico.md + folha-de-contato.jpg <──revisar.py
```

Três ideias sustentam o projeto:
1. **A narração manda no tempo.** O Kokoro informa a duração de cada fonema; daí sai o instante exato de cada palavra. O roteiro contém marcas (`{nome}`) e as cenas usam `tempos.marcas.nome`.
2. **Cada quadro é função pura de `t`.** O HyperFrames pede quadros fora de ordem e em paralelo, então nada pode depender do quadro anterior nem do relógio.
3. **A revisão mede o arquivo final.** Codec, duração, telas pretas, congelamento, silêncio, volume, textos cortados ou sobrepostos e transcrição da fala comparada ao roteiro.

### Pastas
| Caminho | Conteúdo |
|---|---|
| `automacoes/` | Código Python e Node. Entrada única: `estudio.py` |
| `componentes-visuais/` | `nucleo.js` (tempo, curvas, placas, legendas, transição) e `mundo.js` (prédios, farmácias, ruas, carros, multidão) |
| `configuracoes/` | `estudio.json` (nicho, voz, vídeo, áudio), `pronuncias.json`, `modelo-episodio/` |
| `projetos/NNN-slug/` | Tudo de um episódio |
| `.claude/skills/` | 16 skills: as instruções (prompts) de cada etapa |
| `identidade-visual/` | Guia visual e fonte Archivo |
| `pesquisas/`, `pautas/` | Pesquisa e pautas pontuadas |
| `ferramentas/` | Instalador, `requisitos.txt` e `motor/` (npm), com versões exatas |
| `documentacao/` | Ferramentas e licenças, YouTube, automação, monetização, briefing original |
| `testes/` | Travas de publicação e texto das amostras de voz |
| demais pastas | Material avulso ou compartilhado; começam vazias |

## Comandos
`python3 automacoes/estudio.py <comando>`; o script usa sozinho o ambiente virtual.

| Comando | Faz |
|---|---|
| `novo slug [--vertical] [--base 001]` | Cria a pasta do próximo episódio (`--vertical` = Short) |
| `narrar 001` | Narração, tempos, SRT e mixagem |
| `quadros 001 1.5,8,20 [--escala 0.5]` | PNG de instantes, em `revisao/quadros/` |
| `render 001` | MP4 final e prévia |
| `render 001 --inicio 10 --fim 15` | Só um trecho, em `saida/_bruto.mp4` |
| `thumbs 001` | Três miniaturas em 3840x2160 |
| `revisar 001` | Controle de qualidade; exige o MP4 final |
| `tudo 001` | narrar + render + thumbs + revisar |
| `vozes [--texto "..."]` | Amostras das três vozes pt-BR em `testes/vozes/` |
| `pontuar pautas/X.json` | Classifica pautas de 0 a 100 |
| `publicar 001` | Simula o envio. `--enviar` faz upload **privado** |
| `canal`, `buscar "termo" [--dias 30]`, `analisar [--receita]` | Exigem canal conectado |

No Claude Code, as skills são comandos: `/pesquisar` `/concorrentes` `/pautas` `/roteiro` `/storyboard` `/narrar` `/animar` `/produzir` `/renderizar` `/thumbnail` `/shorts` `/revisar` `/publicar` `/analisar` `/proximo` `/automatico`. Também basta pedir: "produza um vídeo sobre por que a farmácia do bairro está fechando". Outros agentes: veja `AGENTS.md`.

## Ferramentas e dependências
| Ferramenta | Versão | Papel | Licença |
|---|---|---|---|
| HyperFrames | 0.10.82 | Renderização de HTML em vídeo | Apache 2.0 |
| Three.js | 0.188.0 | Cenas 3D | MIT |
| esbuild / playwright-core | 0.28.2 / 1.66.1 | Empacotar / inspecionar quadros | MIT / Apache 2.0 |
| Kokoro-82M via kokoro-onnx | 0.7.0 | Narração | Modelo Apache 2.0, código MIT |
| Whisper small via sherpa-onnx | 2.0.4 | Conferência da fala | MIT / Apache 2.0 |
| FFmpeg | do sistema | Áudio e finalização | LGPL/GPL |

Lista completa em `ferramentas/requisitos.txt` e `ferramentas/motor/package-lock.json`. Avaliação das ferramentas descartadas em `documentacao/ferramentas.md`.

## Arquivos grandes: fora do repositório
| Arquivo | Tamanho | Como recriar | Compartilhar à parte? |
|---|---|---|---|
| `projetos/001-*/saida/*.mp4` e `videos-finalizados/001-*.mp4` | 96 MB (o mesmo vídeo) | `render 001` | **Sim**, se for preciso o arquivo exato já aprovado |
| `projetos/001-*/saida/previa.mp4` | 6 MB | `render 001` | Opcional, para ver no celular |
| `projetos/001-*/narracao/*.wav` e `blocos/` | 25 MB | `narrar 001` | Não |
| `testes/vozes/*.wav` | 3,5 MB | `vozes` | Opcional, para escolher a voz |
| `ferramentas/modelos/` (Kokoro e Whisper) | ~700 MB | `instalar.py` | Não |
| `ferramentas/venv/`, `node_modules/` | ~1 GB | `instalar.py` | Não |

Para recriar o episódio 001 inteiro:
```bash
python3 automacoes/estudio.py tudo 001
```
Em 4 núcleos sem placa de vídeo, a renderização do piloto levou 14 min 18 s. O vídeo recriado deve ser equivalente, não idêntico byte a byte.

Os MP4 e WAV finais não têm cópia no GitHub. Guarde-os em disco ou em um serviço de arquivos; o GitHub recusa arquivos acima de 100 MB.

## Segurança
- Upload sempre `private`, forçado no código; agendar exige autorização por episódio; duplicatas são bloqueadas; sem revisão aprovada não há envio. Teste: `ferramentas/venv/bin/python testes/testar_travas.py`.
- Credenciais do YouTube ficam em `~/.config/estudio-youtube/`, fora do projeto. Passo a passo em `documentacao/conectar-youtube.md`.
- Não há segredos neste repositório. Não adicione.

## Licença
Nenhuma licença de uso foi definida para o código, os roteiros e os vídeos deste repositório: todos os direitos reservados ao dono. Componentes de terceiros seguem as próprias licenças; os recursos de cada episódio estão em `licencas.md`.
