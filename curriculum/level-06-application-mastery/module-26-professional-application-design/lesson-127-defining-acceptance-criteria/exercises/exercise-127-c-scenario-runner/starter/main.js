// runScenario(text, steps) runs each line "Given|When|Then|And <text>" by finding the first step definition
// whose regex matches the text, calling its fn with the captured groups and a shared world object.
// It returns an array of lines: "✓ <line>" for passing steps, "✗ <line> -> <error message>" for a failing step
// (and stops), or "? <line> (no step definition)" (and stops).
const steps = [
  { re: /^a cart with (\d+) items? costing (\d+)$/, fn: (w, n, cost) => { w.cart = { items: Number(n), total: Number(cost) }; } },
  { re: /^I apply the code "(\w+)"$/, fn: (w, code) => { if (code === "SAVE10") w.cart.total -= 10; else throw new Error("Unknown code " + code); } },
  { re: /^the total is (\d+)$/, fn: (w, t) => academy.assert.equal(w.cart.total, Number(t)) }
];
const text = "Given a cart with 2 items costing 50\nWhen I apply the code \"SAVE10\"\nThen the total is 40\nAnd the total is 45";
for (const line of runScenario(text, steps)) console.log(line);
