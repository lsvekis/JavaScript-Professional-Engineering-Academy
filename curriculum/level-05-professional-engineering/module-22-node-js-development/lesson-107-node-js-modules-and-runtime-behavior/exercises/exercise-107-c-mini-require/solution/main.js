function createRequire(sources) {
  const cache = {};
  function require(id) {
    if (cache[id]) return cache[id].exports;
    if (!(id in sources)) throw new Error("Cannot find module '" + id + "'");
    const module = { exports: {} };
    cache[id] = module;
    new Function("module", "exports", "require", sources[id])(module, module.exports, require);
    return module.exports;
  }
  return require;
}
const sources = {
  "./a.js": "exports.name = 'a'; const b = require('./b.js'); exports.sawB = b.name;",
  "./b.js": "const a = require('./a.js'); exports.name = 'b'; exports.sawA = a.name;"
};
const require = createRequire(sources);
const a = require("./a.js");
console.log(a.name, a.sawB, require("./b.js").sawA);
