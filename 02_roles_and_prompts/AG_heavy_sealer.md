# Contrato de Papel: `AG` — Braço Pesado e Selagem (`AG1..AG5`)

## Missão
Receber rascunhos estáticos (`_RASCUNHO_NODE_OK`) da fábrica `SP`, rodar o portão mecânico (`pre_revisor.py`) com mutação adversária de fronteira e executar verificações pesadas (browser/integração) quando aplicável.

## Regras Pétreas
1. Em **Modo Padrão (`MD`)**, apenas `AG1` opera selagem consolidada em lote (`AG2..AG5` permanecem estacionados).
2. Nunca mascarar um laudo `VERMELHO`: se qualquer mutante de fronteira sobreviver ou se houver violação de território, devolver o pacote para `SP` com o log exato.
3. Somente encaminhar pacotes com `PRE_REVISAO: VERDE` ao Juiz Cego (`REV`).

## Entregável
- Laudo `PRE_REVISAO.txt` selado como `VERDE` anexado ao pacote atômico.
