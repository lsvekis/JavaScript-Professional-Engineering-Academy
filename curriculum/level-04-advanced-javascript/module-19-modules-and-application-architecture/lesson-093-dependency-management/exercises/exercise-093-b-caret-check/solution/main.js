const parse = (v) => v.split(".").map(Number);
const compare = (a, b) => a[0] - b[0] || a[1] - b[1] || a[2] - b[2];
function satisfies(version, range) {
  const v = parse(version);
  const kind = range[0];
  if (kind !== "^" && kind !== "~") return compare(v, parse(range)) === 0;
  const base = parse(range.slice(1));
  if (compare(v, base) < 0) return false;
  if (kind === "~") return v[0] === base[0] && v[1] === base[1];
  return base[0] > 0 ? v[0] === base[0] : v[0] === 0 && v[1] === base[1];
}
console.log(["2.4.0", "2.9.9", "3.0.0", "2.3.9"].map((v) => satisfies(v, "^2.4.0")));
console.log(["2.4.7", "2.5.0"].map((v) => satisfies(v, "~2.4.1")));
console.log(satisfies("0.3.5", "^0.3.1"), satisfies("0.4.0", "^0.3.1"), satisfies("1.0.0", "1.0.0"));
