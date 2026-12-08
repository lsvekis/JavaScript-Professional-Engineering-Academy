function merge(base, ours, theirs) {
  const keys = [...new Set([...Object.keys(base), ...Object.keys(ours), ...Object.keys(theirs)])];
  const result = {}, conflicts = [];
  for (const k of keys) {
    const b = base[k], o = ours[k], t = theirs[k];
    let v;
    if (o === t) v = o;
    else if (o === b) v = t;
    else if (t === b) v = o;
    else { conflicts.push(k); v = b; }
    if (v !== undefined) result[k] = v;
  }
  return { result, conflicts: conflicts.sort() };
}
const base = { theme: "light", pageSize: 20, lang: "en" };
const ours = { theme: "dark", pageSize: 20, lang: "fr", beta: true };
const theirs = { theme: "light", pageSize: 50, lang: "de" };
console.log(merge(base, ours, theirs));
