---
name: "triagem-diaria-minutar-despacho"
description: "Tria os processos que entraram na tarefa Minutar Despacho do PJe (2ª VT de São Luís) no dia anterior. Indica se cabe na CDD, se pede modelo novo, se é urgente ou se é complexo."
---

# Triagem diária da tarefa "Minutar Despacho"

## Para que serve

Na 2ª VT de São Luís (TRT-16), três servidores da Secretaria minutam os despachos simples com base na **Cartilha de Despachos e Decisões (CDD)**. O que não está na CDD vai para a tarefa "Minutar Despacho", onde espera o assistente de juiz do dígito. A caixa é o maior gargalo da unidade.

Na triagem dos 126 processos mais antigos (nov/2026), 62% cabiam na CDD ou em despacho simples, 21% pediam um modelo novo e só 17% eram complexos. O filtro de entrada falha. Esta triagem diária pega o problema na porta, um dia depois.

Para cada processo que entrou na caixa no período, responda a quatro perguntas:
1. Cabe na CDD ou num modelo avulso aprovado? Se sim, em qual item.
2. É um caso repetitivo que pede um modelo novo?
3. É urgente?
4. É complexo de fato e exige o assistente de juiz?

## Entrada

- **Preferencial:** o arquivo `.md` gerado pelo botão "Entradas de ontem: Minutar Despacho" (repositório relatorio-caixas-pje). Use o bloco ```json, que traz `processos[]` com cnj, idProcesso, classe, fase, entradaNaTarefa, digitoFinal, assistentePeloDigito, partes, entes públicos, recuperação judicial ou falência, sindicato, prioridades, comentarioNoPJe, segredoDeJustica, lotes e assuntos.
- **Alternativa:** uma lista de números de processo colada pelo usuário.
- **Juiz, assistente e servidor:** sempre pelo dígito final, que depende da origem do processo:
  - **Nativo do PJe** (ajuizado a partir de 15/02/2013, quando o PJe-JT foi implantado na 2ª VT; numeração a partir de 0016000): 7º dígito do número sequencial (0016610 → 0).
  - **Físico, migrado ou não** (autuado até 14/02/2013): o número sequencial é o físico de 5 dígitos + "00". Desprezar o "00": o dígito é o 5º algarismo (0132300-70.2008 → 3).
  - **Como distinguir:** ano ≤ 2012 → físico. Ano ≥ 2014 → nativo, mesmo terminando em 00. Ano 2013: abaixo de 0016000 → físico; 0016000 ou acima e não termina em 00 → nativo; 0016000 ou acima e termina em 00 → confirmar a autuação no PJe (antes de 15/02/2013 → físico).
  - O campo `digitoFinal` do arquivo do botão só vale se coincidir com essa regra.

  Use a tabela da seção 0 do `catalogo-modelos.md`. Hoje ela é assim:
  - Juiz: finais 1–3, Saulo (titular); 4–6, Márcia; 7–9, Sergei. O final 0 reveza; atualmente está com Sergei.
  - Assistente de juiz (grupos B e C): finais 1–3, Fábio Henrique (Dr. Saulo); 4–6, Calebe (Dra. Márcia); 7–9, Izabela (Dr. Sergei); 0, Alexsandro (desde 17/12/2026, para despachos e decisões, inclusive tutelas de urgência e informações em MS, conflito de competência e reclamação). Sentenças não passam por esta caixa; se um processo do final 0 depender, na verdade, de sentença de liquidação/execução, aponte na Observação que ela é do assistente do rodízio (Calebe de 11/12/2026 a 10/04/2027).
  - Servidor da Secretaria (grupos A e D): finais 0, 1 e 7, Petrus; 2, 3 e 4, Marina; 5, 6 e 8, Lucira. Final 9: escreva "Marina ou Petrus" e não escolha.

  A tabela do catálogo prevalece sobre este resumo. O campo `assistentePeloDigito` do arquivo do botão só vale se coincidir com ela.
- **Férias:** confira a seção 0.1 do catálogo (férias dos servidores). Se o destino estiver de férias na data da triagem, mantenha o destino pelo dígito e escreva "(férias até dd/mm)" ao lado do nome, na mensagem do Chat e na Observação da planilha. Exceção: processo **URGENTE** cujo assistente de juiz esteja de férias vai para o assistente que cobre pela regra da seção 0.1 do catálogo (finais 0–4 com um dos outros dois, finais 5–9 com o outro); escreva "(cobrindo [nome], de férias até dd/mm)" ao lado do nome. Se **dois** assistentes estiverem de férias ao mesmo tempo, o assistente remanescente assume os URGENTES de **todos** os dígitos (seção 0.1 do catálogo). Férias do Alexsandro: o URGENTE do final 0 vai para o assistente do rodízio do dígito 0 (hoje Calebe) ou, se este também estiver de férias, para quem o cobre (com Calebe fora, Fábio); escreva "(cobrindo Alexsandro, de férias até dd/mm)". Fora essas exceções, não redistribua: quem cobre é decisão de Delano. Na R6, se um dos secretários de audiência estiver de férias, indique só o outro.
- **Magistrado afastado:** Dr. Sergei atua na VT de Balsas, com prejuízo da jurisdição na 2ª VT, de 09 a 11/12/2026 e de 14 a 18/12/2026 (Portarias GPRE 967 e 988/2026). Cobertura definida por Delano (09/12/2026), válida para os afastamentos do Dr. Sergei: os dígitos dele passam aos outros juízes, finais **0 e 7 → Dr. Saulo** e finais **8 e 9 → Dra. Márcia**. Na mensagem do Chat e na coluna Juiz da planilha, escreva o juiz que cobre seguido de "(cobrindo Dr. Sergei)". Os assistentes não mudam por causa disso: seguem a regra de férias acima.
- Se nada for anexado, peça o arquivo. Não invente a lista.

## Fontes de consulta

- **Catálogo de modelos:** o arquivo `catalogo-modelos.md` do Projeto. **Leia-o primeiro, em toda execução.** Ele é o índice único de três fontes:
  - a CDD 2.0 (`CDD2`), que prevalece;
  - a CDD de 2022 (`CDD22`), só nos capítulos ainda não migrados;
  - os modelos avulsos do servidor Petrus (`PET`).

  O catálogo também traz a divisão por dígito final (seção 0), os modelos excluídos, as regras de roteamento (seção 6) e as pendências (seção 7). Cite pelo código do catálogo: `CDD2 Liq 01.05`, `CDD22 Exe 11.2`, `PET Domicílio eletrônico`. Nunca indique um modelo excluído, riscado, marcado "não usar" ou "em elaboração".
- **Texto dos modelos:** os arquivos de origem nos arquivos do Projeto. São a CDD 2.0 (.odt), a CDD de 2022 (.docx) e os cadernos PET (PDFs "CDD e Orientações", "CumSen Geral", "CumSen VIDÃO", "CumPrSe EMSERH" e "CumPrSe Vidão"). Consulte o texto quando o título não bastar para decidir. A CDD muda com frequência: use sempre a versão do arquivo, nunca a memória. Se o catálogo e o arquivo divergirem, vale o arquivo; aponte a divergência no fim do relatório.
- **Modelos novos:** os modelos avulsos acrescentados depois entram no catálogo. Não cite modelo que não esteja nele.
- **Histórico:** a planilha "Triagem diária – Minutar Despacho" no Google Drive (ver Saída). Ela serve para detectar repetição entre os dias.
- **Calibração:** a triagem piloto (PDF nos arquivos do Projeto). Ela mostra o nível de detalhe e os critérios já validados pelo usuário.

## Como ler cada processo

1. Abra o processo no PJe pelo conector, usando o número. Leia os **movimentos e documentos juntados depois do último ato do magistrado**: a petição nova, a certidão, o decurso de prazo, o retorno do TRT.
2. Se o título da peça não basta, leia o texto. Se o texto não estiver disponível, classifique pelo título e anote "classificado pelo título; conferir".
3. **Segredo de justiça** ou processo sem acesso: grupo "—", ato "triagem manual". Não deduza nada.
4. Se o conector do PJe não estiver disponível, diga isso e pare. Não classifique só pelos metadados do arquivo, porque eles não dizem por que o processo está concluso.
5. Trabalhe em lotes de até 25 processos. Se houver mais, avise quantos faltam.

## Classificação (um grupo por processo)

**A. Cabe na CDD, em modelo avulso ou em despacho simples.** Volta para o **servidor da Secretaria do dígito**, que aplica o modelo.

São atos de impulso. Exemplos:
- vista ou ciência às partes;
- intimar para indicar meios, sob pena de arquivo provisório (art. 11-A);
- homologar cálculos não impugnados;
- remeter ao calculista;
- liberar valores e expedir alvará;
- devolver saldo à executada;
- homologar acordo em execução;
- ciência do retorno do TRT e prosseguimento;
- intimar ente público (535 CPC, RPV);
- habilitação de crédito no juízo falimentar;
- certidões de imóveis pelo próprio autor.

Indique o código do catálogo. Se o modelo precisa de ajuste, escreva "(adaptado)" e diga o quê. Se o modelo varia conforme o juiz (⚖), escolha a variante do juiz do dígito final.

Os **modelos de massa** do catálogo (PET marcados "massa": casos Vidão/IADVH, EMSERH, Bom Preço) também são grupo A quando o caso é idêntico, inclusive para sentenças de impugnação e de embargos à execução. Destino: o servidor do dígito, como nos demais casos. Antes de usar os modelos de EE do caso Vidão, confira as "regras dos EE" no catálogo. Se houver tese nova, o grupo é C.

**B. Repetitivo sem modelo.** O assistente faz o modelo uma vez e a Secretaria aplica em bloco.

Padrões já identificados, com o nome a usar na coluna Situação-padrão:
- `pesquisas-patrimoniais`: pedido genérico de bateria de convênios (SISBAJUD teimosinha, RENAJUD, INFOJUD, CNIB, CCS, SERASAJUD, SNIPER, CENSEC). Depende de uma diretriz do Juízo sobre o que se defere de ofício.
- `cumsen-correios-parecer-calculista`: acolhe o parecer do calculista e expede RPV.
- `idpj-instauracao`: instauração de IDPJ e citação dos sócios (art. 855-A CLT).
- `renajud-positivo`: restrição, mandado de penhora e avaliação.
- `alvara-seguro-desemprego-fora-prazo`
- `seguro-garantia-deposito-recursal`
- `patio-detran-art-328-ctb`
- `saldo-remanescente-arquivado`: pedido do mesmo escritório em processos arquivados (Bradesco, Unisys).

Um padrão novo entra no grupo B quando:
- aparece em **2 ou mais processos do mesmo dia** (ou do mesmo lote do arquivo), ou
- soma **3 ou mais ocorrências** no histórico da planilha.

Na primeira ocorrência, classifique como A (despacho simples) ou C, conforme o caso. Registre a situação-padrão mesmo assim, para a contagem.

**C. Complexo de fato.** Fica com o assistente do dígito.

É o que exige decisão com fundamentação de mérito ou de valoração. Exemplos:
- impugnação à penhora ou alegação de impenhorabilidade;
- embargos à execução ou impugnação aos cálculos com teses;
- exceção de pré-executividade;
- decisão de IDPJ já instruído;
- fraude à execução;
- embargos de terceiro ou pedido de terceiro sobre a constrição;
- alcance da recuperação judicial (stay, juízo universal);
- tutela cautelar;
- chamamento do feito à ordem;
- critério de liquidação controvertido;
- reunião de execuções;
- penhora de salário concorrente com outros juízos.

Se houver skill de execução aplicável, indique: `minutador-de-incidentes-de-execucao`, `analista-de-embargos-e-impugnacoes-execucao` ou `minutador-de-idpj-e-redirecionamento-execucao`. O assistente passa a revisar uma minuta em vez de redigir do zero.

**D. Conclusão desnecessária.** O ato já está determinado e só falta a Secretaria cumprir. Exemplos:
- pesquisa já autorizada e não feita;
- suspensão em curso, sem petição nova;
- ofício a reiterar.

O processo volta para o **servidor da Secretaria do dígito**, que cumpre o que já foi determinado, sem despacho novo. Indique o ID ou a data do ato a cumprir.

**Exceção: INFOJUD e SNIPER (R5).** Só o assistente de juiz faz essas duas pesquisas e já minuta a decisão sobre o resultado. Quando o despacho determina INFOJUD e/ou SNIPER, a conclusão com essas pesquisas pendentes é regular, e não grupo D.
- Se as demais determinações do despacho já foram cumpridas: grupo C, com o assistente do dígito. Na observação, escreva "R5: fazer INFOJUD/SNIPER e decidir sobre o resultado". Não conta como falha do filtro nem entra na contagem de situações-padrão do grupo B.
- Se ainda falta cumprir outra medida que a Secretaria executa (SISBAJUD, RENAJUD, CNIB etc.): grupo D. O servidor do dígito cumpre o que falta e depois faz a conclusão para o INFOJUD/SNIPER. Diga quais medidas faltam.

**Regras de roteamento (catálogo, seção 6):**
- **R1.** Impugnação aos cálculos em CumSen contra Correios, Bom Preço, CEF, Vale ou Atacadão → calculista Ubiratan.
- **R3.** HTE sem procuração:
  - se a parte ainda não foi intimada → grupo A, despacho para juntar a procuração;
  - se foi intimada e o prazo venceu sem a juntada → sentença de extinção.
- **R4.** MAPA (Maranhão Parcerias S.A.) → Fazenda Pública, com todas as prerrogativas, inclusive precatório ou RPV.
- **R5.** INFOJUD/SNIPER determinado e pendente:
  - demais determinações cumpridas → grupo C, com o assistente do dígito;
  - outra medida da Secretaria ainda pendente → grupo D, com o servidor do dígito.
- **R6.** Indicação e nomeação de perito, em qualquer fase (CDD22 Con 4.1; CDD2 Liq 01.11) → grupo A, com destino nos secretários de audiência, **Adolfo ou Jefferson** (não escolha entre os dois). Os demais atos da perícia seguem a regra geral. Perícia controvertida (cabimento, objeto, impugnação à nomeação) → grupo C.

Na dúvida entre A e C, escolha **C** e explique o motivo na observação. Errar para o lado do assistente custa menos que um despacho errado.

## Urgência (marcação independente do grupo)

Marque **URGENTE** e diga o motivo e a data-limite quando houver:
- tutela de urgência ou cautelar pendente de apreciação;
- prazo que vence em até 10 dias e faz o pedido perder o objeto: vencimento de acordo, leilão marcado, prazo do art. 328 CTB, prescrição;
- verba de natureza alimentar bloqueada ou pedido de desbloqueio de salário ou aposentadoria;
- liberação de valores a credor com prioridade forte: idoso acima de 80, doença grave, deficiência;
- pedido de celeridade reiterado, ou pedido parado há meses e cobrado nos autos;
- ofício ou cobrança do TRT, da Corregedoria, de outro juízo ou de outro órgão com prazo.

A prioridade legal comum (idoso, por exemplo) **não** torna o caso urgente. Ela vai só na observação. Das 272 prioridades da caixa, só umas 15 são fortes.

## Saída

1. **Mensagem para o Google Chat** (espaço "[AVISOS] 2ª VT de São Luís - Avisos"). Esta é a saída principal. Entregue-a **dentro de um bloco de código** (```), para que o botão de copiar leve o texto cru, com os asteriscos. Depois pergunte se deve postar. Com o "ok" de Delano, poste pela Rotina 1 da skill `google-chat-2vt`. Sem o ok, não poste. Em execução sem ninguém para responder, só deixe o texto pronto. Siga estas regras:
   - O Google Chat **não mostra** tabelas, títulos com # nem links em Markdown. Use só `*negrito*`, `_itálico_` e linhas começadas com `• `.
   - Escreva o número CNJ completo de cada processo, sem link.
   - Uma linha por processo, curta: o que fazer e com qual modelo. Nada de fundamentação.
   - Omita seções vazias e pessoas sem processos.
   - O limite é de cerca de 4.000 caracteres por mensagem. Se passar, divida em "Parte 1/2" e "Parte 2/2", cortando entre seções, cada parte num bloco de código.
   - Processo em segredo de justiça: só o número e "triagem manual", sem nomes de partes.
   - Na mensagem do Chat não entram nomes de partes nem dados pessoais. Use só o número, a classe e o ato.

   Modelo da mensagem:

   ```
   *Triagem – Minutar Despacho – entradas de DD/MM/AAAA*
   N processos: A x | D x | B x | C x

   🔴 *URGENTES*
   • 0000000-00.0000.5.16.0002 – motivo, prazo → Nome

   *VOLTAM PARA A SECRETARIA* (aplicar modelo ou cumprir)

   *Petrus*
   • 0000000-00.0000.5.16.0002 (CumSen) – homologar e intimar para pagar – CDD2 Liq 02.02
   • 0000000-00.0000.5.16.0002 (ATOrd) – cumprir o despacho de 10/11 (SISBAJUD já deferido) – sem despacho novo

   *Marina*
   • ...

   *Lucira*
   • ...

   *Marina ou Petrus* (final 9)
   • ...

   *CALCULISTA – Ubiratan*
   • ...

   *SECRETÁRIOS DE AUDIÊNCIA – Adolfo ou Jefferson* (nomear perito)
   • 0000000-00.0000.5.16.0002 (ATOrd) – nomear perito – CDD22 Con 4.1

   *FICAM COM OS ASSISTENTES*

   *Fábio Henrique*
   • 0000000-00.0000.5.16.0002 (CumSen) – impugnação à penhora (bem de família) – Dr. Saulo

   *Izabela* (férias até 19/12)
   • 0000000-00.0000.5.16.0002 (ATSum) – INFOJUD/SNIPER do despacho de 10/11 e decisão sobre o resultado – Dr. Sergei

   *MODELOS A CRIAR*
   • pesquisas-patrimoniais – 3 processos (finais 2, 5, 7) → Fábio Henrique, Calebe e Izabela
   ```

   Detalhes:
   - Em A e D, a linha diz o ato e o código do modelo (A) ou o ato já determinado (D).
   - Em C, diz a questão a decidir e o juiz.
   - Em B, o processo aparece na lista do assistente com "(modelo novo: <situação-padrão>)" e também em "Modelos a criar".
   - Os urgentes aparecem no topo **e** de novo na lista de quem vai agir.
   - O nome da seção "Volta para a Secretaria" já cumpre o papel de retorno ao Escaninho. Não faça lista separada.
2. **Notas para Delano**, fora do bloco de código e curtas, só quando houver:
   - processos classificados só pelo título da peça ("conferir");
   - divergência entre o responsável no PJe e a regra do dígito;
   - processos não lidos;
   - "Lacunas do catálogo": modelo da CDD22 usado e ainda não migrado, modelo que não se encaixou bem, divergência entre o catálogo e o arquivo.

   Não repita na conversa a tabela completa. O detalhe vai para a planilha.
2. **Planilha de histórico.** Use o Google Sheets, com o conector, na planilha "Triagem diária – Minutar Despacho". Se ela não existir, crie-a com a aba "Triagem" e o cabeçalho abaixo. Acrescente uma linha por processo. Nunca apague linhas antigas.

   Colunas: Data da triagem | Processo | Classe | Fase | Entrada na caixa | Juiz | Assistente (dígito) | Servidor (dígito) | Grupo | Destino | Urgente | O que está pendente | Ato sugerido (modelo) | Situação-padrão | Observação | Status

   O Destino é quem age: o servidor (A, D), o assistente (B, C), o calculista (R1) ou os secretários de audiência (R6: "Adolfo ou Jefferson").

   O Status começa como "A fazer". Antes de gravar, confira se o processo já tem linha com a mesma data de entrada, para evitar duplicata. Sem conector do Google, entregue as linhas em CSV no fim e avise.
3. **Às sextas-feiras** (ou quando pedirem), acrescente ao fim da mensagem do Chat, em até 4 linhas, os indicadores:
   - entradas da semana por grupo;
   - % de A+D, que indica o tamanho da falha do filtro de entrada;
   - as situações-padrão mais frequentes, para orientar a revisão da CDD.

## Regras

- Não minute por padrão. Indique o modelo. Gere a minuta só se o usuário pedir, e só para os processos que ele indicar.
- Cada classificação tem que se apoiar no que foi lido no processo. Se não leu, diga. Não especule sobre o conteúdo de peças não lidas.
- Juiz, assistente e servidor vêm sempre do dígito final, mesmo que o PJe mostre outro responsável. Se houver divergência, aponte nas notas para Delano e na planilha ("PJe: <nome>"), não na mensagem do Chat.
- Ente público: observe as prerrogativas (prazos, RPV ou precatório, nada de SISBAJUD contra a Fazenda). Recuperação judicial ou falência: verifique o juízo universal antes de sugerir constrição.
- Linguagem direta. A tabela é instrumento de trabalho, não relatório.