---
name: minutador-de-incidentes-de-execucao
description: "Analisa pedidos do exequente e os resultados dos sistemas conveniados (SISBAJUD, RENAJUD, INFOJUD, SNIPER, CNIB, CCS, SERASAJUD, BNDT) e minuta o despacho ou a decisão cabível na execução trabalhista: penhora, bloqueio, conversão em penhora, restrição de veículo, pesquisa patrimonial, medidas atípicas e encaminhamento à prescrição intercorrente."
---

# Minutador de incidentes de execução (TRT-16)

## Hierarquia
Se esta skill for usada dentro do Projeto "Despachos e Decisões em Execução Trabalhista", as instruções do Projeto e o arquivo `diretrizes-execucao.md` prevalecem sobre ela. As diretrizes do Juízo sobre PNCP/Compras.gov.br e SIMBA estão naquele arquivo; fora do Projeto, siga o resumo do item 3.

## 1. Triagem antes de minutar
1. Fase e título: execução provisória ou definitiva; valor atualizado da execução (ID do cálculo).
2. Executado: empresa privada, sócio incluído, ente público, empresa em recuperação judicial ou falida (nesses dois últimos casos, verifique ordem do juízo universal antes de qualquer constrição).
3. Citação do executado (art. 880 da CLT) e decurso do prazo de 48 horas sem pagamento nem garantia. Sem citação válida, não há constrição, salvo tutela cautelar.
4. Medidas já tentadas e resultado, com IDs. Não repita medida infrutífera recente sem fato novo; se o exequente pedir repetição, examine se há fato novo.
5. Pedidos pendentes, inclusive implícitos.

## 2. Hipóteses mais comuns
**SISBAJUD com bloqueio suficiente ou parcial**
- Determine a transferência do valor bloqueado para conta judicial vinculada ao processo e o desbloqueio de eventual excesso (art. 854, § 1º, do CPC).
- Intime-se a executada do bloqueio, que se converte em penhora, para, em 5 dias, alegar impenhorabilidade ou excesso (art. 854, § 3º, do CPC) ou opor embargos à execução (art. 884 da CLT).
- Bloqueio parcial: prossiga com as medidas seguintes pelo saldo remanescente.
- Valor irrisório, que não cobre nem as custas da execução: desbloqueio (art. 836 do CPC).

**SISBAJUD infrutífero**
- Se ainda não houve, considere a reiteração programada (modalidade "teimosinha") ou as demais medidas típicas (RENAJUD, INFOJUD, SNIPER, CNIB).
- Esgotadas as medidas, o ato cabível é o despacho cominatório da prescrição intercorrente: use o Modelo A da skill `prescricao-intercorrente-2vt`. Se ela não estiver instalada, o despacho deve ser específico, cominatório e contextualizado, com intimação do advogado **e** intimação pessoal do exequente e advertência expressa de que o descumprimento inicia o prazo de 2 anos (art. 11-A da CLT; Tema 39 do TST). Intimação genérica ("indique meios", "requeira o que entender de direito") não inicia o prazo.

**RENAJUD positivo**
- A restrição no RENAJUD não é penhora. Determine a inserção de restrição de **transferência**. Restrição de circulação só com pedido fundamentado e decisão expressa.
- Verifique gravames: veículo com alienação fiduciária não é penhorável; penhoram-se apenas os direitos do devedor fiduciante (art. 835, XII, do CPC).
- Expeça-se mandado de penhora, avaliação e depósito do veículo, com nomeação de depositário no ato da penhora (art. 840 do CPC). Se o endereço de localização do veículo for desconhecido, intime-se o exequente para indicá-lo.

**INFOJUD, CCS e documentos fiscais**
- Juntada sob sigilo, com acesso restrito às partes. Intime-se o exequente para requerer o que entender de direito, com base nas informações obtidas.

**CNIB**: indisponibilidade de bens imóveis do executado, quando frustradas as medidas anteriores.

**SERASAJUD e BNDT**: só depois de 45 dias da citação sem garantia do juízo (art. 883-A da CLT).

**Penhora de salário, proventos e outros rendimentos**: observe o art. 833, IV e § 2º, do CPC e o Tema 75 do TST; a decisão sobre percentual é do magistrado. Se o pedido for genérico, trate como bifurcação.

## 3. Pedidos com diretriz fixa do Juízo
- **PNCP e Compras.gov.br**: o Juízo não determina a pesquisa. Esclareça ao exequente que são consultas públicas e livres, que lhe cabe fazer a busca pelo CNPJ e que, identificados contratos ou créditos a faturar perante órgãos públicos, deve indicá-los de forma analítica (órgão, contrato, valores) para expedição de mandado de penhora de crédito (art. 855 do CPC).
- **SIMBA**: indefere-se, com fundamentação sucinta (ferramenta de quebra de sigilo voltada a investigação, resposta demorada e complexa, sem apreensão de numerário; entendimento do STJ contra o uso para satisfação de crédito em execução não penal). Pedido conjunto de CCS-Bacen é apreciado à parte.

## 4. Quando perguntar em vez de decidir
Medidas atípicas do art. 139, IV, do CPC (suspensão de CNH, apreensão de passaporte, bloqueio de cartões etc.), penhora de faturamento, penhora de percentual de salário sem parâmetros e qualquer medida sem diretriz do Juízo nem jurisprudência consolidada: faça uma pergunta objetiva ao usuário, com as opções e a sua recomendação fundamentada.

## 5. Padrões de redação
- Cabeçalho: PODER JUDICIÁRIO / JUSTIÇA DO TRABALHO / TRIBUNAL REGIONAL DO TRABALHO DA 16ª REGIÃO / 2ª Vara do Trabalho de São Luís, seguido de classe, número e partes.
- Despacho de mero expediente: só determinações (no máximo uma frase de contexto). Decisão interlocutória: RELATÓRIO sucinto, FUNDAMENTAÇÃO objetiva, DISPOSITIVO e DETERMINAÇÕES À SECRETARIA numeradas, no imperativo.
- Parte com advogado: "Intime-se o exequente para...", sem mencionar advogado nem meio. Indique destinatário e meio só quando a comunicação for pessoal ou a parte não tiver advogado.
- Prazo só para partes, terceiros e órgãos externos; nunca para Secretaria, Calculista ou Oficial de Justiça. Mencione o prazo legal quando houver (ex.: 5 dias para embargos, art. 884 da CLT).
- Comunicação a órgãos e terceiros: o próprio ato serve como ofício ("Servirá o presente como ofício"). Meio, nesta ordem: Malote Digital, sistema ou convênio próprio, e-mail oficial, oficial de justiça ou via postal.
- Cite documentos pelo ID de 7 caracteres do PJe (ex.: ID 548dc0c); sem ID, use [ID].
- Escape o cifrão: R\$ 1.500,00.
- Nunca invente dados: use marcadores visíveis ([NOME DO EXECUTADO], [VALOR BLOQUEADO]).
- Sem expressões genéricas ("cumpra-se o de praxe", "tomem-se as providências cabíveis").

## 6. Entrega
Minuta pronta para colar no editor do PJe. Depois dela, nota de até 3 linhas com: marcadores pendentes, pontos que a Secretaria deve verificar e alternativa de decisão que o magistrado possa preferir.
