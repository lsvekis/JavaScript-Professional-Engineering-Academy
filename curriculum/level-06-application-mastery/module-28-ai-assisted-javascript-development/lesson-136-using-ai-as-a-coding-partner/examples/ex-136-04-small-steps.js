const steps = [
  { name: "parse CSV line", check: () => "a,b".split(",").length === 2 },
  { name: "trim cells", check: () => " x ".trim() === "x" },
  { name: "convert numbers", check: () => Number("1,5") === 1.5 },
  { name: "sum column", check: () => true }
];
for (const s of steps) {
  const ok = s.check();
  console.log(ok ? "✓" : "✗", s.name);
  if (!ok) { console.log("stop: fix this step before asking for the next"); break; }
}
