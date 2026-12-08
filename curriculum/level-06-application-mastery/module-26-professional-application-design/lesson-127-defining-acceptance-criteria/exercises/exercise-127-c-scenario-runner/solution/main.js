function runScenario(text, steps) {
  const world = {}, out = [];
  for (const raw of text.split("\n")) {
    const line = raw.trim();
    if (!line) continue;
    const body = line.replace(/^(Given|When|Then|And)\s+/, "");
    const step = steps.find((s) => s.re.test(body));
    if (!step) { out.push("? " + line + " (no step definition)"); break; }
    try { step.fn(world, ...body.match(step.re).slice(1)); out.push("✓ " + line); }
    catch (e) { out.push("✗ " + line + " -> " + e.message); break; }
  }
  return out;
}
const steps = [
  { re: /^a cart with (\d+) items? costing (\d+)$/, fn: (w, n, cost) => { w.cart = { items: Number(n), total: Number(cost) }; } },
  { re: /^I apply the code "(\w+)"$/, fn: (w, code) => { if (code === "SAVE10") w.cart.total -= 10; else throw new Error("Unknown code " + code); } },
  { re: /^the total is (\d+)$/, fn: (w, t) => academy.assert.equal(w.cart.total, Number(t)) }
];
const text = "Given a cart with 2 items costing 50\nWhen I apply the code \"SAVE10\"\nThen the total is 40\nAnd the total is 45";
for (const line of runScenario(text, steps)) console.log(line);
