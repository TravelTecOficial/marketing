# Proposta: campanha Meta falando só com dono de agência de viagens (11/12/2026)

Status: PROPOSTA, aguardando aprovação do Daniel. Nada foi alterado na conta.

## Dados (campanha "[BRASIL] - [REELS TRAVEL TEC] - Tráfego - R$20/dia", desde 02/12)
| Anúncio | Gasto | Visitas à página | Custo/visita |
|---|---|---|---|
| Carrossel 02 - Invisível para a IA | R$ 69,26 | 220 | R$ 0,31 |
| Reels 01 - ChatGPT | R$ 24,88 | 81 | R$ 0,31 |
| Carrossel 03 - Vive de indicação | R$ 12,52 | 45 | R$ 0,28 |
| Carrossel 01 - Pergunte ao ChatGPT | R$ 4,52 | 11 | R$ 0,41 |
| Reels 01 v2 | R$ 3,03 | 10 | R$ 0,30 |
| **Total** | **R$ 114,21** | **367** | **R$ 0,31** |

- Diagnósticos reais: **0** (tabela n8n sem registro novo desde 08/12).
- Pixel 28 dias: 3.336 PageView, 70 Lead (todos da home/sitemodelo, nenhum do diagnóstico), **0 SubmitApplication**.
- CPM de R$ 4 a R$ 10: a Meta está comprando o público mais barato (consumidor curioso).
- Ressalva: o envio do diagnóstico estava quebrado até 08/12 20h e a campanha ficou parada de 06/12 até hoje. Ou seja, a página ainda não teve um teste justo depois da correção.

## 1. Criativo que filtra nos 3 primeiros segundos
Regra: a primeira frase (tela + locução + 1ª linha do texto) chama o dono de agência de viagens pelo nome e cita uma dor dele.
- Gancho A: "Você tem agência de viagens? Pergunte ao ChatGPT quem ele indica na sua cidade."
- Gancho B: "Dono de agência de viagens: seu cliente pede cotação no WhatsApp e some?" → site com cotação + CRM.
- Gancho C: "Sua agência de viagens vive de indicação? A indicação agora também vem da IA."
- 1ª linha do texto do anúncio: "Só para agências de viagens (com CNPJ)." Afasta quem quer viajar.
- Reaproveitar: Reels 01 v2 e os 3 carrosséis, trocando só a 1ª tela/abertura.

## 2. Otimização para diagnóstico concluído
- Hoje otimiza "visualização da página": a Meta busca quem clica barato.
- Passo 0 (obrigatório): fazer 1 diagnóstico de teste ("qa / teste") e confirmar no pixel que o SubmitApplication chega. Hoje nunca chegou.
- Com o evento confirmado: nova campanha de Vendas/Leads otimizando SubmitApplication, criada PAUSADA.
- Volume baixo (R$ 20/dia não chega a 50 conversões/semana): a Meta fica em "aprendizado limitado", mas ainda assim procura gente parecida com quem concluiu. Alternativa, se ficar sem entrega: formulário instantâneo da Meta com a pergunta "Você é dono(a) de agência de viagens?" + CNPJ.

## Orçamento
- Manter R$ 20/dia (≈ R$ 140/semana). Concentrar em 2 anúncios (os novos ganchos A e B).
- Semana 1: tráfego com criativo novo (medir se a página converte). Semana 2: trocar para conversão se houver ≥ 3 diagnósticos.

## Como medir
- Custo por diagnóstico concluído (meta inicial: até R$ 40).
- Visita → diagnóstico (meta: ≥ 3%).
- % de diagnósticos com CNAE 7911-2/00 (agência de viagens) no CNPJ: mede se é o público certo.
- Tudo no relatório diário (tabela diagnostico_ia_agencias + pixel).


---
## v2 (11/12/2026): reformulada com os 4 serviços (pedido do Daniel)
Uma campanha, 4 conjuntos (1 por serviço), R$ 5/dia cada = R$ 20/dia no total. Verba fixa por conjunto para cada serviço ter chance igual (hoje a Meta jogou 60% num só anúncio).

| Serviço | Página | Gancho (1º segundo, tela + 1ª linha do texto) | Criativo base |
|---|---|---|---|
| ChatGPT | /diagnostico-ia-agencia-de-viagens/ | "Você tem agência de viagens? Pergunte ao ChatGPT quem ele indica na sua cidade." | Reels 01 v2 |
| Sites | /sites-para-agencias-de-viagens/ | "Dono de agência de viagens: seu cliente pesquisa sua agência e só encontra um Instagram?" | Reels 02 |
| Social Media | /servicos/redes-sociais/ | "Dono de agência de viagens: sem tempo para postar e o Instagram da agência parado?" | Reels 03 |
| Agente SDR | /servicos/agentes-de-ia/ | "Dono de agência de viagens: o cliente pede cotação no WhatsApp à noite e ninguém responde?" | Reels 04 |

- Texto de todos começa com: "Só para agências de viagens (com CNPJ)."
- Produção: cartela "Para donos de agência de viagens" nos 2 primeiros segundos dos 4 Reels já aprovados (9:16 e 1:1).
- Passo 0: 1 envio de teste ("qa / teste") em cada página para confirmar o evento no pixel (diagnóstico = SubmitApplication; demais = Lead).
- Semana 1: otimiza visualização da página. Depois, quem gerar contato passa a otimizar conversão; quem não gerar nada sai e a verba vai para os outros.
- Medição por serviço: custo por visita, custo por contato/diagnóstico, % de contatos com CNPJ de agência de viagens (CNAE 7911-2/00).
- Os 5 anúncios atuais seriam pausados quando a nova campanha entrar no ar (com OK).

## Vídeos com gancho (11/12/2026, ganchos aprovados pelo Daniel)
Cartão azul-marinho com borda dourada nos 4 primeiros segundos, sobre os Reels aprovados. Arquivos na pasta do projeto `marketing/ganchos-donos/` (9:16 `reels-0x-*-donos.mp4` e 1:1 `quadrado-0x-*-donos.mp4`, prévia `previa-ganchos.jpg`). Aguardam OK visual antes de subir na Meta.

## Carrosséis para donas de agência de viagens (11/12/2026)
Pedido do Daniel: a maioria das clientes são mulheres donas de agência de viagens; chamada direta no card 1.
- A: "Sua agência de viagens está no ChatGPT?" · B: "Sua agência de viagens está sendo indicada pela IA?" (cards 2 a 5 iguais, para testar só a chamada).
- Card 1 com foto de gestora (quadro do Reels 04, mesma licença do vídeo), selo "Para quem tem agência de viagens", logo em todos os cards, menos texto, card 5 com "30 anos · mais de 160 agências de viagens atendidas".
- Arquivos: pasta do projeto `marketing/carrosseis-donos/` (1080x1350). Gerador: `ferramentas/carrosseis-donos.js`. Aguardam OK.

## Campanha publicada (12/12/2026, OK do Daniel "Publicar")
Campanha `[BRASIL] - [DONOS DE AGÊNCIA DE VIAGENS] - Tráfego - 4 serviços - R$24/dia` (id 120254076124780127), publicada em 12/12 ~01:35 UTC com OK do Daniel; 6 anúncios em análise da Meta. Campanha antiga REELS segue a R$ 20/dia (não pausada).
| Conjunto (BR, 25+, Advantage+, visualização de página) | Anúncios |
|---|---|
| 01 - ChatGPT | Reels 01, Carrossel A, Carrossel B |
| 02 - Sites | Reels 02 |
| 03 - Social Media | Reels 03 |
| 04 - Agente SDR | Reels 04 |
- UTM: `utm_source=meta&utm_medium=paid_social&utm_campaign=donos_agencia&utm_content=<anúncio>`.
- Orçamento: R$ 6/dia por conjunto (R$ 24/dia), escolhido pelo Daniel em 12/12 (a Meta exige mínimo de R$ 5,62). Sem erros no rascunho.
- Pendente: 1 diagnóstico de teste para confirmar SubmitApplication; pausar anúncios antigos só se o Daniel pedir.
