---
name: numero-fisico-cnj-2vt
description: Converte o número de processo físico da 2ª VT de São Luís (NNNNN/AAAA, ex. 736/1999) no número CNJ com dígito verificador e confere no PJe se o processo foi migrado. Use quando um ofício, e-mail, malote ou petição citar processo no formato antigo.
---

# Número físico → número CNJ (2ª VT de São Luís, TRT-16)

Ofícios de cartórios, leiloeiros, bancos e outros juízos ainda citam processos da vara no formato antigo `NNNNN/AAAA` (às vezes `NNN/AA` ou com sufixo, como `736/1999-2`). Esta skill gera o número no padrão CNJ (Res. CNJ 65/2008) e, quando o processo tiver sido migrado, localiza-o no PJe.

A conta é a mesma da planilha `DVnew.xlsx` que Delano usa (fonte: ghiorzi.org/DVnew.htm). A planilha recebe o sequencial em A1, o ano em B1 e `5160002` em C1, e devolve o número com DV em D1.

## Regra de montagem

- **Sequencial (7 dígitos):** número físico com 5 dígitos + "00". Ex.: 736 → `00736` + `00` → `0073600`.
- **Ano:** o do ajuizamento, com 4 dígitos (`07` → 2007; `99` → 1999).
- **J.TR.OOOO:** `5.16.0002` para a 2ª VT de São Luís. Outra unidade: trocar o `OOOO` (`--orgao`).
- **DV (mod 97):** `DV = 98 − ((((N × 10⁴ + AAAA) mod 97) × 10⁹ + JTROOOO × 100) mod 97)`, com 2 dígitos.
- O sufixo após o ano (`-2` em `736/1999-2`) é desprezado.

Exemplos conferidos com Delano (09/12/2026):

| Físico | CNJ |
|---|---|
| 736/1999 | 0073600-19.1999.5.16.0002 |
| 1209/2007 | 0120900-93.2007.5.16.0002 |
| 1166/2007 | 0116600-88.2007.5.16.0002 |
| 01323/2008 | 0132300-70.2008.5.16.0002 |

## Como usar

1. Rode o script, sem fazer a conta de cabeça:
   ```
   python3 scripts/cnj.py 736/1999-2 1209/2007 1166/07
   python3 scripts/cnj.py --orgao 0004 512/2005      # outra unidade
   python3 scripts/cnj.py --conferir 0073600-19.1999.5.16.0002
   ```
2. **Verificar se o processo foi migrado para o PJe:** consulte `processo_metadados` (conector "PJe TRT-16") com o número gerado.
   - Se encontrar, a tramitação foi convertida para o PJe: informe fase, tarefa atual e órgão julgador. O número CNJ não muda com a migração.
   - Se não encontrar, os autos continuam físicos. O mais comum é estarem no Setor de Arquivo (sarquivos@trt16.jus.br; gestaodocumento@trt16.jus.br) ou terem sido devolvidos à origem, no caso de carta precatória. Diga isso e não presuma nada sobre a situação do processo.
3. **Dígito de distribuição interna:** em processo físico é o 5º algarismo do sequencial (`0073600` → 3), não o último. Use a tabela da skill `gestao-vara-2vt`.

## Integração com as outras rotinas

- **Malote e e-mail:** documento que cite só o número antigo → converter, conferir no PJe e então seguir a regra da juntada.
- Se Delano informar que os processos já estão arquivados definitivamente ou são precatórias devolvidas, não há o que deliberar: arquivar a mensagem em "Processos físicos". Foi o caso do ofício de leilão da 2ª VT de Imperatriz em 09/12/2026.
- Ano 2013 com sequencial ≥ 0016000 terminado em 00: confirmar a autuação no PJe antes de tratar como físico.
