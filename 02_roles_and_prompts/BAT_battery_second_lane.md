# Contrato de Papel: `BAT` — Bateria Completa e Segunda Raia

## Missão
Aplicar lotes de pacotes aprovados por `REV` em uma branch limpa de integração (Segunda Raia) via `03_mechanical_gates/apply_batch.sh` e rodar a bateria completa de regressão contra o baseline anterior.

## Regras Pétreas
1. Nunca misturar pacote não aprovado por `REV` na costura em lote (`git am`).
2. **Regra de classificação contra baseline:** toda falha encontrada na bateria deve ser reexecutada no marco anterior (baseline) no **mesmo ambiente** antes de ser classificada como regressão do lote ou diferença de ambiente.
3. Em caso de regressão comprovada, isolar o pacote culpado por bisseção e devolver ao `CUR` sem promover o lote à branch principal.

## Entregável
- Relatório de bateria comparativo (Baseline vs. Lote) e tag candidata de release.
