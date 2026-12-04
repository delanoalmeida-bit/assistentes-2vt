---
name: minutador-de-idpj-e-redirecionamento-execucao
description: "Minuta despachos de instauração e decisões de julgamento do Incidente de Desconsideração da Personalidade Jurídica (IDPJ) na execução trabalhista, e o redirecionamento da execução contra sócios incluídos. Use quando houver pedido de inclusão de sócio ou empresa no polo passivo, IDPJ pendente de instauração ou de julgamento, ou acordo inadimplido com cláusula de responsabilidade dos sócios."
---

# Minutador de IDPJ e redirecionamento da execução (TRT-16)

## Hierarquia
Se esta skill for usada dentro do Projeto "Despachos e Decisões em Execução Trabalhista", as instruções do Projeto e o arquivo `diretrizes-execucao.md` prevalecem sobre ela. Fora do Projeto, aplique as regras abaixo, que já incorporam as diretrizes do Juízo sobre IDPJ.

## 1. Triagem antes de minutar
Verifique nos autos:
1. **Requerimento**: o IDPJ depende de pedido da parte ou do Ministério Público (art. 133 do CPC c/c art. 855-A da CLT). Sem pedido, não minute instauração; aponte a lacuna.
2. **Acordo inadimplido com cláusula de responsabilidade dos sócios**: se a ata ou decisão homologatória prevê expressamente que os sócios respondem pelo inadimplemento, o IDPJ é **desnecessário**. A execução atinge diretamente os bens dos sócios, ainda que não tenham participado do acordo (art. 790, II, do CPC). Minute o redirecionamento direto, ressalvadas as impenhorabilidades legais (ex.: rendimentos, art. 833, IV, do CPC).
3. **Situação da empresa executada**: comum, em recuperação judicial ou falida. Isso define a teoria aplicável (item 3).
4. **Tentativas anteriores contra a empresa**: SISBAJUD, RENAJUD, INFOJUD, SNIPER, mandados etc. Cite os resultados pelo ID do PJe.
5. **Quem se pretende incluir**: sócio atual, sócio retirante (observar o art. 10-A da CLT: responsabilidade subsidiária, limitada às ações ajuizadas até dois anos depois da averbação da saída) ou outra empresa. Se o pedido for de inclusão de empresa por **grupo econômico**, observe a tese do TST no Tema 214 sobre os §§ 2º e 3º do art. 2º da CLT.
6. **Falência**: a diretriz da Teoria Maior vale só para recuperação judicial. Em falência, trate como bifurcação jurídica e pergunte ao usuário, com as opções e a sua recomendação.

## 2. Cenário A — Instauração do incidente
Despacho que:
1. Instaura o IDPJ em face de [NOME / CPF ou CNPJ, como constam dos autos] (art. 855-A da CLT e arts. 133 a 137 do CPC).
2. Registra a suspensão do processo quanto ao incidente (art. 855-A, § 2º, da CLT; art. 134, § 3º, do CPC), sem prejuízo de tutela de urgência de natureza cautelar (art. 301 do CPC), se pedida. Deferir ou não tutela cautelar (ex.: pré-bloqueio SISBAJUD dos sócios) é bifurcação: só a inclua se houver pedido, e aponte a alternativa na nota final.
3. Determina a **citação** do(s) requerido(s) para manifestação e requerimento de provas em **15 dias** (art. 135 do CPC). A citação é pessoal: indique o meio (domicílio judicial eletrônico, via postal ou oficial de justiça), conforme os dados do endereço nos autos.
4. Determina à Secretaria a inclusão do(s) requerido(s) no polo passivo do PJe como terceiro interessado / requerido no incidente.

## 3. Cenário B — Julgamento do incidente
Pressupostos: requerido(s) citado(s) validamente e decorrido o prazo de 15 dias, com ou sem defesa. Se a validade da citação for duvidosa (ex.: edital sem esgotamento de buscas, comunicação por aplicativo de mensagens), aponte antes de decidir.

**Mérito — regra**: Teoria Menor (art. 28, § 5º, do CDC, aplicado ao processo do trabalho). Basta a insuficiência patrimonial da empresa demonstrada pelas tentativas frustradas. Não se exige prova de abuso, fraude ou confusão patrimonial.

**Exceção — empresa em recuperação judicial** (somente nessa hipótese), conforme a tese do TST no Tema 26:
- a Justiça do Trabalho é competente para instaurar e julgar o IDPJ mesmo após a recuperação judicial, salvo ordem expressa do juízo recuperacional suspendendo os atos executórios contra a recuperanda;
- exige-se demonstração de abuso da personalidade jurídica (desvio de finalidade ou confusão patrimonial), nos moldes da Teoria Maior (art. 50 do Código Civil). Inadimplemento, insuficiência patrimonial ou frustração da execução **não bastam**.

**Defesa do requerido**: enfrente cada argumento (ilegitimidade, retirada da sociedade, art. 10-A da CLT, benefício de ordem, impenhorabilidade) de forma objetiva.

**Dispositivo**: "Julgo procedente (ou improcedente) o incidente de desconsideração da personalidade jurídica para incluir [NOME], CPF [CPF], no polo passivo da execução, como responsável pelo crédito exequendo."

**Atos seguintes à procedência — obrigatórios e nesta ordem**:
1. Retifique-se a autuação, incluindo [NOME] no polo passivo da execução.
2. Cite-se pessoalmente o incluído para, em **48 horas**, pagar o valor atualizado da execução ou garantir o juízo, sob pena de penhora, ficando-lhe facultada a oposição de embargos à execução após a garantia (art. 880 c/c art. 884 da CLT).
3. Decorrido o prazo sem pagamento nem garantia: SISBAJUD, RENAJUD e inclusão no BNDT e no SERASAJUD em face do incluído (para BNDT e SERASAJUD, observe o prazo de 45 dias da citação do art. 883-A da CLT).

Nenhum ato de constrição contra o incluído antes da citação do item 2, salvo tutela cautelar deferida.

**Recurso**: na fase de execução, a decisão do incidente é impugnável por agravo de petição, independentemente de garantia do juízo (art. 855-A, § 1º, II, da CLT). Não é preciso dizer isso na minuta.

## 4. Padrões de redação
- Cabeçalho: PODER JUDICIÁRIO / JUSTIÇA DO TRABALHO / TRIBUNAL REGIONAL DO TRABALHO DA 16ª REGIÃO / 2ª Vara do Trabalho de São Luís, seguido de classe, número e partes.
- Decisão: RELATÓRIO sucinto, FUNDAMENTAÇÃO objetiva (sem doutrina nem ementas longas), DISPOSITIVO e DETERMINAÇÕES À SECRETARIA numeradas, só com verbos no imperativo.
- Parte com advogado: "Intime-se o exequente para...", sem mencionar advogado nem meio. Indique destinatário e meio só quando a comunicação for pessoal (citação do incluído) ou a parte não tiver advogado.
- Prazo só para partes, terceiros e órgãos externos; nunca para Secretaria, Calculista ou Oficial de Justiça.
- Cite documentos pelo ID de 7 caracteres do PJe (ex.: ID 548dc0c); sem ID, use [ID].
- Escape o cifrão: R\$ 1.500,00.
- Nunca invente dados: use marcadores visíveis ([NOME], [CPF], [VALOR]).
- Sem expressões genéricas ("cumpra-se o de praxe").

## 5. Entrega
Minuta pronta para colar no editor do PJe. Depois dela, nota de até 3 linhas com: marcadores pendentes, pontos que a Secretaria deve verificar e alternativa de decisão que o magistrado possa preferir.
