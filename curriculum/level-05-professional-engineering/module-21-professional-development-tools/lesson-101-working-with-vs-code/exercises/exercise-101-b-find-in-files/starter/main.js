// findInFiles(files, word) returns lines like "src/a.js:2: total += price" for every line
// containing word as a WHOLE word (not part of a longer name). Trim the line text.
const files = {
  "src/a.js": "let total = 0;\n  total += price;\nconst subtotal = 1;",
  "src/b.js": "export { total };"
};
for (const hit of findInFiles(files, "total")) console.log(hit);
