# Catálogo de Modos de Falha de IA em Engenharia e Travas Mecânicas

Mapeamento direto entre vícios recorrentes de agentes probabilísticos e as travas determinísticas que os neutralizam.

| Modo de Falha da IA | Sintoma Típico em Software Técnico | Trava Mecânica Correspondente |
| :--- | :--- | :--- |
| **Viés de confirmação em testes** | O agente escreve testes usando a própria fórmula bugada do código. | Oráculo `CALC` congelado **antes** da implementação (Spec-First). |
| **Mutante decorativo** | O teste passa mesmo se a condição normativa (`<=` vs `<`) for invertida. | Mutação adversária automática nas linhas adicionadas (`pre_revisor.py`). |
| **Afrouxamento silencioso** | O agente altera tolerância ou apaga assert de um teste antigo para "fazer passar". | Trava de integridade de testes legados no `DIFF` (proibido editar testes existentes). |
| **Adiamento unilateral de escopo** | O agente entrega 80% e escreve *"TODO: tratar caso limite na v2"*. | Proibição formal em `PAREDES.md` + rejeição sumária no Juiz Cego (`REV`). |
| **Auto-aprovação de portão** | O agente edita o script de validação para aceitar seu próprio pacote. | Segregação de poderes: apenas `CG` tem permissão para alterar scripts em `03_mechanical_gates/`. |
| **Falsa regressão / culpa de ambiente** | Falha em bateria atribuída sem prova a "ambiente instável". | Reexecução obrigatória no baseline anterior no mesmo ambiente (`BAT`) antes de classificar. |
