// createRunner(requirements) where requirements = ["R1", "R2", ...].
//   test(name, reqIds, fn): registers a test that covers those requirement ids
//   run(): runs every test (fn throws to fail) and returns lines:
//     "✓ <name>" or "✗ <name>: <message>" for each test in order,
//     "<passed> passed, <failed> failed",
//     "untested: <ids with no tests joined ', ' or 'none'>",
//     "failing requirements: <ids covered by a failing test, in requirement order, or 'none'>"
const runner = createRunner(["R1", "R2", "R3", "R4"]);
const total = (items) => items.reduce((s, i) => s + i.price * i.qty, 0);
runner.test("totals two items", ["R1"], () => { if (total([{ price: 2, qty: 3 }, { price: 1, qty: 1 }]) !== 7) throw new Error("wrong total"); });
runner.test("empty cart is 0", ["R1", "R2"], () => { if (total([]) !== 0) throw new Error("not 0"); });
runner.test("rejects negative qty", ["R3"], () => { if (total([{ price: 5, qty: -1 }]) >= 0) throw new Error("negative qty accepted"); else throw new Error("negative total"); });
console.log(runner.run().join("\n"));
