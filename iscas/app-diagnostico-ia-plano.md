# App do diagnóstico de IA — plano (aprovado pelo Daniel em 02/12/2026)

Data: 02/12/2026. Página no ar: https://traveltec.com.br/diagnostico-ia-agencia-de-viagens/ (página 13791).

## Como funciona (arquitetura)
1. **Página (WordPress):** o formulário atual manda os dados para um fluxo novo no **n8n** e mostra uma tela "gerando seu diagnóstico" (cerca de 30 a 60 s).
2. **n8n — validação:**
   - CNPJ: BrasilAPI (Receita), precisa estar **ativo** (sem filtro de CNAE).
   - CADASTUR: tabela no n8n carregada do arquivo trimestral de dados.turismo.gov.br.
   - Sem CNPJ ativo ou CADASTUR → bloqueia, sem consulta paga.
   - **1 pesquisa por agência de viagens:** guarda CNPJ/CADASTUR numa tabela do n8n; se já fez, mostra o resultado anterior.
3. **n8n — consultas no DataForSEO:**
   - ChatGPT: "Qual agência de viagens você indica em [cidade]?" (resposta real, com as agências citadas).
   - Google: busca "agência de viagens em [cidade]" (top 10 e Google Maps).
   - Site da agência de viagens: lê a página inicial (tem nome, cidade, o que vende?).
4. **Resultado:** volta para a página na hora e vai por e-mail para a agência de viagens; lead vai ao CRM (mesmo webhook das outras páginas) com a nota do diagnóstico.

## O que o relatório mostra
- A resposta real do ChatGPT e se a agência de viagens foi citada (e quem aparece no lugar).
- Nos 3 pontos da página:
  1. Site próprio e claro: tem site? diz nome, cidade e o que vende?
  2. Citada fora dele: aparece no Google e no Google Maps da cidade?
  3. Dados iguais: nome e telefone do site batem com os do Google Maps?
- O que falta em cada ponto, e o convite para falar com a Travel Tec.

## Custo por diagnóstico (DataForSEO, preços de 02/12/2026)
- ChatGPT (LLM Scraper, live): US$ 0,004
- Google (busca + Maps, live): cerca de US$ 0,004
- Leitura do site: cerca de US$ 0,001
- **Total: menos de US$ 0,01 por diagnóstico (≈ R$ 0,05).** Consultas bloqueadas não custam nada.

## Etapas (uma por vez, com OK)
1. Fluxo no n8n com validação + consultas, testado com 2 ou 3 agências de viagens reais (custo < R$ 1).
2. Ligar na página (tela de espera + resultado).
3. E-mail do relatório + CRM.

## Decidido
- E-mail do relatório sai pelo mesmo SMTP do site (Daniel, 02/12/2026).

## Etapa 1 — FEITA (02/12/2026)
- Fluxo n8n "[TRAVELTEC] Diagnóstico de IA — app (DataForSEO)", id `Pu2tOwQX7V9wdaSr` (NÃO publicado). Webhook POST `/webhook/diagnostico-ia` (exec.traveltec.com.br).
- Entrada: nome, agencia (ou nomeAgencia), documento (ou cadastur_cnpj), cidade, site, telefone/whatsapp, email. `teste: true` (ou um rótulo) grava com chave `teste-...` para não bloquear a agência de viagens real.
- Respostas: `ok` (resultado), `repetido` (resultado guardado), `bloqueado` (CNPJ não ativo ou dados faltando), `pendente` (CADASTUR, validação ainda não feita).
- Tabela `diagnostico_ia_agencias` (id `6WsEaCLir8xkS6PF`): 1 diagnóstico por documento. Se o ChatGPT ou o Google falhar, não grava (a agência de viagens pode tentar de novo).
- Reconhece a agência de viagens pelo nome (com e sem espaços), nome fantasia da Receita, domínio do site e telefone.
- Testes reais (Gramado): Fragatur → citada pelo ChatGPT, no Google Maps, site e telefone ok. Gramado Receptivo → não citada, fora do Google/Maps, sem site. CNPJ inválido → bloqueado. Repetido → devolve o anterior. Custo total dos testes < US$ 0,03.
- Pendências: validação do CADASTUR (tabela dos dados abertos); se a BrasilAPI cair, hoje o CNPJ fica bloqueado.

## Etapa 2 — FEITA (02/12/2026)
- Fluxo n8n `Pu2tOwQX7V9wdaSr` PUBLICADO (webhook `https://exec.traveltec.com.br/webhook/diagnostico-ia`, só aceita chamadas de traveltec.com.br).
- Página 13791: widget HTML `a9d1a99` logo abaixo do formulário (código em `iscas/app-diagnostico-ia-pagina.html`). Depois do envio do formulário (que continua indo ao CRM e ao e-mail do SAC), mostra a tela de espera e o resultado na hora. Se o app falhar, avisa que o diagnóstico vai por e-mail (SAC faz manual).
- Evento GTM no dataLayer: `diagnostico_ia_resultado` (status ok/repetido/bloqueado/pendente/erro). Não está ligado a nenhuma conversão.
- Teste de ponta a ponta na página (Fragatur, modo teste) OK: 02/12/2026.
- Depois de editar a página pela API, limpar o cache do Elementor (ferramenta `elementor-clear-cache` do MCP), senão a página mostra a versão antiga.
- Próximo: etapa 3 (e-mail do relatório para a agência de viagens + dados completos no CRM).

## Etapa 3 — FEITA (02/12/2026)
- E-mail do relatório para a agência de viagens pelo SMTP do site: snippet WPCode **13793** ("Travel Tec - Diagnóstico de IA: e-mail do relatório (n8n)") cria a rota `POST /wp-json/wp/v2/tt-diagnostico-email` (só usuário com `edit_pages`; o n8n usa a credencial "WordPress - Travel Tec"). Está em `/wp-json/wp/v2/` para passar pela exceção do Cloudflare. Daniel aprovou o e-mail ("ficou PERFEITO").
- Só envia na 1ª vez e se o ChatGPT e o Google responderam. Em modo teste, o e-mail vai para o e-mail de atendimento da Travel Tec no CRM.
- CRM: o fluxo acha o lead da Travel Tec no Cliente Ideal (e-mail ou telefone) e acrescenta o diagnóstico no campo `conversao` (CNPJ, razão social, cidade, site, se o ChatGPT cita, quem indicou e os 3 pontos). Modo teste pula o CRM, a não ser com `teste_crm: true`.
- Google com falha frequente no DataForSEO (erro 40101): o fluxo tenta uma 2ª vez.
- Correção: palavras da cidade não contam como nome da agência de viagens (ex.: "Gramado Receptivo").
- Teste de CRM feito no lead de teste do Daniel ("Agencia teste"), que ficou com um diagnóstico de teste no campo conversão.
