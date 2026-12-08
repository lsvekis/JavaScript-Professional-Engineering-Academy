function kind(s) {
  if (s.startsWith("node:")) return "builtin";
  if (s.startsWith("./") || s.startsWith("../")) return "relative";
  if (s.startsWith("/")) return "absolute";
  return "package";
}
for (const s of ["node:fs", "./util.js", "../lib/db.js", "/srv/app.js", "express", "@acme/ui"]) console.log(s.padEnd(13), kind(s));
