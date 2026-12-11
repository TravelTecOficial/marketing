# Módulo: Funil de marketing da Travel Tec

Versão do módulo: v2026.12.4 · Atualizado em 01/12/2026

## Objetivo
Gerar demanda previsível de agências de viagens para a Travel Tec (sites, sistemas e marketing digital),
saindo de "nenhuma comunicação" para um funil medido: anúncio → página → lead no CRM → conversa → venda.
Hoje: o ChatGPT é o canal que mais converte; no Google a Travel Tec só aparece em buscas pelo nome.

## Etapas
| # | Etapa | Status |
|---|---|---|
| 1 | Google Ads (pesquisa) — "site para agência de viagens" | **No ar desde 01/12/2026 (R$ 15/dia, 30 dias)** |
| 2 | Instagram (Meta Ads) — marca e público + públicos de remarketing | **Apelos de marca rejeitados (01/12); rascunho do Meta NÃO publicado. Novo desenho: diagnóstico grátis "O que o ChatGPT fala da sua agência de viagens"** — `iscas/diagnostico-ia.md` |
| 3 | Duas iscas de diagnóstico gratuito (IAs/ChatGPT e Google Maps): piloto → páginas → fluxo 48 h | Não iniciada |
| 4 | Relatório de evolução: diário às 8h por e-mail + página (sexta com bloco semanal) | No ar (11/12/2026) |

## Regras
- Uma etapa por vez, com aprovação do dono antes da próxima.
- Nenhuma campanha ativada nem verba gasta sem OK: criar sempre pausada e mostrar antes.
- Sempre "agência de viagens". Sem mídia paga em portal do trade.

## Etapa 1 — Google Ads (pesquisa)
Detalhe completo: `google-ads/etapa1-pesquisa.md`.

Resumo (01/12/2026):
- Demanda pequena e específica: ~200 buscas/mês no núcleo "site/marketing para agência de viagens"; "sistema para agência de viagens" tem 170/mês, porém com CPC alto e intenção de ERP.
- Proposta: 1 campanha de pesquisa, 2 grupos (Site; Sistema/CRM), R$ 30/dia por 30 dias (≈ R$ 900).
- Landing `/sites-para-agencias-de-viagens/` está pronta para receber tráfego (preço, portfólio, avaliações, formulário e WhatsApp).
- **Bloqueio antes de ativar:** o Google Ads não recebe conversão de formulário nem de WhatsApp (não há tag de conversão do Ads no GTM).

## Decisões
- 01/12/2026: todo o marketing da Travel Tec fica em `C:\Users\User\Documents\Marketing` (pastas por tema); arquivos antigos copiados, originais mantidos.
- 01/12/2026: push em repositório privado novo `traveltec-marketing` no GitHub.

## Etapa 1 — o que foi criado (01/12/2026, tudo pausado)
- Orçamento aprovado por Daniel: **R$ 15/dia** (só grupo Site; teste de "sistema/CRM" fica para depois).
- Campanha 24581918042 "[BRASIL] - [SITES AGÊNCIA DE VIAGENS] - Pesquisa - Teste 30 dias": PAUSADA, Maximizar cliques (teto R$ 8), Brasil, só Rede de Pesquisa.
- Grupo 199760036822 "Site para agência de viagens": site para agência de viagens (frase e exata), site de agencia de viagens (exata), site agencia de viagens (exata), marketing para agência de viagens (frase), site para agencia de turismo (frase).
- 40 negativas na campanha; 1 RSA (15 títulos, 4 descrições) com UTM google/cpc/sites-agencias.
- Conversões Ads: Lead – Formulário (Sites) 7925210288; Lead – WhatsApp (Sites) 7925223003.
- GTM v196 (publicada 01/12): tag 372 formulário (gatilhos 357 + 359) e tag 376 WhatsApp (gatilhos 358 + 377 "Click to Chat", evento dataLayer do plugin de WhatsApp do site). Testadas no preview.
- Achado: o clique no WhatsApp gera o evento `Click to Chat`; o gatilho 358 (clique) não pega. GA4 generate_lead e Meta Lead também não contam o WhatsApp (sugerido ligar o gatilho 377 neles; aguardando Daniel).
- Idioma português e local "Presença" (só pessoas no Brasil) aplicados via API em 01/12/2026.

## Decisões (cont.)
- 01/12/2026: orçamento R$ 15/dia por 30 dias (Daniel).

## Próximo passo
- Ativada em 01/12/2026. Revisar termos de pesquisa a cada 3 dias na 1ª semana (negativar o que não for dono/agente de agência de viagens).
- Fim do teste: ~31/12/2026 → decidir manter, ajustar ou parar.
- Etapa 2 (Instagram/Meta Ads) só após aprovação do Daniel.

## Etapa 2 — Instagram (resumo, 01/12/2026)
- Conta CA - Travel Tec 5939286069506504, Instagram @traveltec_, pixel 1665730427173847.
- Proposta: Alcance, R$ 10/dia × 30 dias, Brasil 25–60, interesses de turismo/agência de viagens; 3 criativos (Especialista, Pergunta, Vídeo); 5 públicos de remarketing.
- Pendências do GTM: generate_lead/Meta Lead no "Click to Chat" em rascunho (workspace 198), aguardando teste.

## Etapa 2 — montada (01/12/2026, rascunho, R$ 0 gasto)
Campanha 120253921854120127 (R$ 10/dia, até 31/12), 3 anúncios, 4 públicos de remarketing; campanha antiga de engajamento pausada. Detalhes em `meta-ads/etapa2-instagram.md`. Próximo: OK do Daniel para publicar.

## Etapa 2 — redesenho (01/12/2026)
Daniel rejeitou os apelos de marca ("conversa fiada, sem solução"). Novo desenho:
- Anúncio (vídeo/carrossel) com problema e solução: ChatGPT não indica a agência de viagens → site claro, citações externas, dados consistentes.
- CTA para a landing com app que gera o diagnóstico na hora (DataForSEO). Validação por CADASTUR ou CNPJ, e 1 pesquisa por agência de viagens.
- Detalhes: `iscas/diagnostico-ia.md`. Nada construído. O rascunho do Meta (120253921854120127) continua sem publicar.
- Regra: diante de crítica, ouvir e perguntar antes de propor.

## Etapa 2 — novo plano (01/12/2026, uma etapa por vez, com aprovação)
1. Criativos orgânicos (Reels e carrosséis) no @traveltec_, sem verba, para testar interesse. **Em andamento:** Reels 01 (ChatGPT), Reels 02 (site para agência de viagens) Reels 03 (Social Media) e Reels 04 (Agente SDR) aprovados, ainda não publicados (`instagram/organico/`). Próximo: legendas e publicação com OK do Daniel.
2. Landing page completa. 3. App de diagnóstico na landing (`iscas/diagnostico-ia.md`). 4. Anúncios para a landing.
Rascunho do Meta 120253921854120127 segue sem publicar.

## Anúncios Meta dos Reels (02/12/2026)
Campanha única `[BRASIL] - [REELS TRAVEL TEC] - Tráfego` (120253942133480127), R$ 15/dia, sem término, um grupo por Reels. Grupo 01 (ChatGPT → diagnóstico) ATIVO. Grupos 02-04 entram um por dia, após revisar a página. Remarketing GA4: `[SITE] [DIAGNOSTICO IA] 540` + `All Users`. Detalhes em `meta-ads/campanha-reels.md`. O antigo rascunho 120253921854120127 continua sem publicar.

## Etapa 4 — Relatório diário de marketing (11/12/2026)
- Fluxo n8n **"Relatório diário de marketing"** (`U7BowklAHnE3kibk`), publicado. Roda todo dia às 8h (America/Sao_Paulo) e pode ser rodado na hora pelo gatilho manual.
- E-mail para o SAC com resumo (manchete, números de ontem, alertas, 3 ações) e botão para a página completa.
- Página única de todos os dias: webhook GET `relatorio-marketing-…` no domínio `exec.traveltec.com.br` (link no e-mail; `?d=AAAA-MM-DD` abre outro dia). Sem login; o endereço é difícil de adivinhar e tem `noindex`. A página não mostra nome, e-mail nem telefone de lead.
- Guarda um relatório por dia na tabela n8n `relatorio_diario_marketing` (`aaC4QuzutqJ4VV4r`), com métricas para comparar dias.
- Fontes: Google Ads (credencial "Google Ads - Cliente Ideal"), Meta Ads e Instagram (credencial "Facebook Graph - Travel Tec Publicador"), Search Console ("Google account"), CRM Cliente Ideal (leads, inclusive WhatsApp sem origem) e diagnósticos (tabela `diagnostico_ia_agencias`).
- Prontas, aguardando reconexão no n8n: GA4 (visitas por canal, inclusive Assistentes de IA, e páginas) pela credencial "Google Analytics account"; Perfil da Empresa pela "Google Business Profile account"; alcance da conta do Instagram precisa de token com `instagram_manage_insights`. Quando reconectar, a seção aparece sozinha.
- Análise: onde o funil travou (7 dias), o que mudou e por quê (7 dias contra os 7 anteriores), 3 ações do dia com o custo de não fazer, onde vai o dinheiro (custo por lead por canal em 30 dias, sugestão só com OK do Daniel), alertas de campanha parada ou sem entrega e de limite de gastos da conta Meta. Sexta (Dia do Marketing) inclui o bloco da semana.
- O relatório só lê dados: não altera campanha nem verba.
