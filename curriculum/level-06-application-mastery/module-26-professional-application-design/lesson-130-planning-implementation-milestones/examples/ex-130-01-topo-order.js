const tasks = { schema: [], repo: ["schema"], api: ["repo", "auth"], auth: ["schema"], ui: ["api"], deploy: ["ui", "ci"], ci: [] };
function order(tasks) {
  const done = new Set(), out = [];
  const visit = (t) => { if (done.has(t)) return; tasks[t].forEach(visit); done.add(t); out.push(t); };
  Object.keys(tasks).forEach(visit);
  return out;
}
console.log(order(tasks).join(" -> "));
