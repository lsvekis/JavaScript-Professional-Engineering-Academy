function compareBehaviour(oldFn, newFn, inputs) {
  const run = (fn, args) => { try { return fn(...args); } catch (e) { return { error: e.name }; } };
  const diffs = [];
  for (const input of inputs) {
    const before = run(oldFn, input), after = run(newFn, input);
    if (JSON.stringify(before) !== JSON.stringify(after)) diffs.push({ input, before, after });
  }
  return diffs;
}
const oldFormat = (n) => "$" + n.toFixed(2);
const newFormat = (n) => "$" + Number(n).toFixed(2);
console.log(compareBehaviour(oldFormat, newFormat, [[5], [0.5], ["7"], [null]]));
