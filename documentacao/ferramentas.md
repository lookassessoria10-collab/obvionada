# Diagnóstico e ferramentas (30/12/2026)

## Ambiente em que o piloto foi feito
Contêiner na nuvem do Claude Code, **não o computador do usuário**: Ubuntu 24.04, Intel Xeon 2,1 GHz (4 núcleos), 15 GB de RAM, sem GPU, ~60 GB livres, Node 22.24, Python 3.12, FFmpeg 6.1.1, Git 2.43. Sem GPU, o WebGL roda por software (SwiftShader). Em um PC com placa de vídeo a renderização tende a ser bem mais rápida.

## Em uso
| Ferramenta | Versão | Licença | Papel |
|---|---|---|---|
| HyperFrames | 0.10.82 | Apache 2.0 | Motor de renderização (telemetria desligada) |
| Three.js | 0.188.0 | MIT | Cenas 3D |
| Canvas 2D | - | - | Placas, legendas, transições |
| FFmpeg | 6.1.1 | LGPL/GPL (só como programa) | Áudio, finalização, inspeção |
| Kokoro-82M via kokoro-onnx | 0.7.0, modelo v1.1 | Modelo Apache 2.0, código MIT, espeak-ng GPL 3 (só como ferramenta) | Narração; informa a duração de cada fonema |
| Whisper small via sherpa-onnx | 2.0.4 | MIT / Apache 2.0 | Conferência da fala |
| faster-whisper | 1.2.1 | MIT | Instalado, **sem modelo**: os pesos ficam no Hugging Face, bloqueado aqui. Coloque um modelo CTranslate2 em `ferramentas/modelos/whisper/faster-whisper/` e o `revisar` passa a usá-lo |
| esbuild, playwright-core | ver package.json | MIT / Apache 2.0 | Empacotar e inspecionar quadros |

## Avaliadas e não instaladas
| Ferramenta | Licença | Decisão |
|---|---|---|
| Voicebox | MIT | App de estúdio de voz com interface. Para automação, Kokoro direto em Python faz o mesmo com menos peso |
| Remotion | Própria: grátis para pessoa física e empresa com até 3 funcionários; acima disso, licença paga | Redundante com HyperFrames. Alternativa se precisarmos de React |
| explainer-video | MIT | 133 modelos inspirados em canais famosos. Útil só como estudo: contraria a meta de identidade própria |
| cinecode | MIT | Fluxo parecido com o nosso. Boa referência de roteiro longo |
| rea-video | Apache 2.0 | Analisa vídeos existentes. Útil depois, em /concorrentes |
| Manim | MIT | Ótimo para matemática; instalar quando um episódio pedir |
| papercraft, line-art-animation | MIT | Estilos prontos em código; considerar para variar a direção visual |
| cpp-3d-styles | MIT | C++ sem ganho claro sobre Three.js neste fluxo |
| mcp-for-blender | GPL 3 (MIT até a 2.3.4) | Exige Blender com interface; avaliar no PC com GPU |
| ComfyUI | GPL 3 | Inviável sem GPU. Modelos de 2 a 20+ GB, **cada um com licença própria** |
| neonclipping | AGPL 3 | Recorta vídeo pronto; nossos Shorts são recompostos |
| scarlet | MIT | Editor com interface, para material filmado |

Licenças lidas nos repositórios oficiais. As dos pesos Kokoro vêm do README do kokoro-onnx; confirme na página do modelo.
