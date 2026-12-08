// createRequire(sources) returns a require(id) function that:
//  - throws Error("Cannot find module '<id>'") if the id is not in sources
//  - runs each module once with (module, exports, require) and caches module.exports
//  - puts the module in the cache BEFORE running it (so circular requires get the partial exports)
const sources = {
  "./a.js": "exports.name = 'a'; const b = require('./b.js'); exports.sawB = b.name;",
  "./b.js": "const a = require('./a.js'); exports.name = 'b'; exports.sawA = a.name;"
};
const require = createRequire(sources);
const a = require("./a.js");
console.log(a.name, a.sawB, require("./b.js").sawA);
