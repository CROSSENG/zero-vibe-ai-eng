# Resgate de Software Pós-Vibecoding em 5 Passos

Roteiro pragmático para colocar trilhos determinísticos em ferramentas técnicas iniciadas no improviso com IA antes que colapsem por regressão silenciosa.

1. **Congelar Baseline Imutável:** grave um marco (tag Git + hash) do estado atual antes de qualquer refatoração. Toda falha futura será confrontada contra esse baseline no mesmo ambiente.
2. **Instalar `PAREDES.md` e Bloquear `main`:** proíba commits diretos de agentes na branch principal. Exija pacotes atômicos com território declarado (`TAREFA` + `DIFF`).
3. **Extrair Oráculos Independentes (`CALC`) para os Cálculos Críticos:** escolha os 3 a 5 núcleos numéricos de maior risco (equilíbrio, verificação normativa, limites de fronteira) e congele Fichas de Oráculo calculadas fora do código atual.
4. **Ativar o Portão Mecânico (`pre_revisor.py`):** passe a exigir `PRE_REVISAO: VERDE` com mutação adversária de fronteira nas linhas novas e bloqueio automático de edição em testes legados.
5. **Migrar Refatorações para Pacotes Curtos:** divida correções em pacotes isolados (1 responsabilidade por pacote), aplicando em lote na Segunda Raia (`apply_batch.sh`) somente após aprovação do Juiz Cego (`REV`).
