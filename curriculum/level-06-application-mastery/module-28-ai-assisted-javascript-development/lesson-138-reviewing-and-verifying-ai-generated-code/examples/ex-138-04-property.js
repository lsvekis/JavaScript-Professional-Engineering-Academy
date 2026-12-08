function seeded(seed) { return () => (seed = (seed * 16807) % 2147483647) / 2147483647; }
const rand = seeded(42);
const randomList = () => Array.from({ length: Math.floor(rand() * 8) }, () => Math.floor(rand() * 200) - 100);
const generatedSort = (a) => [...a].sort();                       // suggested by an assistant
let failures = 0, example = null;
for (let i = 0; i < 200; i++) {
  const input = randomList(), out = generatedSort(input);
  const ordered = out.every((x, j) => j === 0 || out[j - 1] <= x);
  if (!ordered) { failures++; example ??= input; }
}
console.log("failures:", failures > 0 ? "some" : "none");
console.log("first failing input has", example.length, "values");
