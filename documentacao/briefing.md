# Briefing original do dono do projeto (30/12/2026)

Prompt que deu origem ao estúdio, na íntegra. Em caso de dúvida sobre intenção, vale este texto; decisões posteriores estão no histórico do `CLAUDE.md`.


Quero que você assuma a função de diretor audiovisual, roteirista, pesquisador, editor de vídeos, especialista em crescimento no YouTube e desenvolvedor de automações.

Meu objetivo é criar uma operação de produção de vídeos para canais do YouTube sem aparecer, utilizando inteligência artificial, programação e ferramentas de código aberto.

Quero realizar toda a operação diretamente dentro do Claude Code, através de comandos em linguagem natural.

IMPORTANTE

Não quero desenvolver uma plataforma web.

Não quero dashboard.

Não quero criar um SaaS.

Não quero desenvolver um painel administrativo.

Não quero utilizar Vercel, Supabase ou criar uma aplicação que precise ser acessada pelo navegador para gerenciar a produção.

Quero que você seja o próprio ambiente de produção audiovisual.

Você deverá pesquisar, escrever, programar, gerar cenas, criar animações, gerar narração, editar, renderizar arquivos MP4, produzir thumbnails, preparar Shorts e futuramente publicar os conteúdos no YouTube.

Todo o processo deve acontecer dentro deste projeto local, com arquivos organizados e comandos reutilizáveis.

Você deverá executar efetivamente o trabalho, evitando se limitar a apresentar instruções, planos ou exemplos de código que eu precise implementar manualmente.

---
1. OBJETIVO DO PROJETO
---

Criar uma estrutura local de produção audiovisual automatizada com foco em:

- Monetização no YouTube.
- Crescimento orgânico.
- Aumento da retenção.
- Aumento do tempo de exibição.
- Desenvolvimento de conteúdos originais.
- Redução do custo de produção.
- Produção de vídeos longos.
- Produção de Shorts.
- Análise de tendências.
- Aprendizado com os resultados do canal.
- Desenvolvimento de identidade visual própria.
- Redução da necessidade de intervenção manual.

O canal ainda não foi criado.

Toda a estrutura deverá funcionar independentemente da existência de um canal conectado.

A integração com o YouTube será realizada posteriormente.

O idioma inicial será português brasileiro.

O nicho editorial provisório será documentários sobre negócios, empresas, tecnologia, dinheiro, curiosidades econômicas e o funcionamento de coisas presentes no cotidiano.

A estrutura precisa permitir a mudança de nicho futuramente.

---
2. DIAGNÓSTICO DO COMPUTADOR
---

Antes de instalar qualquer ferramenta, analise o ambiente disponível.

Identifique:

- Sistema operacional.
- Processador.
- Memória RAM.
- Placa de vídeo.
- Memória de vídeo disponível.
- Espaço em disco.
- Versão do Node.js.
- Versão do Python.
- Disponibilidade do Git.
- Disponibilidade do FFmpeg.
- Disponibilidade de aceleração por GPU.
- Dependências já instaladas.

Utilize comandos compatíveis com o sistema operacional encontrado.

Com base nesse diagnóstico, determine a melhor configuração para renderização, geração de voz e animações.

Priorize ferramentas que funcionem localmente.

Evite instalações desnecessárias.

Não instale modelos excessivamente grandes sem apresentar previamente o consumo estimado de armazenamento e processamento.

Não contrate serviços pagos e não utilize APIs com cobrança sem minha autorização.

---
3. PESQUISA E INSTALAÇÃO DAS FERRAMENTAS
---

Acesse os seguintes projetos e consulte suas documentações atuais, requisitos, licenças, compatibilidade e condições de uso comercial.

Ferramentas prioritárias:

https://github.com/heygen-com/hyperframes

https://github.com/doorlessai/explainer-video

https://github.com/mrdoob/three.js

https://github.com/JuneYaooo/rea-video

https://github.com/jamiepine/voicebox

https://huggingface.co/hexgrad/Kokoro-82M

https://github.com/SYSTRAN/faster-whisper

https://github.com/FFmpeg/FFmpeg

Ferramentas complementares:

https://github.com/remotion-dev/remotion

https://github.com/3b1b/manim

https://github.com/ahujasid/mcp-for-blender

https://github.com/Comfy-Org/ComfyUI

https://github.com/iamajmeena/neonclipping

https://github.com/xikhar/papercraft

https://github.com/JDhruv14/line-art-animation

https://github.com/petergpt/cpp-3d-styles

https://github.com/Forward-Future/scarlet

https://github.com/sarpstar/cinecode

Não instale tudo indiscriminadamente.

Avalie quais ferramentas são redundantes e escolha a combinação mais eficiente.

Priorize o HyperFrames como motor inicial de produção audiovisual.

Utilize Three.js e Canvas para criar animações personalizadas.

Utilize FFmpeg para composição, tratamento de áudio e renderização final.

Teste o Voicebox com Kokoro para narração em português brasileiro.

Utilize Faster Whisper para transcrição e sincronização de legendas.

Avalie o Remotion como alternativa quando apresentar vantagens técnicas.

Verifique separadamente a licença de cada biblioteca, modelo de voz, modelo de imagem e recurso audiovisual.

Não presuma que a disponibilidade gratuita de um repositório permite automaticamente o uso comercial de todos os seus componentes.

Examine os scripts de instalação antes de executá-los.

Prefira instalações isoladas dentro do projeto.

Registre as versões utilizadas para garantir que o ambiente possa ser reproduzido.

---
4. ORGANIZAÇÃO DO PROJETO
---

Crie uma estrutura organizada de diretórios contendo:

- configurações
- ferramentas
- automações
- pesquisas
- concorrentes
- tendências
- pautas
- roteiros
- fontes
- identidade-visual
- componentes-visuais
- animações
- imagens
- narrações
- legendas
- projetos
- vídeos-finalizados
- shorts
- thumbnails
- relatórios
- publicações
- testes
- documentação

Cada episódio deverá ter uma pasta individual com todos os seus arquivos de produção.

Crie um arquivo CLAUDE.md na raiz do projeto.

Esse arquivo deverá registrar permanentemente:

- Objetivo do canal.
- Diretrizes editoriais.
- Padrões visuais.
- Tom de voz.
- Ferramentas instaladas.
- Processo de produção.
- Comandos disponíveis.
- Estratégia de monetização.
- Critérios de qualidade.
- Regras de segurança.
- Procedimentos de publicação.
- Histórico das decisões importantes.

Quero que futuras sessões do Claude Code consigam continuar o trabalho sem que eu precise explicar novamente todo o projeto.

---
5. CRIAÇÃO DE SKILLS E COMANDOS
---

Crie habilidades reutilizáveis compatíveis com a versão atual do Claude Code.

Quero conseguir executar o trabalho através de comandos equivalentes a:

/pesquisar

Pesquisar tendências, assuntos e oportunidades.

/concorrentes

Analisar canais e vídeos do nicho.

/pautas

Gerar e classificar ideias de conteúdo.

/roteiro

Produzir um roteiro original e pesquisado.

/storyboard

Transformar o roteiro em uma sequência detalhada de cenas.

/narrar

Gerar narração natural em português brasileiro.

/animar

Produzir animações e elementos visuais por código.

/produzir

Executar o fluxo completo de produção de um vídeo.

/renderizar

Gerar o arquivo final em MP4.

/thumbnail

Criar três alternativas de miniaturas.

/shorts

Produzir vídeos verticais derivados do episódio.

/revisar

Executar o controle de qualidade completo.

/publicar

Preparar ou realizar o upload autorizado no YouTube.

/analisar

Consultar o desempenho dos vídeos publicados.

/proximo

Recomendar o próximo vídeo considerando os resultados.

/automatico

Executar o fluxo completo de pesquisa, seleção, roteiro, produção e preparação para publicação.

Utilize o formato oficial de skills e comandos atualmente suportado pelo Claude Code.

Confirme que os comandos estão disponíveis e funcionando.

Também permita que eu solicite qualquer uma dessas ações em linguagem natural.

---
6. INTELIGÊNCIA DE CONTEÚDO
---

Desenvolva um processo de pesquisa que seja capaz de identificar oportunidades reais de audiência.

Pesquise, conforme os acessos disponíveis:

- YouTube.
- Google Trends.
- Google Notícias.
- Publicações científicas.
- Relatórios empresariais.
- Sites oficiais.
- Portais de notícias.
- Comunidades públicas.
- Perguntas recorrentes dos espectadores.

Utilize APIs oficiais sempre que possível.

Analise conteúdos publicados nas últimas 24 horas, 7 dias, 30 dias e 90 dias.

Identifique vídeos com desempenho muito superior ao histórico habitual do próprio canal.

Considere:

- Visualizações.
- Tempo desde a publicação.
- Média de visualizações do canal.
- Velocidade de crescimento.
- Número de inscritos quando público.
- Interesse demonstrado nos comentários.
- Potencial de busca.
- Potencial de recomendação.
- Concorrência em português.
- Possibilidade de produzir conteúdo original.
- Potencial comercial.

Não invente dados de audiência, retenção, receita ou crescimento de canais concorrentes.

Diferencie dados públicos, estimativas e hipóteses.

Crie um sistema de classificação de pautas de 0 a 100 utilizando inicialmente:

20 pontos para crescimento do assunto.

20 pontos para desempenho acima da média de vídeos relacionados.

15 pontos para curiosidade.

15 pontos para potencial comercial.

10 pontos para oportunidade em português.

10 pontos para originalidade.

5 pontos para facilidade de produção.

5 pontos para relevância no longo prazo.

Apresente as melhores pautas com justificativas e fontes.

Não copie roteiros ou vídeos existentes.

---
7. PRODUÇÃO DOS ROTEIROS
---

Os roteiros devem apresentar linguagem natural, envolvente e adequada ao público brasileiro.

Evite linguagem artificial, exageros, frases motivacionais prontas, repetições e introduções genéricas.

Cada roteiro deverá possuir:

- Pergunta central.
- Gancho inicial.
- Promessa editorial.
- Contextualização.
- Desenvolvimento.
- Descobertas progressivas.
- Dados verificáveis.
- Exemplos concretos.
- Conclusão satisfatória.
- Indicação de outro conteúdo relacionado.

Priorize vídeos de 8 a 15 minutos quando o assunto justificar.

Não aumente artificialmente a duração para alcançar uma meta de tempo.

Os primeiros 30 segundos precisam demonstrar por que o espectador deveria continuar assistindo.

Evite vinhetas demoradas.

Evite pedidos de inscrição antes de entregar conteúdo relevante.

Utilize técnicas de narrativa documental, curiosidade e progressão de informações.

Registre todas as fontes utilizadas.

Verifique individualmente números, datas, acontecimentos e afirmações relevantes.

Sempre que possível, consulte fontes primárias.

Identifique claramente simulações e hipóteses.

---
8. DIREÇÃO VISUAL
---

Quero vídeos com qualidade documental e identidade visual própria.

Priorize:

- Animações 2D.
- Animações 3D.
- Motion graphics.
- Mapas animados.
- Gráficos dinâmicos.
- Infográficos.
- Tipografia animada.
- Simulações.
- Ambientes tridimensionais.
- Movimentos naturais de câmera.
- Iluminação.
- Profundidade.
- Transições contextualizadas.
- Elementos visuais autorais.

Utilize programação para produzir a maior parte possível das cenas.

Evite vídeos compostos apenas por imagens estáticas, zoom automático e narração.

Não transforme o vídeo em uma apresentação de slides.

Cada cena deve ajudar a explicar o assunto apresentado.

Crie componentes visuais reutilizáveis, mas varie composição, enquadramento e narrativa entre episódios.

Utilize referências editoriais de documentários e canais explicativos para estudar ritmo e organização das informações.

Desenvolva uma identidade visual original.

Não reproduza cenas, personagens, marcas gráficas ou ativos protegidos de terceiros sem autorização.

Sempre que precisar de imagens externas, utilize materiais próprios ou com licenciamento adequado.

Mantenha um registro de origem e licença dos recursos utilizados.

---
9. NARRAÇÃO
---

Configure uma solução de narração natural em português brasileiro.

Teste prioritariamente o Kokoro integrado ao Voicebox ou diretamente por Python.

Compare as vozes disponíveis em português brasileiro.

Produza amostras de 20 a 30 segundos para avaliação.

Avalie:

- Naturalidade.
- Pronúncia.
- Entonação.
- Ritmo.
- Pausas.
- Pronúncia de números.
- Pronúncia de nomes estrangeiros.
- Consistência entre diferentes trechos.

Não utilize clonagem de voz de terceiros sem autorização.

Não utilize modelos com restrições comerciais incompatíveis com monetização.

Organize um dicionário de pronúncias para palavras recorrentes.

Produza a narração em blocos para facilitar alterações e evitar a necessidade de gerar todo o áudio novamente.

Se a qualidade das soluções gratuitas for insuficiente, apresente alternativas pagas com estimativa de custo antes de utilizá-las.

---
10. EDIÇÃO E RENDERIZAÇÃO
---

Automatize a sincronização entre:

- Narração.
- Animações.
- Imagens.
- Gráficos.
- Textos.
- Efeitos sonoros autorizados.
- Legendas.

Utilize a duração real da narração para definir o tempo das cenas.

Utilize FFmpeg e ferramentas complementares para a finalização.

Padrão inicial dos vídeos longos:

- Resolução 1920 x 1080.
- Proporção 16:9.
- 30 frames por segundo.
- MP4.
- Codec H.264.
- Áudio AAC.
- Qualidade adequada para publicação no YouTube.

Padrão dos Shorts:

- Resolução 1080 x 1920.
- Proporção 9:16.
- Legendas adaptadas.
- Elementos dentro das áreas seguras.
- Enquadramento próprio para dispositivos móveis.

Gere também:

- Arquivo de legendas SRT.
- Arquivo de narração separado.
- Versão de prévia.
- Versão final.
- Relatório técnico.

Não adicione trilha musical por padrão.

Verifique se existem telas pretas inesperadas, falhas de áudio, cortes incorretos, textos sobrepostos, elementos fora da tela e erros de sincronização.

---
11. THUMBNAILS E TÍTULOS
---

Para cada vídeo, produza três propostas de títulos e três thumbnails realmente distintas.

Trabalhe com:

- Curiosidade legítima.
- Contraste.
- Clareza visual.
- Poucos elementos.
- Boa leitura em celulares.
- Elemento principal reconhecível.
- Complementaridade entre título e imagem.

Evite excesso de texto.

Não utilize informações falsas ou imagens enganosas.

Crie alternativas que possam ser utilizadas nos testes A/B oficiais do YouTube.

Exporte as thumbnails em arquivos separados dentro das especificações atuais da plataforma.

---
12. PRODUÇÃO DE SHORTS
---

A partir de cada vídeo longo, selecione de dois a três assuntos que possam funcionar de maneira independente.

Crie novos roteiros curtos com início, desenvolvimento e conclusão.

Priorize duração entre 20 e 60 segundos quando adequada.

Reorganize as cenas para o formato vertical.

Evite simplesmente cortar o centro do vídeo horizontal.

Produza uma abertura própria para cada Short.

Inclua legendas sincronizadas.

Quando fizer sentido, direcione o espectador para o vídeo completo.

Utilize exclusivamente materiais produzidos pelo próprio projeto ou devidamente licenciados.

---
13. INTEGRAÇÃO FUTURA COM O YOUTUBE
---

Prepare uma integração local utilizando:

- YouTube Data API v3.
- YouTube Analytics API.
- OAuth 2.0.
- Bibliotecas oficiais do Google.

Avalie a criação de um servidor MCP local para permitir que eu controle o canal através do próprio Claude Code.

Não desenvolva uma interface web de administração.

A integração deverá permitir:

- Identificar o canal conectado.
- Consultar os dados do canal.
- Pesquisar vídeos públicos.
- Consultar vídeos publicados.
- Enviar vídeos.
- Definir títulos.
- Definir descrições.
- Enviar thumbnails.
- Enviar legendas.
- Configurar playlists.
- Agendar publicações.
- Consultar visualizações.
- Consultar tempo de exibição.
- Consultar retenção.
- Consultar inscritos.
- Consultar receitas quando autorizado.

O canal ainda não existe.

Portanto, implemente inicialmente um modo local que não dependa de credenciais.

Quando eu decidir conectar o canal, explique exatamente como configurar o Google Cloud e autorizar o acesso.

Nunca solicite minha senha do Google.

Utilize autenticação pelo navegador oficial.

Não exponha tokens, chaves ou segredos nos arquivos públicos, logs ou repositórios.

Utilize o menor conjunto de permissões necessário.

Implemente renovação segura de credenciais e tratamento de erros.

Por padrão, todo upload deverá ser explicitamente configurado como privado até que eu aprove a publicação.

Não publique conteúdo publicamente sem autorização.

Implemente proteção contra uploads duplicados.

Verifique os requisitos oficiais vigentes da API antes de desenvolver a integração.

---
14. MONETIZAÇÃO E POLÍTICAS
---

Consulte as políticas oficiais atuais do YouTube.

Verifique especialmente:

- Programa de Parcerias do YouTube.
- Requisitos de monetização.
- Conteúdo reutilizado.
- Conteúdo repetitivo.
- Conteúdo produzido em massa.
- Conteúdo sintético.
- Direitos autorais.
- Adequação para anunciantes.
- Políticas contra spam.

Considere as mudanças anunciadas para fevereiro de 2027 e confirme as regras vigentes antes de realizar cálculos.

Não utilize técnicas artificiais de crescimento.

Não compre visualizações ou inscritos.

Não utilize bots de engajamento.

Não produza conteúdo genérico em massa.

Crie uma lista de verificação de elegibilidade para monetização antes de finalizar cada episódio.

Registre quando houver necessidade de declarar conteúdo sintético ou publicidade.

---
15. ANÁLISE DE RESULTADOS
---

Depois que o canal estiver conectado, crie relatórios locais em Markdown e CSV.

Analise os vídeos após:

- 24 horas.
- 72 horas.
- 7 dias.
- 30 dias.

Considere, conforme disponibilidade oficial:

- Impressões.
- Taxa de cliques.
- Tempo médio assistido.
- Retenção.
- Percentual assistido.
- Inscritos conquistados.
- Origem de tráfego.
- Espectadores recorrentes.
- Receita.
- RPM.
- Custo de produção.

Compare vídeos semelhantes e identifique padrões.

Utilize os resultados para orientar os próximos roteiros, títulos, thumbnails e decisões editoriais.

Quando houver poucos dados, indique a incerteza.

Não apresente hipóteses como conclusões comprovadas.

---
16. AUTOMAÇÃO RECORRENTE
---

Prepare o projeto para futuramente executar rotinas automáticas de pesquisa e produção.

Avalie:

- Tarefas agendadas do Claude Code.
- Agendador de Tarefas do Windows.
- Scripts locais.
- Rotinas compatíveis com o sistema operacional.

Quero conseguir programar atividades como:

- Pesquisar tendências diariamente.
- Gerar dez pautas por semana.
- Produzir dois documentários por semana.
- Gerar quatro Shorts por semana.
- Analisar os resultados dos vídeos publicados.

Não ative essas rotinas antes de validar o primeiro episódio e receber minha autorização.

Diferencie tarefas que dependem do computador ligado, tarefas que dependem da sessão do Claude e tarefas que exigem APIs pagas ou infraestrutura externa.

---
17. PRIMEIRA ENTREGA
---

Comece agora pela configuração e validação do ambiente.

Execute as seguintes etapas:

1. Diagnosticar meu computador.

2. Consultar os repositórios indicados.

3. Criar a estrutura de diretórios.

4. Criar o CLAUDE.md.

5. Instalar e configurar as ferramentas essenciais compatíveis.

6. Criar as skills reutilizáveis.

7. Testar a geração de narração em português brasileiro.

8. Testar a produção de animações por código.

9. Testar a renderização em MP4.

10. Produzir um vídeo piloto original de 60 a 90 segundos.

O tema do vídeo piloto será:

Por que existem tantas farmácias na mesma rua?

Realize uma pesquisa antes de escrever o roteiro.

O vídeo deverá apresentar:

- Gancho inicial.
- Narração em português brasileiro.
- Animação de uma rua comercial.
- Representação visual de diferentes farmácias.
- Movimentos de câmera.
- Informações verificadas.
- Gráficos ou simulações contextualizadas.
- Legendas sincronizadas.
- Conclusão.
- Thumbnail.

O vídeo deve ser produzido efetivamente.

Não entregue apenas um arquivo HTML com uma animação.

Quero receber o arquivo MP4 reproduzível, os arquivos-fonte, a narração, as legendas e a thumbnail.

Antes da entrega, assista ou inspecione quadros representativos da renderização, valide a presença de áudio e confira as características técnicas do arquivo.

Ao finalizar, apresente:

- Ferramentas instaladas.
- Ferramentas que não puderam ser utilizadas.
- Motivos de eventuais incompatibilidades.
- Tempo de processamento.
- Custo efetivo.
- Localização dos arquivos.
- Como solicitar o próximo vídeo.
- O que ainda precisa ser configurado.

Não interrompa o trabalho após a elaboração do planejamento.

Execute todas as etapas que estiverem tecnicamente disponíveis.

Se uma ferramenta falhar, investigue a causa e procure uma alternativa compatível antes de abandonar a tarefa.

Não presuma que uma instalação ou renderização foi bem-sucedida sem verificar o resultado.

O objetivo desta primeira execução é comprovar que conseguimos produzir vídeos completos diretamente pelo Claude Code, sem precisar desenvolver uma plataforma.
