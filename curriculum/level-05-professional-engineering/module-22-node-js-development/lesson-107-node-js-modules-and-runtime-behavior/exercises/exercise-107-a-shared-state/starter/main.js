const sources = { "./cart.js": "const items = []; module.exports = { add: (x) => items.push(x), count: () => items.length };" };
const cache = {};
function require(id) {
  if (cache[id]) return cache[id].exports;
  const module = { exports: {} }; cache[id] = module;
  new Function("module", "exports", sources[id])(module, module.exports);
  return module.exports;
}
const aliceCart = require("./cart.js");
const bobCart = require("./cart.js");
aliceCart.add("book");
console.log("bob has", bobCart.count());
