function createRunner(requirements) {
  const tests = [];
  return {
    test(name, reqIds, fn) { tests.push({ name, reqIds, fn }); },
    run() {
      const lines = [], covered = new Set(), failing = new Set();
      let passed = 0, failed = 0;
      for (const t of tests) {
        t.reqIds.forEach((r) => covered.add(r));
        try { t.fn(); passed++; lines.push("✓ " + t.name); }
        catch (e) { failed++; lines.push("✗ " + t.name + ": " + e.message); t.reqIds.forEach((r) => failing.add(r)); }
      }
      const untested = requirements.filter((r) => !covered.has(r));
      const bad = requirements.filter((r) => failing.has(r));
      lines.push(passed + " passed, " + failed + " failed", "untested: " + (untested.join(", ") || "none"), "failing requirements: " + (bad.join(", ") || "none"));
      return lines;
    }
  };
}
const runner = createRunner(["R1", "R2", "R3", "R4"]);
const total = (items) => items.reduce((s, i) => s + i.price * i.qty, 0);
runner.test("totals two items", ["R1"], () => { if (total([{ price: 2, qty: 3 }, { price: 1, qty: 1 }]) !== 7) throw new Error("wrong total"); });
runner.test("empty cart is 0", ["R1", "R2"], () => { if (total([]) !== 0) throw new Error("not 0"); });
runner.test("rejects negative qty", ["R3"], () => { if (total([{ price: 5, qty: -1 }]) >= 0) throw new Error("negative qty accepted"); else throw new Error("negative total"); });
console.log(runner.run().join("\n"));
