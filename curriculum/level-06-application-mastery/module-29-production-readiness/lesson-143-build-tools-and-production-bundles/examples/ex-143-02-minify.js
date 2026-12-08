const source = `
// Calculate the order total
function orderTotal(items) {
  /* sum prices */
  let total = 0;
  for (const item of items) {
    total += item.price * item.qty;   // line total
  }
  return total;
}`;
const minified = source
  .replace(/\/\*[\s\S]*?\*\//g, "")
  .replace(/\/\/.*$/gm, "")
  .replace(/\s+/g, " ")
  .replace(/\s*([{}();=+*,])\s*/g, "$1")
  .trim();
console.log(minified);
console.log(source.length, "->", minified.length, "characters");
const orderTotal = new Function(minified + " return orderTotal;")();
console.log("still works:", orderTotal([{ price: 5, qty: 2 }, { price: 3, qty: 1 }]));
