const rows = new Map([[1, { id: 1, name: "Ada", plan: "basic" }]]);
const repo = { findById: (id) => { const r = rows.get(id); return r ? { ...r } : null; } };
const m = repo.findById(1);
m.plan = "pro";                 // changed, but never saved
console.log(repo.findById(1).plan);
