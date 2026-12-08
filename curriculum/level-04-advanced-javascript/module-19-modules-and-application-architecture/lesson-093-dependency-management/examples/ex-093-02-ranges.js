const parse = (v) => v.split(".").map(Number);
const compare = (a, b) => { for (let i = 0; i < 3; i++) if (a[i] !== b[i]) return a[i] - b[i]; return 0; };
function satisfies(version, range) {
  const v = parse(version);
  if (/^\d/.test(range)) return compare(v, parse(range)) === 0;
  const base = parse(range.slice(1));
  if (compare(v, base) < 0) return false;
  if (range[0] === "~") return v[0] === base[0] && v[1] === base[1];
  if (range[0] === "^") return base[0] > 0 ? v[0] === base[0] : v[0] === 0 && v[1] === base[1];
  return false;
}
const versions = ["3.2.0", "3.2.1", "3.2.9", "3.9.0", "4.0.0"];
for (const range of ["^3.2.1", "~3.2.1", "3.2.1"]) console.log(range.padEnd(7) + versions.filter((v) => satisfies(v, range)).join(", "));
console.log("^0.4.2 accepts 0.5.0?", satisfies("0.5.0", "^0.4.2"));
