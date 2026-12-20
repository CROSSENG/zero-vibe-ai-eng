# zero-vibe-ai-eng

> **Reference Architecture & Operational Kit (v1.0)** for building, auditing, and rescuing technical engineering software with AI agents under deterministic gates — **zero vibecoding**.  
> *[Ler em Português → `README.md`]*

An open reference architecture that brings classical engineering discipline — independent calculation oracles, adversarial mutation testing, and blind mechanical gates — to AI-assisted technical software development.

## The Engineering Problem

Technical tools started through unverified, probabilistic prompting (*vibecoding*) fail predictably once they pass a few thousand lines of code:
- **Silent numerical regressions:** new prompts break previously validated calculations or boundary conditions without raising alarms.
- **Self-confirming tests:** the same agent that writes the implementation writes lenient tests that approve its own bugs.
- **Resource exhaustion:** running headless browsers (Chromium/Playwright) alongside coding agents on lightweight VMs stalls CPU, RAM, and throughput.

`zero-vibe-ai-eng` enforces the same rigor used in physical engineering design: **an independent specification oracle before coding, strict separation between builder and verifier, and automated destructive testing before any merge.**

## 2-Minute Executable Proof (Quickstart)

Run the mechanical gate against the included sample engineering package (`05_engineering_example/beam_check.js`, a simple elastic beam verification module):

```bash
python3 03_mechanical_gates/pre_revisor.py \
  --package 05_engineering_example/sample_package_D001 \
  --source 05_engineering_example/beam_check.js
```

Expected terminal output:

```text
[PRE_REVISOR] Pacote: sample_package_D001 | Alvo: 05_engineering_example/beam_check.js
[CHECK 1/4] Contrato de artefatos (TAREFA, DIFF, TESTE, PROVA) ....... OK
[CHECK 2/4] Isolamento de território e proteção de testes legados .... OK
[CHECK 3/4] Execução da suíte contra Oráculo congelado (CALC) ........ PASS (6/6)
[CHECK 4/4] Mutação adversária de fronteira nas linhas adicionadas:
  - M01 (linha 46: `<=` -> `<`) ................................. KILLED
  - M02 (linha 47: `<=` -> `<`) ................................. KILLED
  - M03 (linha 48: `&&` -> `||`) ................................. KILLED
[LAUDO] PRE_REVISAO: VERDE (3/3 mutantes mortos — liberado para Juiz Cego REV)
```

If any boundary mutant survives without failing the test suite, the gate locks to `VERMELHO` (RED) and blocks the package from reaching human or blind-judge review.

## Core Engineering Principles

1. **Independent Normative Oracle (Spec-First)** — The agent writing code never defines the numerical truth table for its own tests. An independent Oracle role (`CALC`) freezes inputs, code clauses, expected outputs, and physical invariants (equilibrium, monotonicity, boundary limits) before implementation begins.
2. **Auditable Atomic Package + Destructive Testing** — Nothing merges directly to `main`. Every delivery is an atomic package (`TAREFA`, `DIFF`, `TESTE`, `PROVA`, `PRE_REVISAO`) proving three states (**Fail-Before → Pass-After → Mutation**) plus automated adversarial boundary mutation (`<`/`<=`, `>`/`>=`, `===`/`!==`, `&&`/`||`) on added lines.
3. **Physical Separation & Separation of Powers** — Lightweight static cloud execution (zero browser) is physically isolated from heavy browser/integration lanes. Code producers cannot modify gate scripts (`pre_revisor.py`), weaken legacy tests, or unilaterally defer difficult scope items.

## Operational Architecture (Roles & Budget Modes)

Short, hyphen-free role codes (2–4 characters) streamline parallel multi-agent branches and folders:

| Code | Role | Core Responsibility |
| :--- | :--- | :--- |
| `CUR` | Curator / Orchestrator | Manages queue, package scope, and batch adoption. |
| `CALC` | Engineering Oracle | Freezes the Spec-First calculation oracle before coding. |
| `SP1..SP4` | Static Factory (Zero Browser) | Parallel production in lightweight runtimes (Node/Python/AST + local mutation). |
| `AG1..AG5` | Heavy Arm & Sealing | Full browser/integration environment for batch gate sealing. |
| `REV` | Blind Judge | Evaluates technical intent only after a green mechanical verdict. |
| `UI` | Interface Guardian | Visual rules, layout, and DOM integrity. |
| `CG` | General Auditor | Isolated governance over gate scripts and verification rules. |
| `BAT` | Full Battery & Second Lane | Baseline regression comparison + batch patch stitching (`git am`). |

**Budget Switch (`MP` vs. `MD`):**
- **Heavy Mode (`MP`):** runs all static slots (`SP1..SP4`), multiple heavy sealers (`AG1..AG5`), and dedicated battery (`BAT`) for peak throughput.
- **Standard Mode (`MD`):** keeps `SP1..SP4` handling most production while parking `AG2..AG5`, leaving `AG1` + `BAT` for consolidated batch sealing — cutting quota usage without renaming folders or restructuring the queue.

## Repository Layout

```text
zero-vibe-ai-eng/
├── README.md                    # Portuguese overview
├── README.en.md                 # Technical English overview (this file)
├── LICENSE                      # MIT License
├── MAINTENANCE.md               # Reference Architecture (As-Is) maintenance policy
├── 01_architecture/             # MP/MD modes, post-vibecoding rescue playbook, AI failure catalog
├── 02_roles_and_prompts/        # Operational role contracts (CUR, CALC, SP, AG, REV, BAT)
├── 03_mechanical_gates/         # Generic pre_revisor.py gate, apply_batch.sh, oracle template
├── 04_governance_templates/     # PAREDES.md, FILA.md, CADERNO_MELHORIAS.md templates
└── 05_engineering_example/      # Neutral beam_check.js module + runnable sample_package_D001
```

## Tool Agnosticism & Model Evolution (Snapshot v1.0)

- **Provider-agnostic:** the architecture does not depend on any specific LLM or vendor. In practice, static slots (`SP`) were validated with lightweight cloud agents and heavy lanes (`AG`/`BAT`) with full browser/terminal agents — the exact same contract works with Codex, Claude Code, Cursor, or local CI pipelines.
- **What changes vs. what holds:** models and agent runtimes evolve rapidly, so slot counts (`SP`/`AG`) and budget modes (`MP`/`MD`) can be tuned over time. The need for an **independent oracle (`CALC`), separation of powers, and adversarial mutation** remains constant as long as code generation is probabilistic.

## Maintenance Policy (*Reference Architecture / As-Is*)

Published as a working reference architecture (`v1.0 — December 2026`). There is no individual support SLA; method discussions and gate contributions are reviewed in periodic batches according to engineering project availability. See [`MAINTENANCE.md`](MAINTENANCE.md).

## Authorship & Positioning

Designed by a **Civil, Industrial, and Mechanical Design Engineer** applying classical engineering discipline — independent normative oracles, zero tolerance for silent errors, and deterministic verification gates — to govern AI agents building technical tools.

License: [MIT](LICENSE).
