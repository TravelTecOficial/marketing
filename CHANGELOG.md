# CHANGELOG — Marketing da Travel Tec

## v2026.12.19 — 02/12/2026
- App do diagnóstico de IA, etapa 3: relatório por e-mail para a agência de viagens pelo SMTP do site (snippet WPCode 13793, rota protegida no WordPress) e diagnóstico completo no lead do CRM. 2ª tentativa no Google quando o DataForSEO falha. Detalhes em `iscas/app-diagnostico-ia-plano.md`.

## v2026.12.18 — 02/12/2026
- App do diagnóstico de IA, etapa 2 (aprovada pelo Daniel): fluxo n8n publicado e ligado na página 13791. Depois do formulário, a página mostra a tela de espera e o resultado na hora (ChatGPT, quem aparece no lugar, os 3 pontos). Testado de ponta a ponta. Código em `iscas/app-diagnostico-ia-pagina.html`.

## v2026.12.17 — 02/12/2026
- App do diagnóstico de IA, etapa 1: fluxo no n8n criado e testado (não publicado), id `Pu2tOwQX7V9wdaSr`. Valida CNPJ ativo (BrasilAPI), 1 diagnóstico por agência de viagens, pergunta ao ChatGPT e ao Google pelo DataForSEO e lê o site. Testado com 2 agências de viagens reais de Gramado. Detalhes em `iscas/app-diagnostico-ia-plano.md`.

## v2026.12.16 — 02/12/2026
- Landing do diagnóstico de IA PUBLICADA (aprovação do Daniel): https://traveltec.com.br/diagnostico-ia-agencia-de-viagens/ (página 13791).
- Formulário ligado como o das outras páginas: nome "Diagnóstico Travel Tec" (envia ao n8n/CRM pelo snippet WPCode 13403) + e-mail com todos os campos para o SAC. Até o app existir, o diagnóstico é enviado manualmente.
- Plano do app: `iscas/app-diagnostico-ia-plano.md` (aguardando OK).

## v2026.12.15 — 02/12/2026
- Landing do diagnóstico grátis de IA montada como RASCUNHO (não publicada): página 13791, slug `/diagnostico-ia-agencia-de-viagens/`, com o texto aprovado pelo Daniel (`iscas/landing-diagnostico-ia.md`). Widgets V3 clonados do estilo da landing de sites (8340), gravados pela API do WordPress.
- Formulário só visual (sem e-mail, sem redirecionamento, sem n8n/CRM); o app entra na próxima etapa.
- Cloudflare (autorizado pelo Daniel): regra "Bloqueio" agora ignora `/wp-json/mcp/` e `/wp-json/wp/v2/` com cabeçalho de autenticação, para editar o site a partir da nuvem.

## v2026.12.14 — 02/12/2026
- Reels 04 (motion graphic do Agente SDR da Travel Tec para agências de viagens) montado no Reels Studio (`Documents/Motion/sdr01`) e APROVADO pelo Daniel. Render: `Motion/sdr01/render/sdr01_reels.mp4` (45 s); cópia em `Motion-graphics/AgenteSDR/sdr01_reels.mp4` (fora do git).
- Conversa do agente simulada (chat + cartão de lead qualificado); prints do painel não usados (dados de teste). Vídeos do Daniel em `AgenteSDR/videos`. Música provisória: a mesma dos outros Reels.
- Narração e status em `instagram/organico/reels-04-agente-sdr-narracao.md`. Ainda não publicado.

## v2026.12.13 — 02/12/2026
- Reels 03 (motion graphic do Social Media da Travel Tec para agências de viagens) montado no Reels Studio (`Documents/Motion/social01`) e APROVADO pelo Daniel. Render: `Motion/social01/render/social01_reels.mp4` (44 s); cópia em `Motion-graphics/Social/social01_reels.mp4` (fora do git).
- Antes/depois com o flyer "Elas Viajam Peru" da operadora e o carrossel de 8 slides feito pela Travel Tec; vídeo do carrossel em `Motion-graphics/Social/carrossel-peru.mp4` (fora do git).
- Vídeos de pessoas trocados pelos escolhidos pelo Daniel (`Social/videos`). Música provisória: a mesma do Reels 02.
- Narração e status em `instagram/organico/reels-03-social-media-narracao.md`. Ainda não publicado.

## v2026.12.12 — 02/12/2026
- Reels 02 (motion graphic "Seu cliente não compra viagem em portal", venda de site para agência de viagens) montado no Reels Studio (`Documents/Motion/site01`) e APROVADO pelo Daniel. Render: `Motion/site01/render/site01_reels.mp4` (42 s); cópia em `Motion-graphics/Site-agencia/site01_reels.mp4` (fora do git).
- Cena final do convite com a grade dos 23 logos de clientes (cartões em `Motion/site01/card*.png`, gerados por `reels-studio/ferramentas/cards_logos.py`). Sem afirmar número de sites (decisão do Daniel: são centenas).
- Prints, logos e roteiro salvos em `Motion-graphics/Site-agencia/`. Narração e status em `instagram/organico/reels-02-site-narracao.md`.
- Ainda não publicado no Instagram.

## v2026.12.11 — 02/12/2026
- Reels 01 (motion graphic "O que o ChatGPT fala da sua agência de viagens?") montado no Reels Studio (`Documents/Motion/chatgpt01`, Remotion) e APROVADO pelo Daniel. Render: `Motion/chatgpt01/render/chatgpt01_reels.mp4` (31 s); cópia em `Motion-graphics/Chatgpt-video1/`.
- Logo Travel Tec recriado em alta (4000 px, fundo transparente): `Motion-graphics/Chatgpt-video1/logo-traveltec-color.png` e `-white.png`.
- Ainda não publicado no Instagram.

## v2026.12.10 — 01/12/2026
- Reels 01: narração encurtada (versão final do Daniel). A explicação e a solução foram para o conteúdo da landing em `iscas/diagnostico-ia.md`.

## v2026.12.9 — 01/12/2026
- Novo plano da Etapa 2 (Daniel): 1) criativos orgânicos no Instagram; 2) landing; 3) app; 4) anúncios — uma etapa por vez.
- Narração final do Reels 01 (motion graphic) em `instagram/organico/reels-01-chatgpt-narracao.md`.

## v2026.12.8 — 01/12/2026
- Diagnóstico IA: basta CNPJ ativo na Receita (sem filtro de CNAE) ou CADASTUR.

## v2026.12.7 — 01/12/2026
- Diagnóstico IA: sem CNPJ ou CADASTUR válido, bloqueia (não vendemos para pessoa física).

## v2026.12.6 — 01/12/2026
- Etapa 2 redesenhada: apelos de marca rejeitados; novo desenho do diagnóstico grátis "O que o ChatGPT fala da sua agência de viagens" (anúncio problema/solução, landing com app DataForSEO, validação CADASTUR/CNPJ). Só documento: `iscas/diagnostico-ia.md`.
- Rascunho do Meta continua sem publicar.

## v2026.12.5 — 01/12/2026
- Etapa 2 montada em RASCUNHO no Meta (nada publicado): campanha de marca 120253921854120127 (Alcance, R$ 10/dia, freq. 2/7d, até 31/12), 3 anúncios (Especialista, Pergunta, Vídeo).
- 4 públicos de remarketing criados; campanha antiga "Nova campanha de Engajamento" pausada (OK do Daniel).
- 2 artes no Canva (DAHcf1ze8iA, DAHcfxt5uxU).

## v2026.12.4 — 01/12/2026
- Etapa 2 (Instagram/Meta Ads, marca): proposta em `meta-ads/etapa2-instagram.md` (R$ 10/dia × 30 dias, público, 3 criativos, 5 públicos de remarketing). Nada criado.
- GTM (rascunho, workspace 198): acionador "Click to Chat" ligado ao generate_lead (GA4), lead_dados (Server) e Lead (Meta); aguardando teste no preview para publicar.

## v2026.12.3 — 01/12/2026
- Etapa 1 NO AR (OK do Daniel 11:08): campanha 24581918042 e anúncio ativados; R$ 15/dia por 30 dias (até ~31/12/2026).
- GTM v196 publicada: conversões Ads "Lead Formulário (Sites)" e "Lead WhatsApp (Sites)" + acionador "LEAD - Click to Chat (plugin WhatsApp)". Testadas no preview por Daniel.
- Workspace do GTM limpo antes: removidas sobras antigas (tags 244 e 298, variáveis 255 e 370), com OK do Daniel; publicação v195 não foi afetada.
- Campanha: idioma português e local "Presença" aplicados.

## v2026.12.2 — 01/12/2026
- Etapa 1 montada, tudo PAUSADO: campanha "[BRASIL] - [SITES AGÊNCIA DE VIAGENS] - Pesquisa - Teste 30 dias" (R$ 15/dia, Maximizar cliques com teto R$ 8, Brasil, só Pesquisa), grupo Site com 6 palavras, 40 negativas e 1 RSA.
- Conversões no Google Ads: "Lead – Formulário (Sites)" e "Lead – WhatsApp (Sites)".
- GTM (workspace, NÃO publicado): tags de conversão do Ads 372 (formulário) e 376 (WhatsApp).

## v2026.12.1 — 01/12/2026
- Criado o diretório único de marketing (`Documents\Marketing`) com CLAUDE.md, VERSION e subpastas por tema.
- Copiados (originais mantidos): plano GEO, monitor do ChatGPT, análises GA4/GSC e de 19/11, mensagem de avaliação Google, imagens.
- Novo módulo `docs/modulos/funil-marketing.md` com a análise da Etapa 1 (Google Ads pesquisa). Nenhuma campanha criada.
