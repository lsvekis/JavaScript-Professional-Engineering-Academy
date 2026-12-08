// kind(specifier) returns:
//   "builtin"  for node:fs, node:path ... (starts with "node:")
//   "relative" for ./x.js and ../x.js
//   "absolute" for /x.js
//   "package"  for anything else (looked up in node_modules), e.g. "lodash" or "@scope/pkg"
for (const s of ["node:fs", "./util.js", "../lib/db.js", "/srv/app.js", "express", "@acme/ui"]) console.log(s.padEnd(13), kind(s));
