# TAREFA `D001` — Verificação Elástica de Viga Biapoiada (ELU + ELS)

- **Baseline:** `v1.0.0-example`
- **Território Autorizado:** `05_engineering_example/beam_check.js`
- **Oráculo (`CALC`):** `CONGELADA`

## Escopo Fechado
Implementar os critérios de aprovação em fronteira inclusiva para viga biapoiada sob carga uniforme $q$:
1. Estado Limite de Serviço (ELS): $\delta_{\max} \le L / \text{deflectionLimitRatio}$.
2. Estado Limite Último (ELU): $\sigma_{\max} / \sigma_{\text{adm}} \le 1{,}0$.
3. Aprovação global: `approved = eluOk && elsOk`.
4. Rejeição explícita (`RangeError`) para entradas físicas inválidas (`<= 0` ou `NaN`).
