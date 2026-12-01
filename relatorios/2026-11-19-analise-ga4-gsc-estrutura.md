# Análise GA4 + Search Console + estrutura — traveltec.com.br (19/11/2026)

## Resumo
- Indexação das páginas principais: **ok** (home, /sites-para-agencias-de-viagens/, posts do blog inspecionados = "Enviada e indexada").
- **Problema crítico:** o sitemap `https://traveltec.com.br/sitemap_index.xml` retorna **404** (também `sitemap.xml`, `page-sitemap.xml`). O GSC mostra 80 URLs enviadas, 0 indexadas via sitemap, 1 erro e 2 avisos; último envio em 22/11/2024.
- Tráfego orgânico ainda pequeno: 36 cliques / 3.991 impressões em 90 dias (cliques +125%, impressões −28%). Quase tudo vem de busca pela marca.
- GA4 está **poluído por tráfego interno** (wp-admin, prévias, testes de formulário), o que distorce leads e canais.

## GA4 (propriedade 355416194, últimos 90 dias)
- 488 sessões, 226 usuários, 2.815 pageviews, engajamento 62%.
- Canais: Direct 214, Unassigned 83 (só 6 usuários, 1.287 s/sessão → equipe interna), Referral 65, Orgânico 40, Pago 37 (2 usuários), **AI Assistant 35** (27 usuários, 8 eventos-chave — canal promissor), Social 14.
- `form_submit` 91 vezes por apenas 3 usuários → testes internos. `generate_lead` 38 (16 usuários).
- Landing pages internas aparecendo: /wp-admin, /wp-login.php, /admin/calculadora, /previa-home-v3, /analise, /carrinho-site.
- `(not set)` com 49 sessões e 98% de rejeição.
- Eventos-chave antigos ainda ativos: `purchase`, `view_conteudo_turistico`, `conversion_event_subscribe_paid`, `conversion_event_contact` (herdados do site anterior).

## Search Console (sc-domain:traveltec.com.br, 18/08–16/11)
- Home: 16 cliques, posição 8,4. "/home/" ainda recebe impressões (já redireciona 301 para a home — ok).
- Consulta "tec travel": 173 impressões, posição 5, CTR 0,6%.
- Serviços com impressões e posição boa mas 0 clique: /servicos/seo/ (39 imp., pos. 26), /servicos/geo/ (27), /servicos/branding/ (22), /sites-para-agencias-de-viagens/ (33 imp., pos. 7,4).
- Posts do traveltec.com.br (ex.: "como conseguir clientes…", pos. 4,5) ainda com poucas impressões — conteúdo novo.
- Subdomínios na mesma propriedade: **blogcorp** (artigo de late check-in com 2.184 imp., 3 cliques, pos. 13,7; vários posts duplicados de "volunturismo" e "ESG" — canibalização), **jobs** e **loteca** (fora do foco).

## Estrutura do site
- Redirecionamentos ok: http → https, www → sem www, /home/ → /.
- robots.txt ok (bloqueia só wp-admin e robôs pesados).
- Rastreio a partir da home: 37 páginas, todas com 1 H1, title próprio e conteúdo > 700 palavras.
- Menu linka 22 páginas em todas as páginas (serviços + objetivos) — boa linkagem.
- **Páginas órfãs indexáveis** (fora do menu, mas index): /servicos/aquisicao/, /servicos/whatsapp-marketing-e-chatbots/, /servicos/google-meu-negocio/, /servicos/conformidade-com-lgpd/, /servicos/conteudo-e-redes-sociais/, /portfolio/, /presenca-digital/.
- **Páginas internas indexáveis que deveriam ser noindex:** /carrinho-site/, /contato-antigo/, /briefing-site/, /termo-site/, /topsellers/.
- Sem meta description: /contato/, /sobre/, /blog/, /assessoria/, 2 posts antigos.
- Post antigo /conteudo-estrategico-para-agencias-de-viagens-corporativas/ tem canonical apontando para /servicos/marketing-de-conteudo/.

## Feito em 19/11 (v2026.11.9)
- Sitemap restaurado (200) e reenviado no GSC.
- Noindex em carrinho-site, contato-antigo, briefing-site, termo-site e topsellers.

## Ações recomendadas (ordem)
1. **Restaurar o sitemap** (Rank Math → Sitemap ativo + salvar links permanentes) e reenviar no GSC.
2. Noindex nas páginas internas (carrinho, contato-antigo, briefing, termo, topsellers); decidir as órfãs (linkar ou noindex/redirecionar).
3. GA4: filtro de tráfego interno (IP do escritório + `traffic_type=internal`), excluir /wp-admin; desativar eventos-chave legados.
4. Meta descriptions em contato, sobre, blog e assessoria.
5. blogcorp: consolidar posts duplicados (301) e melhorar title/description do artigo de late check-in (posição ~9–10 em várias consultas).
6. Reforçar títulos dos serviços com impressões e 0 clique (seo, geo, branding, sites).
