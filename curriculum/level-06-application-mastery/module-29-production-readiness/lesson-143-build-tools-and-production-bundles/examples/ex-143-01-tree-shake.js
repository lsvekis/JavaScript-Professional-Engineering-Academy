const modules = {
  "money.js": { exports: { format: 120, parse: 200, convert: 900 } },
  "dates.js": { exports: { today: 80, addDays: 150, holidays: 4000 } }
};
const usedImports = [["money.js", "format"], ["dates.js", "today"], ["dates.js", "addDays"]];
let before = 0, after = 0;
for (const [file, m] of Object.entries(modules)) {
  for (const [name, bytes] of Object.entries(m.exports)) {
    before += bytes;
    const used = usedImports.some(([f, n]) => f === file && n === name);
    if (used) after += bytes; else console.log("removed", file + "#" + name, bytes + " B");
  }
}
console.log("bundle:", before, "B ->", after, "B");
