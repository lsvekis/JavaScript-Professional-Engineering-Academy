function compare(a, b) {
  const x = a.split(".").map(Number), y = b.split(".").map(Number);
  for (let i = 0; i < 3; i++) if (x[i] !== y[i]) return x[i] - y[i];
  return 0;
}
const isVulnerable = (installed, { introduced, fixed }) => compare(installed, introduced) >= 0 && compare(installed, fixed) < 0;
const advisory = { introduced: "4.0.0", fixed: "4.17.21" };
for (const v of ["3.10.1", "4.0.0", "4.17.20", "4.17.21", "4.18.0"]) console.log(v, isVulnerable(v, advisory));
