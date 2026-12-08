const sources = { "./cart.js": "module.exports = { createCart() { const items = []; return { add: (x) => items.push(x), count: () => items.length }; } };" };
const cache = {};
function require(id) {
  if (cache[id]) return cache[id].exports;
  const module = { exports: {} }; cache[id] = module;
  new Function("module", "exports", sources[id])(module, module.exports);
  return module.exports;
}
const { createCart } = require("./cart.js");
const aliceCart = createCart();
const bobCart = createCart();
aliceCart.add("book");
console.log("bob has", bobCart.count());
