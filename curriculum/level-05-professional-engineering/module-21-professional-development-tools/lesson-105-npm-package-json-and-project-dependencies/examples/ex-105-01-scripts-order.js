const scripts = { pretest: "eslint .", test: "node --test", posttest: "echo done", build: "vite build", prebuild: "rm -rf dist" };
function plan(name) {
  if (!scripts[name]) throw new Error("Missing script: \"" + name + "\"");
  return ["pre" + name, name, "post" + name].filter((s) => s in scripts).map((s) => s + ": " + scripts[s]);
}
console.log(plan("test"));
console.log(plan("build"));
try { plan("deploy"); } catch (e) { console.log("npm error " + e.message); }
