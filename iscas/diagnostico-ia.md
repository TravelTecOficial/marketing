# Isca — Diagnóstico grátis: "O que o ChatGPT fala da sua agência de viagens"

Status: **desenho aprovado em conversa (01/12/2026). Nada construído.** Substitui os apelos rejeitados da Etapa 2.

## Ideia
Mostrar o problema e a solução, independente de a Travel Tec fazer ou não. A oferta é ver o resultado real na hora.

## 1. Anúncio (vídeo ou carrossel)
- **Problema:** "Pergunte ao ChatGPT qual agência de viagens indicar na sua cidade. Se não for a sua..."
- **Solução (genérica):**
  1. Site próprio claro: quem é, cidade, o que vende.
  2. Ser citado em outros lugares: Google Maps, avaliações, notícias, sites de turismo.
  3. Dados iguais em todos os canais.
- **Chamada (CTA):** "Descubra o que o ChatGPT fala da sua agência de viagens. Diagnóstico grátis."

## 2. Landing page
- Explicação detalhada do problema e da solução.
- **App que gera o relatório na hora:**
  - consulta o DataForSEO (ChatGPT/LLM + Google);
  - mostra o resultado na página;
  - envia uma cópia por e-mail.
- Limite: 1 pesquisa por agência de viagens.
- Lead vai para o CRM via n8n.

### Conteúdo da landing (veio da versão longa do Reels, aprovada por Daniel em 01/12/2026)
- **Por que acontece:** a inteligência artificial não indica quem ela não conhece. Ela lê a internet: sites, avaliações, notícias. Se a sua agência de viagens só existe no Instagram, para a IA ela simplesmente não existe.
- **Solução (três coisas):**
  1. Site próprio e claro, dizendo quem você é, em que cidade está e o que vende.
  2. Ser citado fora dele: Google Maps, avaliações de clientes, notícias e sites de turismo.
  3. Os mesmos dados em todos os canais: nome, endereço e telefone, sem contradição.
- **Travel Tec:** está há mais de 30 anos no mercado e já ajudou centenas de agências de viagens em seu marketing.

## 3. Campos
Nome, agência de viagens, CADASTUR **ou** CNPJ, cidade, site, WhatsApp, e-mail.

## 4. Validação
- **CNPJ:** consulta em tempo real na BrasilAPI/Receita. Basta estar ativo; não filtrar por CNAE (decisão do Daniel, 01/12/2026).
- **CADASTUR:** comparar com os dados abertos trimestrais (dados.turismo.gov.br/dataset/agencia-de-turismo).
  - O arquivo é um XLSX com o código do certificado e o CNPJ.
  - Defasagem de cerca de 3 meses.
  - A confirmar: se o arquivo traz a situação (ativo ou vencido).
- **Não encontrado:** bloqueado, não gera diagnóstico. Sem CNPJ ou CADASTUR válido não é cliente; não vendemos para pessoa física (decisão do Daniel, 01/12/2026).

## Pendências (Daniel)
- OK para começar a construir.

## Ajuste para celular (06/12/2026, v2026.12.17)
- Dados de 02 a 06/12: 367 visitas pagas da Meta, 97% no celular, 13 s de média, 88% saem sem interagir, 2 leads. O formulário ficava a ~3.400 px do topo no celular.
- Mudança aprovada pelo Daniel e publicada: formulário no topo, hero antigo oculto, título novo, campo Site oculto (continua no formulário, vai vazio), balões do SDR e do WhatsApp ocultos nesta página.
- Como foi feito: `custom_css` da página 13791 pelo MCP do site (`elementor-update-page-settings` + `elementor-publish-document`), sem mexer no `_elementor_data`. CSS em `iscas/diagnostico-celular.css`. Desfazer: `elementor-manage-revisions` restore, revisão 13798 (estado anterior).
- Observação: o H1 original ficou no hero oculto; o título visível é um h2 com texto via CSS. Se o tráfego orgânico importar, refazer na estrutura da página.
