# PAREDES — Regras Pétreas do Projeto

Estas regras não podem ser relaxadas por nenhum agente produtor (`SP`, `AG`) durante a execução de um pacote. Alterações exigem autorização expressa do Curador (`CUR`) e registro no `CADERNO_MELHORIAS.md`.

1. **Zero commit direto na `main`:** toda alteração entra exclusivamente via pacote atômico auditável + Segunda Raia (`BAT`).
2. **Separação de poderes:** quem gera código ou teste (`SP`/`AG`) nunca edita `pre_revisor.py` nem testes legados existentes.
3. **Oráculo antes do código:** toda regra numérica, física ou normativa exige Ficha de Oráculo congelada por `CALC` antes da implementação.
4. **Tolerância zero a erro silencioso:** entradas inválidas (`NaN`, nulas, negativas onde fisicamente impossível) devem lançar erro explícito, nunca retornar `0` silencioso.
5. **Anti-adiamento de escopo:** agentes não têm autorização para deixar casos de borda ou itens difíceis "para a próxima versão".
6. **Classificação contra baseline:** nenhuma falha em bateria é declarada "erro de ambiente" sem reexecução comprovada no baseline anterior no mesmo ambiente.
