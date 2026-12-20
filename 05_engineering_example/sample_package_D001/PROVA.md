# PROVA — Evidência em 3 Tempos (`D001`)

1. **Falha-Antes:** com a condição `approved = eluOk || elsOk` (defeito plantado), o caso `C04` falha imediatamente (`AssertionError: Expected false, got true`), comprovando que o teste não é decorativo.
2. **Passa-Depois:** após aplicar `DIFF.patch`, a suíte `TESTE.js` executa `PASS (6/6)` contra o Oráculo congelado (`CALC`).
3. **Mutação Adversária:** executado via `03_mechanical_gates/pre_revisor.py`, todos os 3 mutantes automáticos nas linhas adicionadas (`<=` → `<` em ELS, `<=` → `<` em ELU e `&&` → `||` na aprovação combinada) são capturados (`KILLED`), emitindo `PRE_REVISAO: VERDE`.
