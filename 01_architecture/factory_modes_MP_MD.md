# Modos de Operação da Fábrica (`MP` vs. `MD`) e Separação Física (`SP` vs. `AG`/`BAT`)

## 1. O Gargalo Físico (Por que separar)
Executar browsers headless (Chromium/Playwright) na mesma máquina leve onde rodam agentes de codificação satura CPU e RAM, derruba a taxa de conclusão e gera falhas intermitentes (*flaky tests*). A arquitetura separa a operação em duas camadas físicas:

- **Fábrica Estática na Nuvem (`SP1..SP4` — Zero Browser):** opera exclusivamente em runtime leve (Node `vm`, Python, AST e mutação local). Produz código, testes unitários contra o oráculo e rascunhos validados (`_RASCUNHO_NODE_OK`).
- **Braço Pesado e Selagem (`AG1..AG5` / `BAT` — Browser & Integração):** ambiente dedicado com browser e suíte completa. Sela pacotes em lote no portão mecânico (`pre_revisor.py`), compara regressões contra o baseline anterior e aplica a costura em lote na Segunda Raia (`git am`).

## 2. Chave de Orçamento (`MP` vs. `MD`)

| Modo | Sigla | Slots Ativos | Quando Usar |
| :--- | :--- | :--- | :--- |
| **Modo Pesado** | `MP` | `SP1..SP4` + `AG1..AG5` + `BAT` | Sprints de alta vazão com orçamento liberado para paralelismo total. |
| **Modo Padrão** | `MD` | `SP1..SP4` + `AG1` + `BAT` (`AG2..AG5` estacionados) | Rotina diária e economia de cota: `SP` absorve ~100% da produção e `AG1`/`BAT` selam lotes consolidados. |

A troca entre `MP` e `MD` não exige renomear pastas, alterar contratos nem reestruturar a fila (`FILA.md`).
