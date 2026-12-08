function review(reqs, budgetDays) {
  const out = [];
  for (const r of reqs) for (const f of ["id", "text", "priority", "days"]) if (r[f] === undefined) { out.push((r.id || "?") + ": missing " + f); break; }
  const seen = new Set();
  for (const r of reqs) { if (seen.has(r.id)) out.push(r.id + ": duplicate id"); seen.add(r.id); }
  for (const r of reqs) if (/\b(fast|easy|simple|user-friendly)\b/i.test(r.text || "")) out.push(r.id + ": vague wording");
  const musts = reqs.filter((r) => r.priority === "must").reduce((s, r) => s + (r.days || 0), 0);
  if (musts > budgetDays) out.push("musts need " + musts + " days, budget is " + budgetDays);
  return out;
}
const reqs = [
  { id: "R1", text: "Book a class", priority: "must", days: 5 },
  { id: "R2", text: "Easy cancellation", priority: "must", days: 4 },
  { id: "R2", text: "Waiting list", priority: "should", days: 3 },
  { id: "R4", text: "Monthly report", priority: "must" },
  { id: "R5", text: "Fast search", priority: "must", days: 3 }
];
for (const f of review(reqs, 10)) console.log(f);
