# Ficha de Oráculo Normativo (Spec-First — Papel `CALC`)

- **ID do Pacote:** `DXXX`
- **Status:** `CONGELADA` (não alterar após despacho para `SP`)
- **Módulo Alvo:** `<caminho/do/modulo>`
- **Referência Técnica / Norma:** `<equação clássica ou cláusula normativa>`

## 1. Entradas e Unidades (SI / Consistentes)
- Liste cada variável, símbolo, unidade obrigatória e domínio válido (ex.: `L > 0`, `E > 0`, `I > 0`).

## 2. Equações e Critérios de Aprovação
- Escreva as fórmulas fechadas e a condição exata de aprovação/reprovação (incluindo se a fronteira é `<=` ou `<`).

## 3. Tabela de Gabarito Independente (Calculada Fora do Código)
| Caso | Entradas | Saída Esperada | Tolerância | Propósito |
| :--- | :--- | :--- | :--- | :--- |
| `C01` | Nominal seguro | `aprovado = true` | `1e-6` | Caso base |
| `C02` | Fronteira exata (`taxa = 1.000`) | `aprovado = true` | `1e-9` | Matar mutante `<=` → `<` |
| `C03` | Excede limite (`taxa = 1.001`) | `aprovado = false` | `1e-9` | Garantir reprovação |
| `C04` | Entrada inválida (`L <= 0`) | `throw Error` | Exato | Bloquear erro silencioso |

## 4. Invariantes Físicos Obrigatórios
- Monotonicidade (aumentar carga nunca reduz momento ou flecha).
- Combinação lógica estrita (ELU e ELS devem ambos passar; falha em um reprova o elemento).
