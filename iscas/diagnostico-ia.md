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
