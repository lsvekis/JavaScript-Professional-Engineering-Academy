const rank = { logic: 0, state: 1, api: 1, ui: 2, main: 3 };
const imports = {
  "ui/cart-view.js": ["logic/cart.js", "state/store.js"],
  "state/store.js": ["logic/cart.js"],
  "logic/cart.js": ["ui/format.js"],
  "main.js": ["ui/cart-view.js", "api/products.js"]
};
const layerOf = (file) => file.includes("/") ? file.split("/")[0] : file.replace(".js", "");
for (const [file, deps] of Object.entries(imports)) {
  for (const dep of deps) {
    if (rank[layerOf(dep)] > rank[layerOf(file)]) console.log("wrong direction: " + file + " -> " + dep);
  }
}
console.log("checked " + Object.keys(imports).length + " files");
