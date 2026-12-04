# Como montar o Assistente Calculista na sua conta do Claude

Guia para os assistentes de juízes da 2ª VT de São Luís, cada um com conta própria do Claude (Free, Pro ou Max).
O Projeto e as skills não se compartilham entre contas individuais: cada pessoa monta a sua cópia, seguindo os passos abaixo.

## O que você vai precisar (tudo neste repositório)

| Arquivo | Para quê |
|---|---|
| `projetos/assistente-calculista/INSTRUCOES.md` | Texto das instruções do Projeto |
| `pacotes/assistente-calculista/ficha-liquidacao-trabalhista.zip` | Lê o título (ou a minuta) e monta a Ficha de Liquidação |
| `pacotes/assistente-calculista/gerador-pjc.zip` | Gera o .PJC para importar no PJe-Calc (já traz o modelo do gerador) |
| `pacotes/assistente-calculista/transposicao-sapt1-pjecalc.zip` | Transpõe cálculo do SAPT1 ou anexo de sentença líquida para o Cálculo Externo (já traz o modelo) |
| `pacotes/assistente-calculista/lancamento-pjecalc.zip` | Lançamento tela a tela pelo navegador (opcional; exige Claude in Chrome) |

Os modelos `.PJC` já estão dentro dos pacotes das skills. Não é preciso enviá-los ao Projeto.

## Passo 1 — Ative a execução de código
As skills rodam scripts em Python. No Claude, abra **Settings > Capabilities** e ative **Code execution and file creation**.

## Passo 2 — Instale as skills
1. Baixe os arquivos `.zip` da pasta `pacotes/assistente-calculista/`. Não descompacte.
2. No Claude, abra **Customize > Skills** e envie cada `.zip`.
3. Confira se aparecem ativadas na lista. A `lancamento-pjecalc` só é útil se você usar o Claude in Chrome.

## Passo 3 — Crie o Projeto
1. No Claude, abra **Projects** e crie um projeto com o nome **Assistente Calculista**.
2. Em **Instructions**, cole todo o conteúdo de `INSTRUCOES.md` (sem o título da primeira linha, se preferir).
3. Não há arquivos a enviar em **Files**.

## Passo 4 — Comece a usar
Abra uma conversa dentro do Projeto e informe o número do processo.

**Sem o conector do PJe (situação normal de quem não o instalou).** As instruções supõem o conector "PJe TRT-16 (somente leitura)", que roda no computador de quem o instalou, com o login próprio no PJe. Ele não acompanha este pacote. Sem ele, o Claude vai pedir:
1. as peças em PDF: inicial, sentença, embargos de declaração, acórdãos, certidão de trânsito e os documentos úteis ao cálculo (TRCT, contracheques, extrato do FGTS, recibos de férias, conforme o caso);
2. o PJC do processo: no PJe-Calc, crie um cálculo com **Obter do PJe**, salve a aba Dados do Processo e exporte (Operações → Exportar). Dele o gerador tira número, partes e advogados.

**Fluxo de um cálculo.**
1. O Claude entrega o `.PJC`, um quadro da ficha e uma nota com as premissas e os pontos a conferir.
2. No PJe-Calc: Operações → Importar. **Não regere as ocorrências** depois de importar.
3. Faça o que a nota pedir na tela (ex.: custas de liquidação), liquide e imprima o relatório.
4. Anexe o PDF do relatório na mesma conversa: o Claude confere contra a ficha e aponta só as divergências.

## Atualizações
Quando o Diretor de Secretaria avisar que as instruções ou as skills mudaram:
- **Instruções**: substitua o texto em Instructions pelo novo `INSTRUCOES.md`.
- **Skills**: em Customize > Skills, remova a skill antiga e envie o novo `.zip`.

## Cuidados
- Todo cálculo gerado é rascunho: confira o relatório antes de submeter ao(à) magistrado(a). As premissas da nota são escolhas que o juiz pode fazer de outro modo.
- O calendário de feriados do gerador é o de São Luís-MA, e a tabela da contribuição social cobre de 01/2010 a 10/2026. Fora disso, o gerador para com erro.
- Observe as normas do CNJ e do TRT-16 sobre uso de inteligência artificial e sobre dados de processos em segredo de justiça.
