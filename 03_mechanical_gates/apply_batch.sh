#!/usr/bin/env bash
# apply_batch.sh — Costura em Lote na Segunda Raia (Papel BAT)
# Uso: ./03_mechanical_gates/apply_batch.sh <branch-segunda-raia> <pasta-pacote-1> [pasta-pacote-2 ...]
set -euo pipefail

if [ "$#" -lt 2 ]; then
  echo "Uso: $0 <branch-segunda-raia> <pasta-pacote-1> [pasta-pacote-2 ...]" >&2
  exit 1
fi

LANE_BRANCH="$1"
shift

echo "[BAT] Criando/checkout na Segunda Raia: ${LANE_BRANCH}"
git checkout -b "${LANE_BRANCH}"

for PKG in "$@"; do
  PRE_REV="${PKG}/PRE_REVISAO.txt"
  PATCH="${PKG}/DIFF.patch"

  if [ ! -f "${PRE_REV}" ] || ! grep -q "PRE_REVISAO: VERDE" "${PRE_REV}"; then
    echo "[BAT][ERRO] Pacote '${PKG}' sem laudo PRE_REVISAO: VERDE. Abortando lote." >&2
    exit 2
  fi
  if [ ! -f "${PATCH}" ]; then
    echo "[BAT][ERRO] Pacote '${PKG}' sem DIFF.patch. Abortando lote." >&2
    exit 3
  fi

  echo "[BAT] Aplicando patch do pacote: ${PKG}"
  git apply --check "${PATCH}"
  git apply "${PATCH}"
  git add -A
  git commit -m "batch(${LANE_BRANCH}): apply $(basename "${PKG}")"
done

echo "[BAT] Lote costurado com sucesso na branch '${LANE_BRANCH}'. Execute a bateria completa contra o baseline."
