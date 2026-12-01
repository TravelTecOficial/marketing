# Módulo: Funil de marketing da Travel Tec

Versão do módulo: v2026.12.2 · Atualizado em 01/12/2026

## Objetivo
Gerar demanda previsível de agências de viagens para a Travel Tec (sites, sistemas e marketing digital),
saindo de "nenhuma comunicação" para um funil medido: anúncio → página → lead no CRM → conversa → venda.
Hoje: o ChatGPT é o canal que mais converte; no Google a Travel Tec só aparece em buscas pelo nome.

## Etapas
| # | Etapa | Status |
|---|---|---|
| 1 | Google Ads (pesquisa) — "site para agência de viagens" | **Montada e pausada (01/12), aguardando OK para publicar GTM e ativar** |
| 2 | Instagram (Meta Ads) — marca e público + públicos de remarketing | Não iniciada |
| 3 | Duas iscas de diagnóstico gratuito (IAs/ChatGPT e Google Maps): piloto → páginas → fluxo 48 h | Não iniciada |
| 4 | Relatório de evolução toda sexta às 8h (Artifact) + tarefa recorrente | Não iniciada |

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
- GTM workspace 194 (não publicado): tag 372 formulário (gatilhos 357 + 359) e tag 376 WhatsApp (gatilho 358).
- Ajustar na interface do Ads: idioma português e local "Presença" (hoje "presença ou interesse").

## Decisões (cont.)
- 01/12/2026: orçamento R$ 15/dia por 30 dias (Daniel).

## Próximo passo
1. Testar as tags no modo de visualização do GTM (enviar formulário e clicar no WhatsApp na landing).
2. Com o OK do Daniel: publicar o GTM e ativar a campanha.
