function moduleSystem(file, pkg) {
  if (file.endsWith(".mjs")) return "ES module";
  if (file.endsWith(".cjs")) return "CommonJS";
  if (file.endsWith(".js")) return pkg.type === "module" ? "ES module" : "CommonJS";
  return "not a module";
}
console.log("app.js  ", moduleSystem("app.js", {}));
console.log("app.js  ", moduleSystem("app.js", { type: "module" }));
console.log("tool.cjs", moduleSystem("tool.cjs", { type: "module" }));
console.log("lib.mjs ", moduleSystem("lib.mjs", {}));
