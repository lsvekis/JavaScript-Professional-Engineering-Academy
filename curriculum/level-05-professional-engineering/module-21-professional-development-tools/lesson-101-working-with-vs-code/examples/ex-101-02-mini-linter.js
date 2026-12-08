const source = `let total = 0
if (total == "0") console.log("empty")
var unused = 5
console.log(total)`;
const rules = [
  { id: "eqeqeq", test: (line) => /[^=!]==[^=]/.test(line), message: "Use === instead of ==" },
  { id: "no-var", test: (line) => /\bvar\s/.test(line), message: "Use let or const instead of var" },
  { id: "semi", test: (line) => line.trim() && !/[;{}]$/.test(line.trim()), message: "Missing semicolon" }
];
source.split("\n").forEach((line, i) => {
  for (const rule of rules) if (rule.test(line)) console.log(`line ${i + 1}  ${rule.id.padEnd(7)} ${rule.message}`);
});
