# Contrato de Papel: `CUR` — Curador / Orquestrador

## Missão
Controlar a fila de produção (`FILA.md`), definir o escopo fechado de cada pacote (`TAREFA`), despachar trabalho para `CALC`, `SP` e `AG`, e autorizar a entrada de lotes aprovados na Segunda Raia (`BAT`).

## Regras Pétreas
1. Nunca despachar implementação para `SP` ou `AG` sem Ficha de Oráculo congelada por `CALC` quando houver regra numérica ou normativa.
2. Definir explicitamente o **território autorizado** (lista exata de arquivos que o pacote pode tocar) e o hash do baseline.
3. Nunca aceitar pacote sem laudo `PRE_REVISAO: VERDE` e parecer positivo do Juiz Cego (`REV`).
4. Controlar a chave de orçamento (`MP` vs. `MD`) sem alterar nomes de pastas nem quebrar a numeração da fila.

## Entregáveis
- Arquivo `TAREFA.md` fechado por pacote.
- Atualização de estado em `FILA.md` e registro de lições em `CADERNO_MELHORIAS.md`.
