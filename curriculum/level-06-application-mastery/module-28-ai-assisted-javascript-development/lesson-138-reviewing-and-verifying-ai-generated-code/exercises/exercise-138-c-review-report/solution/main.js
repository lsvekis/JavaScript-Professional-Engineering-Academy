function verify({ source, fn, reference, inputs, tests }) {
  const notes = [];
  for (const [input, expected] of tests) {
    let ok;
    try { ok = JSON.stringify(fn(input)) === JSON.stringify(expected); } catch { ok = false; }
    if (!ok) notes.push("test failed: " + JSON.stringify(input));
  }
  for (const input of inputs) {
    if (JSON.stringify(fn(input)) !== JSON.stringify(reference(input))) notes.push("differs from reference: " + JSON.stringify(input));
  }
  for (const [re, name] of [[/\beval\(/, "eval"], [/innerHTML\s*=/, "innerHTML"], [/new Function\(/, "new Function"]]) {
    if (re.test(source)) notes.push("risk: " + name);
  }
  const verdict = notes.length === 0 ? "accept" : notes.some((n) => n.startsWith("risk:")) ? "reject" : "revise";
  return { verdict, notes };
}
const source = "const clamp = (n, lo, hi) => Math.max(lo, Math.min(n, hi));";
const clamp = ([n, lo, hi]) => Math.max(lo, Math.min(n, hi));
const reference = ([n, lo, hi]) => (n < lo ? lo : n > hi ? hi : n);
console.log(verify({ source, fn: clamp, reference, inputs: [[5, 0, 10], [-1, 0, 10], [99, 0, 10], [15, 10, 0]], tests: [[[5, 0, 10], 5], [[-3, 0, 10], 0]] }));
console.log(verify({ source: "el.innerHTML = x", fn: (x) => x, reference: (x) => x, inputs: [1], tests: [] }));
