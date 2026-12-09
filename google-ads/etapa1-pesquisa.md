# Etapa 1 — Google Ads (pesquisa): "site para agência de viagens"

Análise de 01/12/2026. Conta Google Ads: Travel Tec Sistemas Ltda (1972578256). Nada foi criado nem ativado.

## 1. Palavras-chave (Planejador do Google Ads, Brasil, média mensal)
| Palavra-chave | Buscas/mês | Concorrência | Lance topo (R$) | Proposta |
|---|---|---|---|---|
| site para agência de viagens | 70 | média | 7,15 – 30,88 | Grupo Site · frase + exata |
| site de agencia de viagens | 110 | alta | 0,92 – 3,52 | Grupo Site · só exata (mistura com quem procura agência para viajar) |
| site agencia de viagens | 40 | média | 1,25 – 4,13 | Grupo Site · exata |
| marketing para agência de viagens | 40 | média | 4,78 – 26,37 | Grupo Site · frase |
| marketing digital para agência de viagens | 10 | alta | – | Grupo Site · frase |
| criar site para agencia de turismo | 10 | alta | – | Grupo Site · frase |
| site para agencia de turismo | 10 | média | 2,44 – 17,96 | Grupo Site · frase |
| sistema para agência de viagens (e variações) | 170 | alta | 5,19 – 21,37 | Grupo Sistema/CRM · frase (teste) |
| sistema para agência de turismo | 30 | alta | 4,14 – 19,16 | Grupo Sistema/CRM · frase |
| crm para agência de viagens | 20 | alta | 4,55 – 22,05 | Grupo Sistema/CRM · exata |

Leitura: o núcleo "site/marketing" soma ~200 buscas/mês. "Sistema" tem mais volume, mas parte quer sistema de gestão/emissão (ERP); entra como teste com lance menor.

## 2. Negativas (lista da campanha)
grátis, gratuito, free, curso, vaga, emprego, estágio, salário, como abrir, abrir agência, franquia, tcc, faculdade, pdf, modelo, template, wix, html, wordpress grátis, logo, nomes, cvc, decolar, 123milhas, hurb, maxmilhas, passagem, passagens, pacote, pacotes, hotel, cruzeiro, confiáveis, reclame aqui, golpe, urubu, site urbano, consolidadora, login, entrar.
(Revisar os termos de pesquisa reais a cada 3 dias na primeira semana.)

## 3. Orçamento (teste de 30 dias)
- **R$ 30/dia → até ≈ R$ 900 no mês.** Lance: Maximizar cliques com teto de CPC R$ 12 nas 2 primeiras semanas; depois Maximizar conversões se houver ≥ 15 conversões.
- Estimativa: 60–120 cliques; com 5% de conversão, 3–6 leads. Meta de custo por lead: até R$ 200.
- Região: Brasil. Idioma: português. Só Rede de Pesquisa (sem parceiros de pesquisa e sem Display).
- Histórico da conta: 4 campanhas antigas removidas (R$ 5 a R$ 30/dia) e "[BRASIL] - [TRAVEL TEC] - Search - Intencao Direta" pausada (R$ 20/dia). A nova campanha seria criada do zero, pausada.

## 4. Anúncio RSA (rascunho, grupo Site)
Destino: https://traveltec.com.br/sites-para-agencias-de-viagens/?utm_source=google&utm_medium=cpc&utm_campaign=sites-agencias

Títulos (≤ 30):
1. Site para Agência de Viagens (fixar na posição 1)
2. Sites com Cotação e CRM
3. Especialistas em Turismo
4. 30 Anos no Turismo
5. +160 Agências de Viagens
6. Receba Cotações 24 Horas
7. Apareça no Google e nas IAs
8. Roteiros com 1 Clique
9. Locação por R$ 270/mês
10. Compre em 4x de R$ 400
11. Hospedagem Inclusa
12. 6 Sistemas Prontos p/ Vender
13. Não Dependa Só do Instagram
14. Veja Sites de Clientes Reais
15. Fale com um Especialista

Descrições (≤ 90):
1. Site profissional para a sua agência de viagens com cotação, roteiros e CRM integrado.
2. Cada pedido chega no CRM com destino, datas e a origem do cliente. Peça sua proposta.
3. Venda por R$ 1.600 em até 4x ou locação por R$ 270/mês com conteúdo e hospedagem.
4. 30 anos no turismo e mais de 160 agências de viagens atendidas. Fale no WhatsApp.

Grupo Sistema/CRM: mesmo anúncio com título 1 "Sistema para Agência de Viagens" e título 2 "CRM para Agência de Viagens".
Extensões sugeridas: sitelinks (Preços, Portfólio, Os 6 sistemas, Fale no WhatsApp), frases de destaque (Hospedagem inclusa, SEO + GEO, Atualizações sem custo extra), snippet "Tipos: Cotação, Roteiros, Passeios, Destinos, Experiências, Eventos".

## 5. Página de destino `/sites-para-agencias-de-viagens/` (lida em 01/12/2026)
Pronta para converter: H1 claro, preços visíveis (venda e locação), portfólio com 9 sites reais, 2 avaliações Google 5,0, formulário curto + botão WhatsApp, FAQ, CTA repetido.
Ajustes recomendados (não bloqueiam):
- Prazo de entrega ainda não aparece (dúvida comum antes de pedir proposta).
- 30 dias de GA4: 26 sessões na página, 2 eventos de lead — base pequena; o teste do Ads vai dar o primeiro número confiável.

## 6. Rastreamento (bloqueia a ativação)
O que existe:
- GA4: evento-chave `generate_lead`, disparado no GTM por 3 gatilhos: evento dataLayer, clique no WhatsApp e envio de formulário. Meta Pixel "Lead" nos mesmos gatilhos.
- GA4 vinculado à conta do Ads 1972578256. Vinculador de conversões ativo no GTM.
- Google Ads: conversão "Enviar formulário de lead" (AW-11381663117) como principal, com 1 conversão no total.

Problemas:
1. **Não há tag de conversão do Google Ads no GTM** → o Ads não vê formulário nem WhatsApp.
2. Não existe conversão de WhatsApp no Ads.
3. O `generate_lead` não separa formulário de WhatsApp e pode contar 2 vezes o mesmo envio (gatilho dataLayer + envio de formulário).
4. 6 conversões antigas de campanha inteligente/YouTube ativas e zeradas (poluem a meta da conta).

Proposta (só com OK):
- Criar no Ads: "Lead – Formulário" (principal) e "Lead – WhatsApp" (secundária no início).
- No GTM: 2 tags de conversão do Ads (formulário no gatilho de envio; WhatsApp no gatilho de clique), com conversões otimizadas usando e-mail/telefone do formulário; passar `lead_type` (formulario/whatsapp) no `generate_lead`; testar no modo de visualização e só então publicar.
- Rebaixar para secundária a conversão antiga e as de campanha inteligente.

## 7. Revisão de 3 dias (04/12/2026)
Período: 01/12 a 03/12 (campanha 24581918042).

| Dia | Impr. | Cliques | Custo | Conv. |
|---|---|---|---|---|
| 01/12 | 1 | 0 | R$ 0,00 | 0 |
| 02/12 | 35 | 6 | R$ 27,58 | 0 |
| 03/12 | 50 | 2 | R$ 11,09 | 0 |
| **Total** | **86** | **8** | **R$ 38,67** | **0** |

CTR 9,3%, CPC médio R$ 4,83. No dia 02/12 o gasto passou de R$ 15 (o Google pode gastar até 2x o diário num dia; a média do mês fica no orçamento).

Palavras com impressão: "site para agência de viagens" (frase) 64 impr./6 cliques/R$ 29,74; "site para agencia de turismo" (frase) 11/2/R$ 8,93; "marketing para agência de viagens" (frase) 9/0; "site para agência de viagens" (exata) 2/0.

Termos de pesquisa visíveis: só 1 ("cvccorp com br", 1 clique, R$ 5,01). O resto fica oculto pelo Google (volume baixo).

Negativas propostas ao Daniel (aguardando OK): "cvc" e "cvccorp" (frase). Busca de navegação para o site da CVC, não é agência de viagens procurando site.

Leitura: base ainda pequena para decidir. Próxima revisão com 7 dias.

## 8. Revisão de 9 dias e limpeza de termos (09/12/2026)
Período 01/12 a 09/12: 286 impr., 25 cliques, R$ 134,47, 0 conversões (CTR 8,7%, CPC R$ 5,38). Parcela de impressões 20–43%, perda maior por classificação.

Problema: "site para agência de viagens" (frase) levou 74% da verba e abria buscas de consumidor por nome/site de agências de viagens e operadoras (abreu, cvccorp, orinter, tvctravel, seguetur, queensberry etc.). Dos R$ 40 com termo visível, R$ 36 (89%) foram desperdício. A Travel Tec VENDE sites para agências de viagens: toda busca de consumidor ou de agência de viagens específica deve ser negativada.

Aplicado com OK do Daniel (09/12):
- 49 negativas na campanha: `www` e "com br"; nomes/domínios de agências de viagens e operadoras; `milhas`, `operadora`, `excursão/excursao`, `viajes`; exatas "agência/agencia/agencias de turismo" e "agência/agencia/agencias de viagens", "travel viagens".
- Keyword "site para agência de viagens" (frase, 521910412982) PAUSADA; fica só a exata (406750858930).
- Não aprovado: subir lance/orçamento.
- 09/12 (OK do Daniel, via n8n "[TRAVEL TEC] Google Ads - keywords exatas sites" s816qy197IevTDm4): adicionadas EXATAS "sites para agências de viagens" (969524169992), "site para agência de turismo" (406750858770), "sites para agência de turismo" (872745805365). Grupo sistema/CRM: não agora (decisão do Daniel).
- Ativas agora: exatas acima + "site para agência de viagens" [exata]; frase "site para agencia de turismo" e "marketing para agência de viagens".

## 9. Rastreamento de conversões e termos (09/12/2026, só análise)
- GTM publicado v197 TEM as tags do Ads: "Lead – Formulário (Sites)" (AW-11381663117/z496CLC5hMMdEI3LmbMq) e "Lead – WhatsApp (Sites)" (…/tXWNCNuchcMdEI3LmbMq).
- No Ads as duas estão ativas e "principais", mas com categoria COMPRA e `include_in_conversions_metric = false`: não entram na coluna Conversões. Motivo provável: a meta "Compra" não está marcada como meta da conta/campanha.
- 0 em "todas as conversões" nos últimos 30 dias também. Bate com o GA4 (google/cpc: 0 eventos-chave, 1 clique). Ou seja, nenhum lead real veio do Ads até agora, e mesmo que viesse não apareceria em Conversões.
- Poluição: ações antigas de campanha inteligente/YouTube ainda entram no total ("Smart campaign ad clicks to call", "Calls from Smart Campaign Ads", "YouTube follow-on views"). "Enviar formulário de lead" ativa sem tag no GTM.
- Diagnóstico de IA não é conversão do Google Ads (só Meta SubmitApplication); a campanha de Pesquisa leva para a landing de sites.
- Termos 08–09/12: todos vieram da frase "site para agência de viagens", antes da pausa/negativas das 17h18. Ainda não há dados depois da mudança (atraso de algumas horas).
Propostas (aguardando OK): mudar categoria das 2 conversões de Sites para "Enviar formulário de lead"/"Contato" e marcar como meta da campanha; rebaixar para secundária as de campanha inteligente/YouTube; testar 1 envio real de formulário e 1 clique no WhatsApp com Tag Assistant.
Aplicado 09/12 (OK do Daniel, via n8n):
- "Lead – Formulário (Sites)" → categoria Enviar formulário de lead; "Lead – WhatsApp (Sites)" → Contato. As duas agora entram em Conversões (include_in_conversions_metric = true).
- Metas da conta e da campanha: Formulário de lead e Contato (site) = sim; Ligações de anúncios e YouTube = não. "Enviar formulário de lead" antiga virou secundária. Ações de campanha inteligente/YouTube não aceitam edição pela API, mas saíram do total pelas metas.
- Teste real (utm qa/teste): clique no WhatsApp disparou a conversão do Ads (googleadservices 200). Envio do formulário (2 leads "TESTE Claude - ignorar") NÃO mostrou disparo da conversão do Ads: o Elementor redireciona para /obrigado e a tag não sai antes. Proposta: disparar "Lead – Formulário (Sites)" na visualização de /obrigado/ vinda da landing de sites (ajuste no GTM, aguardando OK).

## 10. Correção da conversão de formulário (09/12/2026, OK do Daniel)
- Problema: o acionador "LEAD - Envio de formulário" não disparava a tag do Ads antes do redirecionamento do Elementor para /obrigado/.
- GTM v198 "Ads Lead Formulario no /obrigado (landing sites)": novo acionador "LEAD - Obrigado vindo da landing de sites" (Exibição de página; Page Path contém /obrigado E Referrer contém sites-para-agencias-de-viagens), adicionado à tag "05 - Google Ads - Conversão - Lead Formulário (Sites)". Variável Referrer ativada.
- Teste (landing → /obrigado, utm teste/qa): googleadservices pagead/conversion/11381663117 com label z496CLC5hMMdEI3LmbMq, status 200.
- Conversão 7925210288 passou a contar **uma por clique** (evita duplicar), via n8n.
- Observação: o GTM é servido pelo proxy /nsol/ com cache de 15 min no navegador.
