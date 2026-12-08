const gitignore = [".env", "node_modules/"];
const isIgnored = (path) => gitignore.some((pattern) => pattern.endsWith("/") ? path.split("/").includes(pattern.slice(0, -1)) : path.split("/").at(-1) === pattern);
for (const p of ["config/.env", "src/app.js"]) console.log(p + " " + (isIgnored(p) ? "ignored" : "published"));
