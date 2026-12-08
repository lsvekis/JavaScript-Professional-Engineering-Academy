// Generated: "fast" unique that keeps the first occurrence
const uniqueFast = (a) => a.filter((x, i) => a.indexOf(x) === i || x !== x);
const uniqueReference = (a) => [...new Set(a)];
const inputs = [[1, 2, 2, 3], [], ["a", "A", "a"], [NaN, NaN], [0, -0], [1, "1"]];
for (const input of inputs) {
  const a = uniqueFast(input), b = uniqueReference(input);
  const same = a.length === b.length && a.every((x, i) => Object.is(x, b[i]) || (x === 0 && b[i] === 0));
  if (!same) console.log("differs for", input, ":", a, "vs", b);
}
console.log("checked", inputs.length, "inputs");
