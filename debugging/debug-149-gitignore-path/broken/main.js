const gitignore = [".env", "node_modules/"];
const isIgnored = (path) => gitignore.includes(path);
for (const p of ["config/.env", "src/app.js"]) console.log(p + " " + (isIgnored(p) ? "ignored" : "published"));
