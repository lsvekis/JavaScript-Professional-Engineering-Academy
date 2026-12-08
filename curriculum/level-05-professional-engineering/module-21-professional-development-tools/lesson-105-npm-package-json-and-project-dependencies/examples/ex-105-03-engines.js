function satisfiesMin(version, range) {
  const want = range.replace(">=", "").split(".").map(Number);
  const have = version.replace(/^v/, "").split(".").map(Number);
  for (let i = 0; i < 3; i++) { const a = have[i] || 0, b = want[i] || 0; if (a !== b) return a > b; }
  return true;
}
const engines = { node: ">=20.11" };
for (const v of ["v18.19.0", "v20.11.0", "v20.9.0", "v22.3.1"]) console.log(v.padEnd(9) + (satisfiesMin(v, engines.node) ? "supported" : "too old: install Node " + engines.node.slice(2) + " or newer"));
