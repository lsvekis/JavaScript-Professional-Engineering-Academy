const patterns = ["node_modules/", ".env", "*.log", "dist/", "!important.log"];
function ignored(path) {
  let result = false;
  for (const p of patterns) {
    const negate = p.startsWith("!");
    const pat = negate ? p.slice(1) : p;
    const re = pat.endsWith("/") ? new RegExp("(^|/)" + pat.slice(0, -1) + "(/|$)") : new RegExp("(^|/)" + pat.replace(/\./g, "\\.").replace(/\*/g, "[^/]*") + "$");
    if (re.test(path)) result = !negate;
  }
  return result;
}
for (const p of ["src/app.js", "node_modules/lodash/index.js", ".env", "logs/error.log", "important.log", "dist/app.min.js", ".env.example"]) {
  console.log((ignored(p) ? "ignored " : "tracked ") + p);
}
