import assert from 'node:assert/strict';

// Design only: all candidate rules have true recall 0.90;
// independent blocks, exact duplicates within each block.
const N = [8, 16, 32, 64], M = [1, 8, 32, 128];
const results = [];
for (const n of N) {
  const hit = 9n ** BigInt(n);
  const base = 10n ** BigInt(n);
  const fixedPass = Number(hit) / Number(base);
  for (const blocks of M) {
    const trials = BigInt(blocks);
    const denominator = base ** trials;
    const numerator = denominator - (base - hit) ** trials;
    // Integer division to 14 decimal places is conservative (rounds down).
    const scale = 100000000000000n;
    const anyPass = Number(numerator * scale / denominator) / Number(scale);
    // Independent recursion: union after one more independently generated block.
    let union = 0;
    for (let j=0; j<blocks; j++) union += (1-union)*fixedPass;
    assert.ok(Math.abs(anyPass-union)<2e-14);
    results.push({n, blocks, fixedPass, anyPass, freshPass: fixedPass});
  }
}
console.log(JSON.stringify(results,null,2));
