# Conectar o canal (quando ele existir)

Precisa ser feito no **seu computador**, porque a autorização abre o navegador. O Claude nunca precisa da sua senha.

1. Crie o canal e verifique o telefone (libera thumbnail própria e vídeos longos).
2. Em https://console.cloud.google.com crie um projeto, ex.: `estudio-youtube`.
3. **APIs e serviços > Biblioteca:** ative *YouTube Data API v3* e *YouTube Analytics API*.
4. **Google Auth Platform > Público-alvo:** tipo Externo; adicione seu e-mail como usuário de teste. Em modo Teste, a autorização costuma expirar em 7 dias; para uso contínuo, passe para Produção.
5. **Clientes > Criar cliente OAuth > App para computador.** Baixe o JSON.
6. Salve como `client_secret.json` em `~/.config/estudio-youtube/` (Windows: `C:\Users\VOCE\.config\estudio-youtube\`). **Fora do projeto. Não cole no chat.**
7. Rode `python automacoes/estudio.py canal` e autorize no navegador, na conta certa.

**Permissões:** leitura primeiro; envio só ao publicar pela primeira vez; receita só com `analisar --receita`. O token fica na mesma pasta, com acesso restrito, e é renovado sozinho. Para revogar: https://myaccount.google.com/permissions

**Regras da API conferidas em 30/12/2026:** upload tem cota própria (100 por dia); desde 02/11/2026 projetos não verificados deixaram de ser travados em privado. Por isso o `private` é **forçado no nosso código**, não uma garantia do Google.

**Servidor MCP:** avaliado e adiado. O Claude Code já controla tudo pelos comandos acima, com menos partes para manter.

**Ainda não testado com uma conta real**, porque o canal não existe.
