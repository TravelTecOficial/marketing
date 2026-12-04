# Meta Ads — Campanha dos Reels (Instagram + Facebook)

Conta: CA - Travel Tec (5939286069506504). Página Travel Tec / IG @traveltec_.

## Campanha
- Nome: `[BRASIL] - [REELS TRAVEL TEC] - Tráfego - R$15/dia` (id 120253942133480127)
- Objetivo: Tráfego, otimizado para visualização da página de destino.
- Orçamento: R$ 45/dia na campanha (Advantage+ / CBO) desde 03/12/2026 (era R$ 15; Daniel pediu mais volume nos primeiros dias), **sem data de término**. O nome da campanha ainda diz R$15/dia.
- Estrutura aprovada pelo Daniel: **um grupo de anúncios por Reels** dentro desta mesma campanha; a Meta distribui a verba.
- Público: Brasil, Advantage+ (sugestão 28-60 anos, mínimo 25). Posicionamentos Advantage+.
- Sugestão de público (03/12/2026, não trava): Administradores de Página sobre Viagens e Turismo, Proprietários de pequenas empresas, Reservas e agentes de viagens. A opção de descrever o público em texto não aparece nesta conta; a busca só aceita termos.
- UTM: `utm_source=meta&utm_medium=paid_social&utm_campaign=reels_traveltec&utm_content=reelsNN_<tema>`.

## Grupos
| # | Reels | Destino | Status |
|---|---|---|---|
| 01 | ChatGPT (grupo 120253942134780127, anúncio 120253942375250127) | /diagnostico-ia-agencia-de-viagens/ | ATIVO desde 02/12/2026 |
| 02 | Site para agência de viagens | página a revisar | pendente |
| 03 | Social Media | página a revisar | pendente |
| 04 | Agente SDR | página a revisar | pendente |

Anúncio 01: título "O ChatGPT indica a sua agência de viagens?", botão Saiba mais. Vídeo enviado pela biblioteca de mídia do site (`/wp-content/uploads/2026/12/reels-01-chatgpt-traveltec.mp4`, mídia 13794) e importado na Meta por URL.

## Carrosséis do diagnóstico no grupo 01 (03/12/2026)
Ativados com OK do Daniel, no mesmo grupo do Reels 01 (sem mexer em verba ou público). Link: página do diagnóstico; botão Saiba mais; título dos cards "Faça o diagnóstico gratuito". Imagens em `meta-ads/criativos/carrosseis-diagnostico/`.

| Anúncio | ID | Criativo | utm_content |
|---|---|---|---|
| Carrossel 01 - Pergunte ao ChatGPT | 120253954264490127 | 1779860983091267 | carrossel01_pergunte |
| Carrossel 02 - Invisível para a IA | 120253954265710127 | 1703401157835287 | carrossel02_invisivel |
| Carrossel 03 - Vive de indicação | 120253954265960127 | 2416568689153482 | carrossel03_indicacao |

## Reels 01 v2 no grupo 01 (04/12/2026)
Aprovado pelo Daniel e ativado ao lado do Reels 01 e dos carrosséis. Novo gancho ("Pergunte ao ChatGPT qual agência de viagens ele indica na sua cidade. A sua aparece?"), narração completa regravada (`narracao02`). Vídeo no site: `/wp-content/uploads/2026/12/chatgpt02_reels.mp4`; vídeo Meta 1776294014500191 (28,5 s). Anúncio 120253968162400127, utm_content `reels01v2_pergunte`. Melhorias automáticas da Meta desligadas.

## Conversão do diagnóstico (03/12/2026)
- GTM v197: tag `04 - Leads - Meta - Pixel - SubmitApplication (Diagnóstico IA)` dispara o evento padrão **SubmitApplication** no pixel 1665730427173847 quando o dataLayer recebe `diagnostico_ia_resultado` com `diagnostico_status = ok` (gatilho 379, variável 378).
- O evento `Lead` do pixel é genérico (formulários, WhatsApp, generate_lead) e não serve para medir o diagnóstico.
- O pixel também recebe dados de triaseg.com.br.
- A v197 também publicou o que estava em rascunho: `Click to Chat` (gatilho 377) dispara generate_lead (GA4), lead_dados e Meta Lead.
- Teste 03/12/2026 (clique no WhatsApp da landing de sites): Meta Lead OK (pixel 200) e conversão Google Ads OK. GA4 generate_lead confirmado no relatório de eventos de 03/12 (3 eventos no dia).
- Próximo (com OK): campanha de Leads otimizando SubmitApplication; criativos novos em `meta-ads/criativos-teste-diagnostico.md`.

## Remarketing (GA4 355416194)
- `[SITE] [DIAGNOSTICO IA] 540` — visitou a página do diagnóstico (criado 02/12/2026).
- `All Users` (540 dias) — todo o site.
- GA4 ligado ao Google Ads (1972578256 e 6383878756) com personalização: públicos disponíveis no Ads.

## Regra
Nenhuma campanha/grupo é ativado sem OK do Daniel.
