// runScript(scripts, name) returns the list of shell commands npm would run, in order:
//  - pre<name>, then <name>, then post<name> (when they exist)
//  - inside any command, "npm run X" is replaced by X's own expanded commands (with its pre/post too)
//  - commands joined with " && " are separate steps
//  - a missing script throws Error('Missing script: "<name>"')
const scripts = { lint: "eslint .", pretest: "npm run lint", test: "node --test", build: "vite build", check: "npm test && npm run build" };
console.log(runScript(scripts, "check"));
