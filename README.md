# zero-vibe-ai-eng

> **Reference Architecture & Operational Kit** for building, auditing, and rescuing engineering software with AI agents under deterministic gates — **zero vibecoding**.  
> *[Read in English → `README.en.md`]*

**Arquitetura de referência aberta (v1.0)** para construir, auditar e resgatar ferramentas técnicas de engenharia com agentes de Inteligência Artificial sob rigor determinístico: oráculo normativo independente, ensaio destrutivo por mutação adversária e portões mecânicos de revisão cega.

## O Problema de Engenharia

Ferramentas técnicas iniciadas por execução probabilística sem rastreabilidade (*vibecoding*) falham de forma previsível ao cruzar alguns milhares de linhas:
- **Erro silencioso de regressão:** novos prompts alteram verificações antigas sem sinalizar desvio numérico ou de fronteira normativa.
- **Viés de confirmação em testes:** o mesmo agente que gera o código escreve testes auto-referentes que validam os próprios bugs.
- **Saturação de ambiente:** misturar agentes codificadores com browsers headless (Chromium/Playwright) na mesma máquina leve derruba CPU, RAM e vazão.

`zero-vibe-ai-eng` aplica ao desenvolvimento assistido por IA a mesma disciplina de projetos reais de engenharia: **memorial/oráculo independente antes da implementação, segregação entre quem executa e quem verifica, e ensaio destrutivo automatizado antes de qualquer aprovação.**

## Prova Rodável em 2 Minutos (Quickstart)

Antes da teoria, rode o portão mecânico sobre o pacote de exemplo incluído (`05_engineering_example/beam_check.js`, verificação elástica simples de viga):

```bash
python3 03_mechanical_gates/pre_revisor.py \
  --package 05_engineering_example/sample_package_D001 \
  --source 05_engineering_example/beam_check.js
```

Saída esperada no terminal:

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

Se qualquer operador de fronteira sobreviver sem quebrar o teste, o laudo trava em `VERMELHO` e o pacote não chega à revisão humana ou do Juiz Cego.

## Princípios Universais da Arquitetura

1. **Oráculo Normativo Independente (Spec-First)** — Quem implementa o código nunca define o gabarito numérico do próprio teste. Antes do código, o papel de Oráculo (`CALC`) congela entradas, equações/itens normativos, saídas esperadas e invariantes físicos (equilíbrio, monotonicidade, limites).
2. **Pacote Auditável + Ensaio Destrutivo** — Nenhuma mudança entra direto na branch principal. Toda entrega é um pacote atômico (`TAREFA`, `DIFF`, `TESTE`, `PROVA`, `PRE_REVISAO`) com prova em 3 tempos (**Falha-Antes → Passa-Depois → Mutação**) e mutação adversária automática nas linhas adicionadas (`<`/`<=`, `>`/`>=`, `===`/`!==`, `&&`/`||`).
3. **Separação Física e Segregação de Poderes** — Execução estática leve em nuvem (zero browser) separada do braço pesado de integração/browser; quem produz código nunca altera o script de portão (`pre_revisor.py`) nem afrouxa testes legados, e não tem autonomia para adiar itens difíceis de escopo.

## Arquitetura Operacional (Papéis e Modos)

Para operação multiagente paralela sem atrito de nomenclatura, os papéis usam siglas curtas de 2 a 4 caracteres (sem hífen):

| Sigla | Papel | Responsabilidade Principal |
| :--- | :--- | :--- |
| `CUR` | Curador / Orquestrador | Controla a fila, escopo dos pacotes e adoção de lotes. |
| `CALC` | Oráculo de Engenharia | Congela a Ficha de Oráculo normativa antes de qualquer código. |
| `SP1..SP4` | Fábrica Estática (Zero Browser) | Produção paralela em runtime leve (Node/Python/AST + mutação local). |
| `AG1..AG5` | Braço Pesado e Selagem | Ambiente completo (browser/integração) para selagem em lote no portão. |
| `REV` | Revisor / Juiz Cego | Julga apenas intenção técnica após `PRE_REVISAO: VERDE`. |
| `UI` | Guardião de Interface | Regras visuais, layout e integridade de DOM. |
| `CG` | Conferente Geral | Governança isolada dos scripts de portão e auditoria. |
| `BAT` | Bateria e Segunda Raia | Bateria completa contra baseline anterior + costura em lote (`git am`). |

**Chave de Orçamento (`MP` vs. `MD`):**
- **Modo Pesado (`MP`):** liga toda a fábrica estática (`SP1..SP4`), múltiplos seladores pesados (`AG1..AG5`) e bateria dedicada (`BAT`) para vazão máxima.
- **Modo Padrão (`MD`):** mantém `SP1..SP4` absorvendo quase toda a produção e estaciona `AG2..AG5`, deixando apenas `AG1` + `BAT` para selagem em lote — economia de cota sem renomear pastas nem alterar a fila.

## Estrutura do Repositório

```text
zero-vibe-ai-eng/
├── README.md                    # Visão geral em português (este arquivo)
├── README.en.md                 # Versão completa em inglês técnico
├── LICENSE                      # MIT License
├── MAINTENANCE.md               # Política de Arquitetura de Referência (As-Is)
├── 01_architecture/             # Modos MP/MD, resgate pós-vibecoding e catálogo de falhas de IA
├── 02_roles_and_prompts/        # Contratos operacionais (CUR, CALC, SP, AG, REV, BAT)
├── 03_mechanical_gates/         # Portão pre_revisor.py, costura apply_batch.sh e ficha de oráculo
├── 04_governance_templates/     # Templates de PAREDES.md, FILA.md e CADERNO_MELHORIAS.md
└── 05_engineering_example/      # Módulo beam_check.js + pacote auditável rodável (sample_package_D001)
```

## Independência de Ferramentas e Evolução dos Agentes (Snapshot v1.0)

- **Agnóstico de provedor:** a arquitetura independe de LLM ou fornecedor. Na validação prática, os slots estáticos (`SP`) foram operados com agentes leves em nuvem e o braço pesado (`AG`/`BAT`) em ambientes com browser e terminal — mas o mesmo contrato opera com Codex, Claude Code, Cursor ou pipelines locais de CI.
- **O que muda vs. o que permanece:** modelos e ferramentas de IA evoluem rápido; a proporção de slots (`SP`/`AG`) e a chave `MP`/`MD` podem ser recalibradas conforme novos agentes surjam. Já a necessidade de **oráculo independente (`CALC`), segregação de poderes e mutação adversária** permanece enquanto o gerador de código for probabilístico.

## Política de Manutenção (*Reference Architecture / As-Is*)

Publicado como arquitetura de referência funcional (`v1.0 — Dezembro/2026`). Não há SLA de suporte individual; contribuições e issues de método são revisadas em lotes periódicos conforme agenda de projetos de engenharia. Consulte [`MAINTENANCE.md`](MAINTENANCE.md).

## Autoria e Posicionamento

Concebido por um **Engenheiro Civil, Industrial e Projetista Mecânico** aplicando método clássico de engenharia — memorial/oráculo independente, tolerância zero a erro silencioso e verificação determinística — para governar agentes de IA no desenvolvimento de ferramentas técnicas.

Licença: [MIT](LICENSE).
