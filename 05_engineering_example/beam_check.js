/**
 * beam_check.js — Verificação elástica simples de viga biapoiada sob carga uniforme.
 *
 * Módulo neutro de demonstração da arquitetura zero-vibe-ai-eng.
 * Unidades consistentes em SI:
 *   L (m), q (N/m), E (Pa), I (m^4), W (m^3), sigmaAdm (Pa), deflectionLimitRatio (adimensional, ex.: 300 para L/300).
 */

'use strict';

function assertPositiveFinite(name, value) {
  if (typeof value !== 'number' || !Number.isFinite(value) || value <= 0) {
    throw new RangeError(`Parâmetro físico inválido: ${name} deve ser número finito > 0 (recebido: ${value})`);
  }
}

function assertNonNegativeFinite(name, value) {
  if (typeof value !== 'number' || !Number.isFinite(value) || value < 0) {
    throw new RangeError(`Parâmetro físico inválido: ${name} deve ser número finito >= 0 (recebido: ${value})`);
  }
}

function checkSimplySupportedBeam(input) {
  if (!input || typeof input !== 'object') {
    throw new TypeError('Objeto de entrada obrigatório.');
  }

  const { L, q, E, I, W, sigmaAdm, deflectionLimitRatio = 300 } = input;

  assertPositiveFinite('L', L);
  assertNonNegativeFinite('q', q);
  assertPositiveFinite('E', E);
  assertPositiveFinite('I', I);
  assertPositiveFinite('W', W);
  assertPositiveFinite('sigmaAdm', sigmaAdm);
  assertPositiveFinite('deflectionLimitRatio', deflectionLimitRatio);

  const momentMax = (q * L * L) / 8;
  const stressMax = momentMax / W;
  const stressRatio = stressMax / sigmaAdm;

  const deflectionMax = (5 * q * Math.pow(L, 4)) / (384 * E * I);
  const deflectionLimit = L / deflectionLimitRatio;
  const deflectionRatio = deflectionMax / deflectionLimit;

  const elsOk = deflectionMax <= deflectionLimit;
  const eluOk = stressRatio <= 1.0;
  const approved = eluOk && elsOk;

  return {
    momentMax,
    stressMax,
    stressRatio,
    deflectionMax,
    deflectionLimit,
    deflectionRatio,
    eluOk,
    elsOk,
    approved,
  };
}

module.exports = { checkSimplySupportedBeam };
