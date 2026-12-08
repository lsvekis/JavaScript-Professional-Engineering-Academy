function merge3(base, ours, theirs) {
  const out = [];
  for (let i = 0; i < base.length; i++) {
    const b = base[i], o = ours[i], t = theirs[i];
    if (o === t) out.push(o);
    else if (o === b) out.push(t);
    else if (t === b) out.push(o);
    else out.push("<<<<<<< ours", o, "=======", t, ">>>>>>> theirs");
  }
  return out;
}
const base = ["const TAX = 0.13;", "const SHIPPING = 5;", "const CURRENCY = 'CAD';"];
const ours = ["const TAX = 0.15;", "const SHIPPING = 5;", "const CURRENCY = 'CAD';"];
const theirs = ["const TAX = 0.13;", "const SHIPPING = 7;", "const CURRENCY = 'USD';"];
merge3(base, ours, theirs).forEach((l) => console.log(l));
console.log("---");
merge3(base, ours, ["const TAX = 0.12;", ...base.slice(1)]).forEach((l) => console.log(l));
