const RULES = [
  { name: "innerHTML", re: /\.innerHTML\s*=(?!=)/ },
  { name: "outerHTML", re: /\.outerHTML\s*=(?!=)/ },
  { name: "insertAdjacentHTML", re: /insertAdjacentHTML\s*\(/ },
  { name: "document.write", re: /document\.write\s*\(/ },
  { name: "eval", re: /\beval\s*\(/ },
  { name: "new Function", re: /new\s+Function\s*\(/ },
  { name: "setTimeout", re: /setTimeout\(\s*["'`]/ }
];
function findSinks(source) {
  const hits = [];
  source.split("\n").forEach((line, i) => {
    if (line.trim().startsWith("//")) return;
    for (const rule of RULES) if (rule.re.test(line)) hits.push("line " + (i + 1) + ": " + rule.name);
  });
  return hits;
}
const code = [
  "const el = document.querySelector('#out');",
  "el.innerHTML = userInput;",
  "// el.innerHTML = old code",
  "el.textContent = userInput;",
  "setTimeout(\"update()\", 100);",
  "setTimeout(update, 100);",
  "list.insertAdjacentHTML('beforeend', row);"
].join("\n");
for (const hit of findSinks(code)) console.log(hit);
