/**
 * TESTE.js — Suíte independente contra o Oráculo congelado (CALC) para D001.
 * Sem dependências externas (Node.js puro).
 */

'use strict';

const assert = require('node:assert/strict');
const { checkSimplySupportedBeam } = require('../beam_check');

function approxEqual(actual, expected, tol = 1e-9) {
  assert.ok(
    Math.abs(actual - expected) <= tol,
    `Esperado ${expected} (±${tol}), obtido ${actual}`
  );
}

let passed = 0;
function test(name, fn) {
  fn();
  passed += 1;
}

// Caso 1: Viga nominal segura (valores conferidos analiticamente pelo Oráculo CALC)
// L = 6 m, q = 10 kN/m (10000 N/m) => M = q*L^2/8 = 45000 N.m
// W = 4.5e-4 m^3 => sigma = 100 MPa (1e8 Pa), sigmaAdm = 150 MPa => ratio = 2/3
// E = 200 GPa (2e11 Pa), I = 9e-5 m^4 => delta = 5*10000*6^4 / (384*2e11*9e-5) = 0.009375 m
// Limite L/300 = 0.02 m => aprovado em ELU e ELS.
test('C01: nominal seguro bate com gabarito analítico', () => {
  const res = checkSimplySupportedBeam({
    L: 6,
    q: 10000,
    E: 2e11,
    I: 9e-5,
    W: 4.5e-4,
    sigmaAdm: 1.5e8,
    deflectionLimitRatio: 300,
  });
  approxEqual(res.momentMax, 45000, 1e-6);
  approxEqual(res.stressMax, 1e8, 1e-3);
  approxEqual(res.deflectionMax, 0.009375, 1e-12);
  assert.equal(res.eluOk, true);
  assert.equal(res.elsOk, true);
  assert.equal(res.approved, true);
});

// Caso 2: Fronteira exata ELS (delta === L/300) — mata mutante `<=` -> `<` em elsOk
test('C02: fronteira exata ELS (flecha igual ao limite)', () => {
  const L = 6;
  const E = 2e11;
  const I = 9e-5;
  const limit = L / 300; // 0.02 m
  const qExact = (limit * 384 * E * I) / (5 * Math.pow(L, 4));
  const res = checkSimplySupportedBeam({
    L,
    q: qExact,
    E,
    I,
    W: 1e-2, // folga ampla em ELU
    sigmaAdm: 2.5e8,
    deflectionLimitRatio: 300,
  });
  assert.equal(res.elsOk, true);
  assert.equal(res.approved, true);
});

// Caso 3: Fronteira exata ELU (sigma === sigmaAdm) — mata mutante `<=` -> `<` em eluOk
test('C03: fronteira exata ELU (tensão igual à admissível)', () => {
  const res = checkSimplySupportedBeam({
    L: 4,
    q: 8000, // M = 8000*16/8 = 16000 N.m
    E: 2e11,
    I: 1e-3, // folga ampla em ELS
    W: 1e-4, // sigma = 160 MPa
    sigmaAdm: 1.6e8, // exatamente 160 MPa -> stressRatio === 1.0
    deflectionLimitRatio: 300,
  });
  assert.equal(res.stressRatio, 1.0);
  assert.equal(res.eluOk, true);
  assert.equal(res.approved, true);
});

// Caso 4: ELU passa mas ELS reprova — mata mutante `&&` -> `||` em approved
test('C04: ELU aprovado + ELS reprovado deve reprovar globalmente', () => {
  const res = checkSimplySupportedBeam({
    L: 6,
    q: 30000,
    E: 2e11,
    I: 5e-5, // muito flexível -> flecha excede L/300
    W: 1e-2, // tensão baixa -> ELU passa
    sigmaAdm: 2.5e8,
    deflectionLimitRatio: 300,
  });
  assert.equal(res.eluOk, true);
  assert.equal(res.elsOk, false);
  assert.equal(res.approved, false);
});

// Caso 5: ELU reprova mas ELS passa — reforça morte de `&&` -> `||`
test('C05: ELU reprovado + ELS aprovado deve reprovar globalmente', () => {
  const res = checkSimplySupportedBeam({
    L: 4,
    q: 10000, // M = 20000 N.m
    E: 2e11,
    I: 1e-3, // rígida -> ELS passa
    W: 1e-4, // sigma = 200 MPa > 160 MPa -> ELU reprova
    sigmaAdm: 1.6e8,
    deflectionLimitRatio: 300,
  });
  assert.equal(res.eluOk, false);
  assert.equal(res.elsOk, true);
  assert.equal(res.approved, false);
});

// Caso 6: Proteção contra erro silencioso em entrada fisicamente impossível
test('C06: vão <= 0 ou NaN deve lançar RangeError explícito', () => {
  assert.throws(
    () =>
      checkSimplySupportedBeam({
        L: 0,
        q: 1000,
        E: 2e11,
        I: 9e-5,
        W: 4.5e-4,
        sigmaAdm: 1.5e8,
      }),
    RangeError
  );
  assert.throws(
    () =>
      checkSimplySupportedBeam({
        L: 6,
        q: Number.NaN,
        E: 2e11,
        I: 9e-5,
        W: 4.5e-4,
        sigmaAdm: 1.5e8,
      }),
    RangeError
  );
});

console.log(`PASS (${passed}/6)`);
