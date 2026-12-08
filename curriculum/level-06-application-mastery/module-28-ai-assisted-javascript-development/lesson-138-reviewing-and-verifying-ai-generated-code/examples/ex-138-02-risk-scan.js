const generated = [
  "const query = \"SELECT * FROM users WHERE name = '\" + name + \"'\";",
  "el.innerHTML = comment.text;",
  "const apiKey = \"sk_live_1234567890\";",
  "const total = items.reduce((s, i) => s + i.price, 0);",
  "const result = eval(userFormula);"
];
const risks = [
  [/SELECT|INSERT|UPDATE|DELETE/i, /\+\s*\w+/, "string-built SQL"],
  [/innerHTML\s*=/, /./, "innerHTML with data"],
  [/(key|secret|token)\s*=\s*"/i, /./, "hard-coded secret"],
  [/\beval\(/, /./, "eval"]
];
generated.forEach((line, i) => {
  const found = risks.filter(([a, b]) => a.test(line) && b.test(line)).map((r) => r[2]);
  console.log("line " + (i + 1) + ":", found.length ? found.join(", ") : "ok");
});
