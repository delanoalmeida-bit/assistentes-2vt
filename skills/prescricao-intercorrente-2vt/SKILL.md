---
name: "prescricao-intercorrente-2vt"
description: "Prescrição intercorrente na 2ª VT de São Luís (Tema 39 do TST): diagnostica a fase do processo no PJe, confere os requisitos e minuta o despacho ou a sentença cabível, com o lançamento do GIGS."
---

# Prescrição intercorrente — 2ª VT de São Luís (TRT-16)

Usuário: Diretor de Secretaria, servidor da equipe ou assistente de juiz da 2ª VT. Entrada: número de um processo em execução (ou a lista de alguns). Saída, por processo: diagnóstico curto + minuta do ato cabível preenchida + texto do lançamento no GIGS.

Fonte do fluxo: Google Doc "Prescrição intercorrente — fluxo da 2ª VT de São Luís (Tema 39/IRR TST)" (ID `1Ws0PgAiSj0FWCeloO29PoScu7m2J42C9qiJiiiYgbrE`) e CDD 2.0, Execução › 08 (códigos `CDD2 Exe 08.01` a `08.03`). Se o texto do Doc divergir desta skill, avise o usuário antes de minutar (se não tiver acesso ao Doc, siga esta skill).

## 1. A tese (Tema 39, TST Pleno, 22/09/2026, IncJulgRREmbRep 0045200-20.2003.5.02.0042)

- **I** — Fato gerador: inércia qualificada do exequente, isto é, descumprimento de ordem judicial **posterior a 11/11/2017**, qualquer que seja a data do trânsito em julgado.
- **II** — A intimação deve ser **específica, cominatória e contextualizada**. Intimação padronizada, automática ou genérica não inicia o prazo.
- **III** — **Intimação pessoal do credor**, além da do advogado.
- **IV** — **Oitiva prévia** antes de declarar a prescrição, sob pena de nulidade (CPC, arts. 9º, 10 e 921, § 5º).
- Declarável de ofício (CLT, art. 11-A, § 2º; ressalva do Tema 91).

## 2. Decisões do Juízo (2ª VT)

- Não se exige suspensão prévia de 1 ano (art. 40 da LEF) antes do biênio.
- Mera renovação de diligência já frustrada, sem fato novo, não é cumprimento.
- Modelos A e B são **despachos assinados** pelo juiz do dígito, não atos ordinatórios.
- Valores já depositados à disposição do Juízo são liberados **preferencialmente ao exequente**, até o limite do crédito; só o saldo volta ao executado.
- Honorários periciais pendentes: o perito é intimado no Modelo A (via PJe).
- Custas e contribuições previdenciárias: em regra dispensadas na sentença (portarias do MF/PGFN). Se não forem dispensáveis, a União é intimada no Modelo A (via PJe).
- Sem a intimação do perito ou da União no Modelo A: a sentença extingue só o crédito do exequente e expede Certidão de Crédito Trabalhista do remanescente, com arquivamento.
- **Não contam como intimação válida** os despachos antigos da CDD com a fórmula "sob pena de remessa ao arquivo provisório por 2 anos, iniciando-se o prazo da prescrição intercorrente", nem "requeira o que entender de direito", nem o CDD22 Exe 11.2. São genéricos e/ou só ao advogado.

## 3. Divisão pelo dígito final

Dígito final = último dígito do número sequencial (processos físicos até 2013, com "00" no fim da primeira parte: vale o último dígito do número físico).

| Dígito | Juiz | Servidor da Secretaria |
|---|---|---|
| 0 | rodízio (hoje Sergei Becker) | Petrus |
| 1, 2, 3 | Saulo Tarcísio de Carvalho Fontes | 1 Petrus; 2, 3 Marina |
| 4, 5, 6 | Márcia Suely Corrêa Moraes Bacelar | 4 Marina; 5, 6 Lucira |
| 7, 8, 9 | Sergei Becker | 7 Petrus; 8 Lucira; 9 Marina ou Petrus |

Assistentes de juiz (casos com alegação de fato impeditivo): finais 1–3 Fábio Henrique; 4–6 Calebe; 7–9 Izabela; 0 Alexsandro (despachos e decisões, desde 17/12/2026). A **sentença de extinção** do dígito 0 não fica com o Alexsandro: vai ao assistente do rodízio de sentenças de liquidação/execução (Calebe de 11/12/2026 a 10/04/2027; depois, perguntar a Delano).

## 4. Procedimento

Use o conector PJe do TRT-16 (somente leitura): metadados, partes, movimentos, peças e texto das peças. Para datas, use as ferramentas de data do conector (data atual, somar data, diferença entre datas). Não calcule datas de cabeça.

### Passo 1 — Levantar os autos

1. Metadados e partes: classe, fase, exequente(s), executado(s), advogado do exequente, perito, União.
2. Movimentos desde o início da execução e, em especial, desde 11/11/2017.
3. Ler o texto dos últimos despachos de execução, certidões, expedientes de intimação (DEJT, Correios/AR, PJe), petições do exequente e certidões de pesquisa (SISBAJUD, RENAJUD, INFOJUD, CNIB, oficial de justiça).
4. Depósitos ou valores bloqueados à disposição do Juízo; honorários periciais pendentes; contribuições previdenciárias e custas pendentes.

### Passo 2 — Filtro: a paralisação é do exequente?

O fluxo só se aplica se o prosseguimento depender **exclusivamente** de ato do exequente. Pare e diga por quê se houver: ato pendente do Juízo ou da Secretaria; diligência em curso; penhora ou bloqueio não resolvido; acordo ou parcelamento em curso; recuperação judicial ou falência do executado; IDPJ ou incidente pendente; recurso pendente.

### Passo 3 — Localizar o despacho cominatório válido

Procure o despacho mais recente que preencha **todos** os critérios:

- [ ] proferido a partir de 11/11/2017;
- [ ] determina providência específica, ligada ao estado dos autos;
- [ ] adverte expressamente que o descumprimento inicia o prazo da prescrição intercorrente;
- [ ] advogado intimado (DEJT) **e** exequente intimado pessoalmente (via postal ou outro meio pessoal), com o expediente nos autos. AR devolvido sem entrega no endereço dos autos vale (art. 274, parágrafo único, do CPC), desde que o expediente tenha sido expedido.

Se nenhum despacho preencher tudo, a fase é **A**.

### Passo 4 — Fase

Marco do biênio = dia seguinte ao término do prazo do despacho cominatório, sem cumprimento.

| Situação | Fase | O que entregar |
|---|---|---|
| Não há despacho cominatório válido | **A** | Minuta do Modelo A |
| Há cominatório válido; prazo ainda corre | **Aguardar** | Nada a minutar; data do fim do prazo |
| Prazo vencido sem cumprimento; biênio em curso | **GIGS** | Certidão de decurso (se faltar) + lançamento do GIGS + data de vencimento |
| Biênio completo, sem fato interruptivo (passo 5) | **B** | Minuta do Modelo B |
| Modelo B expedido (advogado + pessoal), prazo de 15 dias vencido em silêncio | **C** | Minuta do Modelo C |
| Exequente se manifestou após o Modelo B alegando fato impeditivo | **Grupo C** | Resumo da alegação; vai para a tarefa Minutar Despacho, com o assistente do dígito |
| Exequente cumpriu ou praticou ato útil durante o biênio | **Interrompido** | Retomar a execução; comentário de encerramento da atividade `PI-11A` |

### Passo 5 — Fatos que impedem a fase B ou C

Durante o biênio: petição do exequente com providência útil; penhora ou bloqueio efetivo; localização do devedor ou de bens; acordo; recuperação judicial ou falência (Lei 11.101/2005, art. 6º); ato pendente do Juízo, da Secretaria ou do devedor. Mera renovação de diligência frustrada sem fato novo não interrompe.

### Passo 6 — Minutar

- Preencha **todos** os colchetes com dados dos autos: nomes, IDs, datas, pesquisas feitas e providência.
- No Modelo A, escolha a providência que de fato falta (uma ou mais) e apague as demais. O contexto descreve o que já foi tentado, com datas e IDs.
- Inclua os parágrafos do perito e da União só quando houver o crédito respectivo.
- No Modelo C, use o dispositivo alternativo (Certidão de Crédito Trabalhista) se o perito ou a União tinham crédito e não foram intimados no Modelo A. Use o parágrafo de depósito só se houver valor depositado.
- Número da portaria de dispensa: se o usuário não informou, deixe `[Portaria MF/PGFN nº ___]` e avise.
- **Nunca invente IDs, datas ou nomes.** O que não for encontrado fica como `[ID xxxxxxx — conferir]` e entra na lista de pendências.
- Prosa direta, sem enfeite.

### Passo 7 — Entregar

Para cada processo:

```
Processo: 0000000-00.0000.5.16.0002 — dígito X — Juiz(a): ... — Servidor(a): ...
Fase: A | Aguardar | GIGS | B | C | Grupo C | Interrompido | Fora do fluxo
Por quê: 2–4 linhas, com os IDs que sustentam a conclusão
Requisitos do Tema 39: I ✓/✗ · II ✓/✗ · III ✓/✗ · IV ✓/✗/n.a.
Pendências: o que conferir antes de assinar
```

Depois, a minuta (se houver) e o texto do GIGS (se houver).

Em lote, entregue antes uma tabela-resumo (processo, dígito, fase, próximo ato) e depois os blocos individuais.

## 5. GIGS

- Lançar ao certificar o decurso do prazo do Modelo A. Tipo: o prazo/lembrete disponível (ou "Prescrição intercorrente", se criado). Responsável: servidor do dígito.
- Vencimento: término do prazo do Modelo A + 2 anos + 1 dia (calcule com a ferramenta de soma de datas).
- Observação: `PI-11A / Mod. A ID xxxxxxx / prazo venceu em dd/mm/aaaa / biênio vence em dd/mm/aaaa`
- Após o Modelo B: concluir a atividade e lançar `PI-11A / Mod. B ID xxxxxxx / oitiva vence em dd/mm/aaaa`.
- Interrupção: concluir com o comentário `biênio interrompido — petição ID xxxxxxx`.

## 6. Modelos

### Modelo A — despacho cominatório (CDD2 Exe 08.01)

Vistos etc.

A execução encontra-se paralisada e o seu prosseguimento depende exclusivamente de providência a cargo da parte exequente. [CONTEXTO — ex.: As pesquisas patrimoniais realizadas resultaram infrutíferas: SISBAJUD (ID xxxxxxx, em dd/mm/aaaa), RENAJUD (ID xxxxxxx), INFOJUD (ID xxxxxxx) e CNIB (ID xxxxxxx). O executado não foi localizado no endereço constante dos autos (certidão ID xxxxxxx).]

Assim, intime-se a parte exequente, por meio de seu advogado (DEJT) e pessoalmente (via postal, no endereço constante dos autos), para, no prazo de [30] dias, [PROVIDÊNCIA — uma ou mais]:

a) indicar bens do executado passíveis de penhora, com a localização e os dados que permitam a constrição;
b) informar endereço atualizado do executado [nome], para citação/intimação;
c) requerer a instauração de incidente de desconsideração da personalidade jurídica, indicando os sócios e os fundamentos;
d) apresentar os cálculos de liquidação / a atualização do crédito;
e) juntar [documento], indispensável ao prosseguimento;
f) indicar outro meio idôneo e específico ao prosseguimento da execução.

[SE HOUVER HONORÁRIOS PERICIAIS PENDENTES:] Intime-se, igualmente, o(a) perito(a) [nome], credor(a) dos honorários periciais, via PJe, para, no mesmo prazo, indicar meios ao prosseguimento da execução quanto ao seu crédito.

[SE AS CONTRIBUIÇÕES PREVIDENCIÁRIAS NÃO FOREM DISPENSÁVEIS:] Intime-se, igualmente, a União, por sua Procuradoria, via PJe, para, no mesmo prazo, indicar meios ao prosseguimento da execução quanto ao crédito previdenciário.

Ficam a parte exequente [e os demais credores intimados] expressamente ADVERTIDOS de que o descumprimento desta determinação no prazo assinado dará início ao prazo de 2 (dois) anos da prescrição intercorrente (art. 11-A, § 1º, da CLT; Tema 39 da Tabela de IRR do TST). Decorrido esse prazo sem providência útil, a execução poderá ser extinta, inclusive de ofício (art. 11-A, § 2º, da CLT).

Considera-se válida a intimação pessoal dirigida ao endereço constante dos autos, ainda que não recebida pessoalmente, cabendo à parte manter seu endereço atualizado (art. 274, parágrafo único, do CPC, aplicável por força do art. 769 da CLT).

Não será considerado cumprimento desta determinação o pedido de mera renovação de diligências já realizadas sem resultado, desacompanhado de indicação de fato novo.

Decorrido o prazo sem cumprimento, certifique-se a data de seu término e remetam-se os autos ao arquivo provisório, sem prejuízo das inscrições no BNDT e das restrições já lançadas, com registro no GIGS do termo final do biênio.

### Modelo B — despacho de oitiva prévia (CDD2 Exe 08.02)

Vistos etc.

A parte exequente foi intimada, por meio de seu advogado (ID xxxxxxx) e pessoalmente (ID xxxxxxx), para [PROVIDÊNCIA DO DESPACHO COMINATÓRIO] no prazo de [30] dias, com expressa advertência quanto à prescrição intercorrente (despacho ID xxxxxxx). O prazo venceu em [dd/mm/aaaa] sem cumprimento (certidão ID xxxxxxx), e desde então transcorreram mais de 2 (dois) anos sem providência útil ao prosseguimento da execução.

Antes de deliberar sobre a prescrição intercorrente, intime-se a parte exequente, por meio de seu advogado (DEJT) e pessoalmente (via postal, no endereço constante dos autos), para, no prazo de 15 (quinze) dias, manifestar-se a respeito, podendo alegar qualquer fato impeditivo, suspensivo ou interruptivo do prazo prescricional (arts. 9º, 10 e 921, § 5º, do CPC; art. 11-A da CLT; Tema 39 da Tabela de IRR do TST).

Fica a parte exequente advertida de que, no silêncio, os autos virão conclusos para sentença de extinção da execução pela prescrição intercorrente.

Considera-se válida a intimação pessoal dirigida ao endereço constante dos autos (art. 274, parágrafo único, do CPC).

### Modelo C — sentença de extinção (CDD2 Exe 08.03)

SENTENÇA

I – RELATÓRIO

Trata-se de execução trabalhista movida por [EXEQUENTE] em face de [EXECUTADO(S)]. A execução está paralisada por inércia da parte exequente, que, intimada para impulsioná-la sob pena de prescrição intercorrente, não cumpriu a determinação e, ouvida previamente sobre a prescrição, nada alegou. É o relatório.

II – FUNDAMENTAÇÃO

Nos termos do art. 11-A da CLT, ocorre a prescrição intercorrente no processo do trabalho no prazo de 2 (dois) anos, contado do descumprimento, pelo exequente, de determinação judicial no curso da execução, podendo ser declarada de ofício em qualquer grau de jurisdição (§§ 1º e 2º).

O Tribunal Pleno do TST, no julgamento do Tema 39 da Tabela de Incidentes de Recursos de Revista Repetitivos (IncJulgRREmbRep 0045200-20.2003.5.02.0042, em 22/09/2026), fixou tese vinculante segundo a qual a prescrição intercorrente pressupõe: (I) a inércia qualificada do exequente, materializada no descumprimento de ordem judicial posterior à vigência da Lei 13.467/2017, independentemente da data do trânsito em julgado; (II) intimação específica, cominatória e contextualizada; (III) intimação pessoal do credor, sem prejuízo da intimação do advogado; e (IV) prévia oitiva da parte, para que possa opor fato impeditivo à extinção.

Todos os requisitos estão presentes:

a) ordem posterior à Lei 13.467/2017: o despacho ID xxxxxxx foi proferido em [dd/mm/aaaa];
b) intimação específica e cominatória: o despacho determinou que a parte exequente [PROVIDÊNCIA], diante de [CONTEXTO RESUMIDO], com expressa advertência de que o descumprimento daria início ao prazo da prescrição intercorrente;
c) intimação do advogado e pessoal: o advogado foi intimado pelo DEJT (ID xxxxxxx) e a parte, pessoalmente, por via postal (ID xxxxxxx) [se o AR voltou sem entrega: no endereço constante dos autos, o que torna válida a intimação, nos termos do art. 274, parágrafo único, do CPC];
d) descumprimento e decurso do biênio: o prazo venceu em [dd/mm/aaaa] sem cumprimento (certidão ID xxxxxxx), e transcorreram mais de 2 (dois) anos sem providência útil, sem causa suspensiva ou interruptiva;
e) oitiva prévia: a parte exequente foi intimada, por seu advogado (ID xxxxxxx) e pessoalmente (ID xxxxxxx), para se manifestar sobre a prescrição (despacho ID xxxxxxx) e permaneceu em silêncio.

A paralisação decorreu exclusivamente da inércia da parte exequente, não havendo ato pendente a cargo do Juízo, da Secretaria ou do executado. Impositivo, portanto, o reconhecimento da prescrição intercorrente.

[SE HOUVER DEPÓSITO NOS AUTOS:] A prescrição ora reconhecida não alcança os valores já depositados à disposição do Juízo (ID xxxxxxx). Tais valores já integravam o patrimônio do credor e deveriam ter-lhe sido liberados no tempo devido, de modo que lhe serão entregues até o limite de seu crédito, restituindo-se ao executado apenas eventual saldo.

III – DISPOSITIVO

Ante o exposto, DECLARO a prescrição intercorrente da pretensão executiva e EXTINGO a execução, com resolução do mérito, nos termos do art. 11-A, § 2º, da CLT, c/c os arts. 924, V, e 925 do CPC.

Sem ônus para as partes (art. 921, § 5º, do CPC). [SE FOR CASO DE DISPENSA:] Dispensam-se as custas e as contribuições previdenciárias remanescentes, nos termos da [Portaria MF/PGFN nº ___].

[ALTERNATIVA — perito e/ou União NÃO intimados no despacho cominatório, substituindo os dois parágrafos anteriores:] Ante o exposto, DECLARO a prescrição intercorrente da pretensão executiva da parte exequente e EXTINGO a execução quanto ao seu crédito, com resolução do mérito, nos termos do art. 11-A, § 2º, da CLT, c/c os arts. 924, V, e 925 do CPC. Quanto aos créditos remanescentes — [honorários periciais / custas / contribuições previdenciárias] —, cujos titulares não foram intimados nos moldes do Tema 39, expeça-se Certidão de Crédito Trabalhista e arquivem-se os autos.

Após o trânsito em julgado:

1. liberem-se as restrições e constrições eventualmente existentes (SISBAJUD, RENAJUD, CNIB e outras);
2. excluam-se os executados do BNDT e dos cadastros de inadimplentes relativos a este processo;
3. [havendo valores depositados à disposição do Juízo: libere-se ao exequente, até o limite de seu crédito, com os recolhimentos previdenciários e fiscais incidentes, e restitua-se ao executado eventual saldo];
4. arquivem-se os autos em definitivo.

Intimem-se as partes.

## 7. Limites

- Nunca proponha a sentença (Modelo C) se algum requisito do Tema 39 não estiver comprovado nos autos. Volte à fase cabível e diga o que falta.
- Processo com alegação de fato impeditivo, tese nova ou dúvida sobre a validade da intimação: grupo C (assistente do dígito), com resumo do ponto.
- A skill só lê o PJe e minuta. Assinar, expedir e lançar no GIGS ficam com a equipe.