const pkg = { scripts: { tests: "node --test", start: "node src/index.js" } };
function npmTest(pkg) {
  return pkg.scripts.test ? "running: " + pkg.scripts.test : "Error: no test specified";
}
console.log(npmTest(pkg));
