function status(head, index, work) {
  const names = [...new Set([...Object.keys(head), ...Object.keys(index), ...Object.keys(work)])].sort();
  const out = [];
  for (const f of names) {
    if (f in index && !(f in head)) out.push("new file:   " + f);
    else if (f in index && index[f] !== head[f]) out.push("staged:     " + f);
    if (f in index && f in work && work[f] !== index[f]) out.push("modified:   " + f);
    if (f in index && !(f in work)) out.push("deleted:    " + f);
    if (f in work && !(f in index)) out.push("untracked:  " + f);
  }
  return out;
}
const head = { "a.js": "1", "b.js": "2", "c.js": "3" };
const index = { "a.js": "1", "b.js": "2b", "c.js": "3", "d.js": "4" };
const work = { "a.js": "1x", "b.js": "2b", "d.js": "4", "e.js": "5" };
status(head, index, work).forEach((l) => console.log(l));
