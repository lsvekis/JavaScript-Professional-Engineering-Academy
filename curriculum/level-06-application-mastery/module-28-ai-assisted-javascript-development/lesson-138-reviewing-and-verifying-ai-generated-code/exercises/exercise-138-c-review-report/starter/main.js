// verify({ source, fn, reference, inputs, tests }) returns { verdict, notes }:
//   tests: array of [input, expected]; each failing test adds note "test failed: <json input>"
//     (a test that throws counts as failing)
//   inputs: each input where fn(input) and reference(input) give different JSON adds "differs from reference: <json input>"
//   source: each risky pattern found adds "risk: <name>" using these rules, in this order:
//     /\beval\(/ -> "eval", /innerHTML\s*=/ -> "innerHTML", /new Function\(/ -> "new Function"
//   verdict is "accept" with no notes, "reject" if any note starts with "risk:", otherwise "revise".
const source = "const clamp = (n, lo, hi) => Math.max(lo, Math.min(n, hi));";
const clamp = ([n, lo, hi]) => Math.max(lo, Math.min(n, hi));
const reference = ([n, lo, hi]) => (n < lo ? lo : n > hi ? hi : n);
console.log(verify({ source, fn: clamp, reference, inputs: [[5, 0, 10], [-1, 0, 10], [99, 0, 10], [15, 10, 0]], tests: [[[5, 0, 10], 5], [[-3, 0, 10], 0]] }));
console.log(verify({ source: "el.innerHTML = x", fn: (x) => x, reference: (x) => x, inputs: [1], tests: [] }));
