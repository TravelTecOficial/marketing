# Marketing da Travel Tec — orientações para o Claude

> Diretório único de tudo que é marketing da Travel Tec. Ler antes de qualquer trabalho.

## Regras do dono (Daniel)
- Escrever sempre **"agência de viagens"**, nunca só "agência".
- Números aprovados: **30 anos** e **mais de 160 agências de viagens atendidas**.
- O diagnóstico é **gratuito** e pode ser anunciado assim.
- Sem mídia paga em portal do trade (divulgação no trade só por canais gratuitos).
- **Uma etapa por vez**; esperar aprovação antes da próxima. Respostas curtas.
- **Nenhuma campanha é ativada nem gasta verba sem OK**: criar sempre pausada e mostrar antes.
- Cada entrega atualiza `VERSION`, `CHANGELOG.md` e o documento do módulo, com commit e push.
- Sexta-feira = "Dia do Marketing" do dono.

## Onde está cada coisa
- `docs/modulos/` — planos por módulo
  - `funil-marketing.md` — funil de marketing (Google Ads, Instagram, iscas, relatório semanal)
  - `geo-reconhecimento-ia.md` — GEO: ser recomendada pelas IAs (cópia; original em `Clientes\Traveltec\docs\modulos`)
- `chatgpt/` — GEO: monitor mensal do ChatGPT (`geo-monitor.csv`) e análises
- `rank/` — SEO, Google Maps e avaliações
- `google-ads/` — palavras-chave, negativas, anúncios, rastreamento
- `meta-ads/` — Instagram/Meta Ads: criativos, públicos
- `iscas/` — diagnósticos gratuitos (IAs e Google Maps)
- `relatorios/` — análises GA4/GSC e relatório de sexta
- `imagens/` — imagens e criativos
- `blog/` — pauta e posts do blog (`pauta-blog.md`)

## Sistemas e IDs
- Site: https://traveltec.com.br (WordPress; arquivos em `C:\Users\User\Documents\Clientes\Traveltec\wordpress`, ler o `CLAUDE.md` de lá antes de mexer no site). Cloudflare bloqueia bots: ler a página pelo Chrome; editar pelo MCP local "travel-tec-elementor".
- Landing de sites: `/sites-para-agencias-de-viagens/` (página 8340)
- GA4: 355416194 (G-ESL3B8SRDJ) · Search Console: sc-domain:traveltec.com.br
- GTM web: conta 6074430578, container 103387581 (GTM-T6H7PVL); server GTM-N6RK4BVZ
- Google Ads: Travel Tec Sistemas Ltda 1972578256 (MCC Travel Tec); tag AW-11381663117
- CRM: Cliente Ideal (Supabase) · formulários → n8n (recebe-forms) → CRM
- Preços do produto de sites: venda R$ 1.600 em até 4x; locação R$ 270/mês

## Testes internos (ignorar nas análises)
- "qa / teste" e hpanel.hostinger.com
