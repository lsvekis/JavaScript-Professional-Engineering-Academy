const files = {
  "src/cart.js": "export function cartTotal(items) {\n  return items.reduce((s, i) => s + i.price, 0);\n}",
  "src/ui.js": "import { cartTotal } from './cart.js';\nshow(cartTotal(items));",
  "src/report.js": "const cartTotalLabel = 'Total';"
};
function find(files, re) {
  const hits = [];
  for (const [name, text] of Object.entries(files)) text.split("\n").forEach((line, i) => { if (re.test(line)) hits.push(name + ":" + (i + 1)); });
  return hits;
}
console.log("plain search:", find(files, /cartTotal/));
console.log("whole word:  ", find(files, /\bcartTotal\b/));
const renamed = Object.fromEntries(Object.entries(files).map(([n, t]) => [n, t.replace(/\bcartTotal\b/g, "orderTotal")]));
console.log(renamed["src/ui.js"].split("\n")[1], "|", renamed["src/report.js"]);
