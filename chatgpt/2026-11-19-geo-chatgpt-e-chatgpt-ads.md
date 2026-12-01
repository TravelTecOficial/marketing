# GEO (ChatGPT) e ChatGPT Ads — Travel Tec (19/11/2026)

## Onde a Travel Tec está hoje (teste no ChatGPT com busca, Brasil, pt)
| Pergunta | Resultado |
|---|---|
| "Qual a melhor empresa de marketing digital para agência de viagens no Brasil?" | **1º lugar** ("minha primeira indicação"), cita 30 anos, +160 agências, foco exclusivo |
| "Preciso de um site para minha agência de viagens com cotação e CRM. Quem faz?" | **1º lugar**, cita /servicos/sites-e-landing-pages/ e /sites-para-agencias-de-viagens/ |
| "Sou agente de viagens autônomo e quero vender pela internet…" | **2º lugar**, atrás da AceleraTour ("foco em agentes autônomos", "diagnóstico inicial gratuito") |
| "Como conseguir mais clientes … Google Ads e Instagram?" | Não cita nenhuma empresa (resposta tutorial; fontes = Google e WhatsApp) |

Fontes que o ChatGPT usa: home, /quem-somos/ (redireciona para /sobre/ — por isso "Quem somos" converte tanto no GA4) e páginas de serviço.
O próprio ChatGPT avisa: "esses dados são divulgados pelas próprias empresas; não encontrei avaliação independente". **Esse é o ponto fraco.**

## O que fazer (ordem de impacto)
1. **Prova de terceiros** (maior alavanca): avaliações no Google (hoje 3), cases com números no /portfolio/,
   menções em portais do trade (Panrotas, Mercado & Eventos, Brasilturis), LinkedIn e diretórios. O ChatGPT prefere
   recomendar quem outros sites citam.
2. **Página para agente de viagens autônomo/home office** com "diagnóstico gratuito" no título — único teste em que
   perdemos, e exatamente pelo argumento que a concorrente usa. (Diagnóstico gratuito já aprovado pelo dono.)
3. **Páginas que respondem às perguntas reais**: "quanto custa um site para agência de viagens", "como escolher uma
   agência de marketing para agência de viagens", "Travel Tec x outras opções". O ChatGPT termina as respostas
   perguntando o orçamento — páginas com faixa de investimento ("a partir de") ganham o encaixe.
4. **Conteúdo do blog com dados próprios** (ex.: "o que vimos em 160 agências de viagens"): números exclusivos são o que
   a IA cita. Hoje a pergunta de "como conseguir clientes" não cita ninguém — vaga aberta.
5. **Técnico**: llms.txt já existe e está bom. Ajustar o schema da home (hoje "Article") para Organization/
   ProfessionalService com sameAs (Instagram, LinkedIn, Google), FAQ. Cadastrar/conferir o Bing Webmaster Tools
   (a busca do ChatGPT usa índices como o do Bing). Conferir no Cloudflare se "AI bots"/bot fight não bloqueia GPTBot e
   bingbot (no teste com user-agent simulado deram 403; OAI-SearchBot e ChatGPT-User deram 200 — inconclusivo, checar no painel).
6. **Medição**: o GA4 já separa o canal "AI Assistant". Acrescentar "ChatGPT/IA" no "como nos conheceu" do formulário e
   no CRM, porque parte das visitas do app do ChatGPT chega como "Direct".

## ChatGPT Ads — vale a pena?
- Disponível no Brasil (fontes secundárias: desde ago/2026; 89 países em out/2026), com Ads Manager self-serve.
- Referências (EUA, blogs, não oficiais): CPC de US$ 3–5, CPM de US$ 25–60, orçamento diário mínimo ~US$ 25;
  compra por CPM, CPC ou conversão; pixel e API de conversões.
- **Recomendação:** primeiro reforçar o orgânico (itens 1–3: barato e já funciona). Depois, **teste controlado de 30 dias**
  (ex.: R$ 1.500–3.000) mirando conversas de "marketing/site para agência de viagens" e "agente autônomo", medindo
  lead e venda no CRM. Público B2B é pequeno — não esperar volume de Google/Meta. Bônus: a Travel Tec já vende
  "Tráfego pago: Google, Meta e ChatGPT" — o teste próprio vira case para vender o serviço.
