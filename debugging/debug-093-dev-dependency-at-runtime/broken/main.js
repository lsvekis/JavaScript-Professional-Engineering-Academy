const pkg = {
  dependencies: { "chart-lib": "^3.2.1" },
  devDependencies: { "date-tools": "~2.30.0", "vitest": "^1.6.0" }
};
const importedByApp = ["chart-lib", "date-tools"];
const productionInstalls = { ...pkg.dependencies, ...pkg.devDependencies };
const missing = importedByApp.filter((name) => !(name in productionInstalls));
console.log("missing in production: " + (missing.join(", ") || "none"));
