function findInFiles(files, word) {
  const re = new RegExp("\\b" + word + "\\b");
  const hits = [];
  for (const [name, text] of Object.entries(files)) {
    text.split("\n").forEach((line, i) => { if (re.test(line)) hits.push(name + ":" + (i + 1) + ": " + line.trim()); });
  }
  return hits;
}
const files = {
  "src/a.js": "let total = 0;\n  total += price;\nconst subtotal = 1;",
  "src/b.js": "export { total };"
};
for (const hit of findInFiles(files, "total")) console.log(hit);
