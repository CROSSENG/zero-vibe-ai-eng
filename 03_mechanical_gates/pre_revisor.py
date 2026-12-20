#!/usr/bin/env python3
"""
pre_revisor.py — Portão Mecânico Genérico + Mutação Adversária de Fronteira.

Valida um pacote atômico (TAREFA, DIFF, TESTE, PROVA) contra um módulo alvo:
  1. Contrato de artefatos obrigatórios no pacote.
  2. Isolamento de território e proteção contra edição de portões/testes legados.
  3. Execução determinística da suíte de testes contra o Oráculo congelado.
  4. Mutação adversária automática de operadores de fronteira nas linhas adicionadas
     do DIFF (<= <-> <, >= <-> >, === <-> !==, && <-> ||).

Uso:
  python3 03_mechanical_gates/pre_revisor.py \
    --package 05_engineering_example/sample_package_D001 \
    --source 05_engineering_example/beam_check.js
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

REQUIRED_FILES = ("TAREFA.md", "DIFF.patch", "TESTE.js", "PROVA.md")
PROTECTED_PREFIXES = ("03_mechanical_gates/",)

MUTATION_RULES: list[tuple[str, str, str]] = [
    ("<=", "<", "fronteira inclusiva `<=` -> `<`"),
    (">=", ">", "fronteira inclusiva `>=` -> `>`"),
    ("===", "!==", "igualdade estrita `===` -> `!==`"),
    ("&&", "||", "conjunção lógica `&&` -> `||`"),
]


def parse_authorized_files(tarefa_text: str) -> set[str]:
    match = re.search(r"Território Autorizado:\s*`([^`]+)`", tarefa_text)
    if not match:
        return set()
    return {item.strip() for item in match.group(1).split(",") if item.strip()}


def parse_diff(diff_text: str) -> tuple[set[str], list[str]]:
    touched_files: set[str] = set()
    added_lines: list[str] = []
    for raw_line in diff_text.splitlines():
        if raw_line.startswith("+++ b/"):
            touched_files.add(raw_line[6:].strip())
        elif raw_line.startswith("+") and not raw_line.startswith("+++"):
            added_lines.append(raw_line[1:])
    return touched_files, added_lines


def run_test_suite(test_file: Path, repo_root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["node", str(test_file)],
        cwd=str(repo_root),
        capture_output=True,
        text=True,
        timeout=20,
    )


def build_mutants(source_lines: list[str], added_lines: list[str]) -> list[tuple[int, str, str, str]]:
    added_stripped = {line.strip() for line in added_lines if line.strip()}
    mutants: list[tuple[int, str, str, str]] = []
    for idx, line in enumerate(source_lines):
        stripped = line.strip()
        if stripped not in added_stripped or stripped.startswith("//") or stripped.startswith("*"):
            continue
        for op_from, op_to, desc in MUTATION_RULES:
            if op_from in line:
                mutated = line.replace(op_from, op_to, 1)
                mutants.append((idx, mutated, f"`{op_from}` -> `{op_to}`", desc))
    return mutants


def main() -> int:
    parser = argparse.ArgumentParser(description="Portão mecânico zero-vibe-ai-eng")
    parser.add_argument("--package", required=True, help="Diretório do pacote atômico")
    parser.add_argument("--source", required=True, help="Arquivo fonte alvo validado pelo pacote")
    parser.add_argument("--write-report", action="store_true", help="Grava PRE_REVISAO.txt no pacote")
    args = parser.parse_args()

    repo_root = Path.cwd()
    pkg_dir = (repo_root / args.package).resolve()
    src_file = (repo_root / args.source).resolve()

    report_lines: list[str] = []

    def log(msg: str) -> None:
        print(msg)
        report_lines.append(msg)

    log(f"[PRE_REVISOR] Pacote: {pkg_dir.name} | Alvo: {args.source}")

    # CHECK 1/4 — Contrato de artefatos
    missing = [name for name in REQUIRED_FILES if not (pkg_dir / name).is_file()]
    if missing:
        log(f"[CHECK 1/4] Contrato de artefatos ................................. FALHA (faltando: {', '.join(missing)})")
        log("[LAUDO] PRE_REVISAO: VERMELHO")
        return 1
    log("[CHECK 1/4] Contrato de artefatos (TAREFA, DIFF, TESTE, PROVA) ....... OK")

    # CHECK 2/4 — Isolamento de território e proteção de portões/testes legados
    tarefa_text = (pkg_dir / "TAREFA.md").read_text(encoding="utf-8")
    diff_text = (pkg_dir / "DIFF.patch").read_text(encoding="utf-8")
    authorized = parse_authorized_files(tarefa_text)
    touched, added_lines = parse_diff(diff_text)

    violations: list[str] = []
    for path in sorted(touched):
        if any(path.startswith(prefix) for prefix in PROTECTED_PREFIXES):
            violations.append(f"tentativa de editar portão protegido: {path}")
        if authorized and path not in authorized:
            violations.append(f"fora do território autorizado: {path}")
        if "legacy" in path.lower() and "test" in path.lower():
            violations.append(f"edição proibida em teste legado: {path}")

    if violations or not touched:
        detail = "; ".join(violations) if violations else "DIFF.patch sem arquivos alvo"
        log(f"[CHECK 2/4] Isolamento de território ............................... FALHA ({detail})")
        log("[LAUDO] PRE_REVISAO: VERMELHO")
        return 1
    log("[CHECK 2/4] Isolamento de território e proteção de testes legados .... OK")

    # CHECK 3/4 — Execução da suíte contra o Oráculo congelado
    test_file = pkg_dir / "TESTE.js"
    base_run = run_test_suite(test_file, repo_root)
    if base_run.returncode != 0:
        log("[CHECK 3/4] Execução da suíte contra Oráculo congelado (CALC) ........ FALHA")
        log(base_run.stderr.strip() or base_run.stdout.strip())
        log("[LAUDO] PRE_REVISAO: VERMELHO")
        return 1
    pass_summary = base_run.stdout.strip().splitlines()[-1] if base_run.stdout.strip() else "PASS"
    log(f"[CHECK 3/4] Execução da suíte contra Oráculo congelado (CALC) ........ {pass_summary}")

    # CHECK 4/4 — Mutação adversária de fronteira nas linhas adicionadas
    original_content = src_file.read_text(encoding="utf-8")
    source_lines = original_content.splitlines(keepends=True)
    mutants = build_mutants(source_lines, added_lines)

    if not mutants:
        log("[CHECK 4/4] Mutação adversária de fronteira .......................... FALHA (nenhum operador de fronteira encontrado)")
        log("[LAUDO] PRE_REVISAO: VERMELHO")
        return 1

    log("[CHECK 4/4] Mutação adversária de fronteira nas linhas adicionadas:")
    killed = 0
    survived = 0
    try:
        for num, (line_idx, mutated_line, op_label, _desc) in enumerate(mutants, start=1):
            mutated_lines = list(source_lines)
            mutated_lines[line_idx] = mutated_line
            src_file.write_text("".join(mutated_lines), encoding="utf-8")
            mut_run = run_test_suite(test_file, repo_root)
            if mut_run.returncode != 0:
                killed += 1
                status = "KILLED"
            else:
                survived += 1
                status = "SURVIVED"
            log(f"  - M{num:02d} (linha {line_idx + 1}: {op_label}) ................................. {status}")
    finally:
        src_file.write_text(original_content, encoding="utf-8")

    total = killed + survived
    if survived == 0:
        log(f"[LAUDO] PRE_REVISAO: VERDE ({killed}/{total} mutantes mortos — liberado para Juiz Cego REV)")
        exit_code = 0
    else:
        log(f"[LAUDO] PRE_REVISAO: VERMELHO ({survived}/{total} mutantes sobreviveram — bloqueado)")
        exit_code = 1

    if args.write_report:
        (pkg_dir / "PRE_REVISAO.txt").write_text("\n".join(report_lines) + "\n", encoding="utf-8")

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
