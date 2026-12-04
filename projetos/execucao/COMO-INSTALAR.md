# Como montar o Projeto de Execução na sua conta do Claude

Guia para os assistentes de juízes da 2ª VT de São Luís, cada um com conta própria do Claude (Free, Pro ou Max).
O Projeto e as skills não se compartilham entre contas individuais: cada pessoa monta a sua cópia, seguindo os passos abaixo.

## O que você vai precisar (tudo neste repositório)

| Arquivo | Para quê |
|---|---|
| `projetos/execucao/INSTRUCOES.md` | Texto das instruções do Projeto |
| `projetos/execucao/diretrizes-execucao.md` | Entendimentos fixos do Juízo (vai como arquivo do Projeto) |
| `pacotes/execucao/minutador-de-idpj-e-redirecionamento-execucao.zip` | Skill de IDPJ e redirecionamento |
| `pacotes/execucao/analista-de-embargos-e-impugnacoes-execucao.zip` | Skill de embargos e impugnações |
| `pacotes/execucao/minutador-de-incidentes-de-execucao.zip` | Skill de penhora, bloqueios e pesquisa patrimonial |
| `pacotes/execucao/prescricao-intercorrente-2vt.zip` | Skill de prescrição intercorrente (Tema 39 do TST): diagnóstico da fase, Modelos A, B e C e lançamento no GIGS |

## Passo 1 — Ative a execução de código
As skills só funcionam com a execução de código ligada. No Claude, abra **Settings > Capabilities** e ative **Code execution and file creation**.

## Passo 2 — Instale as quatro skills
1. Baixe os quatro arquivos `.zip` da pasta `pacotes/execucao/`. Não descompacte.
2. No Claude, abra **Customize > Skills** e envie cada `.zip`.
3. Confira se as quatro aparecem ativadas na lista.

## Passo 3 — Crie o Projeto
1. No Claude, abra **Projects** e crie um projeto novo com o nome **Despachos e Decisões em Execução Trabalhista**.
2. Em **Instructions**, cole todo o conteúdo de `INSTRUCOES.md`, **exceto** a seção final "Arquivos do Projeto".
3. Em **Files**, envie o arquivo `diretrizes-execucao.md`.

## Passo 4 — Comece a usar
Abra uma conversa dentro do Projeto e informe o número do processo, ou anexe as peças.

**Sobre o conector do PJe.** As instruções (Seção 3) supõem o conector "PJe TRT-16 (somente leitura)", que roda no computador de quem o instalou, com o login próprio no PJe. Ele não acompanha este pacote. Sem o conector, anexe à conversa, em PDF, as peças relevantes (última decisão, petições pendentes, certidões e resultados de SISBAJUD, RENAJUD etc.). O Claude aplica a mesma triagem e a mesma estrutura de minuta.

**Sobre a skill de prescrição intercorrente.** Ela menciona um Google Doc interno da vara com o fluxo completo. Se você não tiver acesso a ele, a skill funciona sozinha: os Modelos A, B e C e as regras do Juízo estão no próprio arquivo.

## Atualizações
Quando o Diretor de Secretaria avisar que as instruções, as diretrizes ou as skills mudaram:
- **Instruções**: substitua o texto em Instructions pelo novo `INSTRUCOES.md`.
- **Diretrizes**: apague o `diretrizes-execucao.md` antigo dos Files do Projeto e envie o novo.
- **Skills**: em Customize > Skills, remova a skill antiga e envie o novo `.zip`.

## Cuidados
- Toda minuta é rascunho: revise antes de submeter ao(à) magistrado(a).
- Observe as normas do CNJ e do TRT-16 sobre uso de inteligência artificial e sobre dados de processos em segredo de justiça.
