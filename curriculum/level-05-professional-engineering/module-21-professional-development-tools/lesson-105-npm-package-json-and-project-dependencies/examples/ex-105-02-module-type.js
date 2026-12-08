function moduleKind(file, pkgType) {
  if (file.endsWith(".mjs")) return "ES module";
  if (file.endsWith(".cjs")) return "CommonJS";
  if (file.endsWith(".js")) return pkgType === "module" ? "ES module" : "CommonJS";
  return "not JavaScript";
}
for (const [file, type] of [["index.js", "module"], ["index.js", undefined], ["config.cjs", "module"], ["tool.mjs", undefined]]) {
  console.log(file.padEnd(11) + ("type=" + (type || "(none)")).padEnd(13) + moduleKind(file, type));
}
