# CADERNO DE MELHORIAS — Vacinas Anti-IA (Erro → Regra Mecânica)

Toda falha real capturada em produção, revisão cega ou bateria deve virar uma trava determinística (nunca apenas um "lembrete de prompt").

| Data | Incidente / Erro Observado | Causa Raiz | Vacina Mecânica Implantada | Verificação de Eficácia |
| :--- | :--- | :--- | :--- | :--- |
| `2026-12-20` | Teste passou mesmo após trocar `<=` por `<` na verificação de flecha limite. | Casos de teste não cobriam a fronteira exata (`ratio === 1.0`). | Mutação adversária automática nas linhas adicionadas do `DIFF` via `pre_revisor.py`. | Mutante `M01` morto com sucesso em `sample_package_D001`. |
