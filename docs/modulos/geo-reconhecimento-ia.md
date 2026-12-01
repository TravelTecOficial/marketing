# GEO — reconhecimento da Travel Tec nas IAs (ChatGPT, Copilot, Gemini)

## Objetivo
Fazer as IAs recomendarem a Travel Tec com mais frequência e com prova de terceiros — hoje o ChatGPT já indica, mas
avisa que "os dados são divulgados pela própria empresa".

## Ponto de partida (19/11/2026)
- ChatGPT: 1º em "melhor empresa de marketing para agência de viagens" e "site com cotação e CRM"; 2º em "agente
  autônomo" (perde para AceleraTour, que oferece diagnóstico gratuito); ninguém citado em "como conseguir clientes".
- GA4: canal AI Assistant = 35 sessões e 8 leads em 90 dias (tudo chatgpt.com). Google: 3 avaliações.
- Base técnica pronta: sitemap, IndexNow, Bing Webmaster Tools, GPTBot/ClaudeBot liberados, llms.txt.
- Análises: `relatorios/2026-11-19-geo-chatgpt-e-chatgpt-ads.md`.

## Decisões do dono
- Sem mídia paga em portal (Panrotas cobra) — priorizar canais gratuitos (19/11/2026).
- Diagnóstico gratuito pode ser anunciado; números aprovados: 30 anos, mais de 160 agências de viagens.

## Plano de 90 dias
Legenda: **[Dono]** = depende do dono/equipe · **[Claude]** = faço no site/ferramentas.

### Mês 1 — prova social e a lacuna do agente autônomo
- [Dono] Pedir avaliação no Google a 30 agências de viagens clientes (meta: 20 novas). Texto sugerido citando serviço e cidade. [Claude] escrevo a mensagem e o link direto de avaliação.
- [Claude] Página "Marketing para agente de viagens autônomo e home office" com diagnóstico gratuito, FAQ e schema.
- [Claude] Schema da home como Organization/ProfessionalService (hoje "Article"), com sameAs (Instagram, LinkedIn, Google).
- [Dono] Revisar se nome, telefone, endereço e descrição estão iguais no Google, LinkedIn, Instagram e site.
- [Claude] Monitor mensal: as mesmas 10 perguntas no ChatGPT, com posição da Travel Tec e concorrentes.

### Mês 2 — conteúdo que a IA cita
- [Claude] 3 páginas de resposta direta: "quanto custa um site para agência de viagens", "quanto investir em tráfego
  pago", "como escolher uma agência de marketing para agência de viagens" (com faixas de preço aprovadas pelo dono).
- [Dono+Claude] 3 cases com números (cliente, desafio, o que foi feito, leads/vendas). [Dono] autorização dos clientes.
- [Claude] FAQ nas páginas de serviço mais buscadas (sites, tráfego pago, redes sociais, GEO).
- [Dono] LinkedIn: 1 post/semana do dono com aprendizados de 30 anos (eu redijo a partir de tópicos dele).

### Mês 3 — ser citado fora do site (gratuito)
- [Dono+Claude] "Panorama digital das agências de viagens 2027" com dados agregados das 160 agências (eu monto a
  partir do que tivermos no Cliente Ideal/GA4 dos clientes, sem dados pessoais).
- [Dono] Enviar o panorama como pauta (release) a portais que publicam sem custo — confirmar a política de cada um
  antes: Mercado & Eventos, Brasilturis, Diário do Turismo, Turismo em Pauta, blogs de consolidadoras e operadoras
  parceiras, newsletters de associações (ABAV regionais).
- [Dono] Podcasts e lives do trade (entrevistas costumam ser gratuitas) e palestras em eventos regionais da ABAV.
- [Claude] Pedir aos clientes que o link "desenvolvido pela Travel Tec" no rodapé aponte para a página certa (já existe
  a assinatura padrão) e publicar a página do panorama no site.
- [Dono] YouTube: vídeos curtos com título em forma de pergunta (reaproveitando as páginas de resposta).

## Como medir
- Monitor das 10 perguntas (posição da Travel Tec), canal AI Assistant no GA4, AI Performance no Bing,
  contatos que dizem "vi no ChatGPT" no CRM.

## Etapas
- **Feito:** base técnica (19/11/2026).
- **Mês 1 iniciado (19/11/2026):**
  - Mensagem e link de avaliação: `docs/geo/mensagem-avaliacao-google.md` → [Dono] enviar aos clientes.
  - Schema: home sem "Article"; Organization com sameAs (Facebook, Instagram) e descrição; WebSite "Travel Tec"
    (alternativo "Travel Tec Sistemas"); tipo ProfessionalService gravado.
  - Página **13788** `/marketing-para-agente-de-viagens-autonomo/` **NO AR** desde 19/11/2026 (v2026.11.15, aprovada pelo dono); links no rodapé e na Assessoria (v2026.11.16). Fonte:
    `wordpress/scripts/estrutura/gerar_agente_autonomo.py`.
  - Monitor mensal: tarefa agendada `traveltec-geo-monitor-mensal` (dia 1, 9h, modo Auto) → `relatorios/geo-monitor.csv`
    (base de 19/11 com as 4 primeiras perguntas).
  - Pendente [Dono]: horário de funcionamento no Rank Math (SEO local) foi apagado ao salvar as configurações —
    recolocar 9h–18h seg–sex (igual ao perfil do Google).
- **Próximo passo:** dono enviar pedidos de avaliação; mês 2 (páginas de preço/escolha, cases, FAQ nos serviços).
