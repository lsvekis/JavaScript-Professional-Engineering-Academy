function runScript(scripts, name) {
  if (!(name in scripts)) throw new Error('Missing script: "' + name + '"');
  const expand = (cmd) => cmd.split(" && ").flatMap((step) => {
    const m = /^npm (?:run )?([\w:-]+)$/.exec(step.trim());
    return m ? runScript(scripts, m[1]) : [step.trim()];
  });
  const out = [];
  for (const s of ["pre" + name, name, "post" + name]) if (s in scripts) out.push(...expand(scripts[s]));
  return out;
}
const scripts = { lint: "eslint .", pretest: "npm run lint", test: "node --test", build: "vite build", check: "npm test && npm run build" };
console.log(runScript(scripts, "check"));
