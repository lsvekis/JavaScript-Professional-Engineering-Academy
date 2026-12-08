// merge(base, ours, theirs) merges three objects of settings (same keys or added keys):
//  - a key changed only on one side takes that side's value
//  - a key changed the same way on both sides takes that value
//  - a key changed differently on both sides is a conflict
//  - a key added on only one side is kept
// Return { result, conflicts } where conflicts lists the conflicting keys, sorted; conflicting keys keep the base value.
const base = { theme: "light", pageSize: 20, lang: "en" };
const ours = { theme: "dark", pageSize: 20, lang: "fr", beta: true };
const theirs = { theme: "light", pageSize: 50, lang: "de" };
console.log(merge(base, ours, theirs));
