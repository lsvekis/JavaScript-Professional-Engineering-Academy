const ideas = [{ name: "Budget tracker", scores: ["3", "3", "3"] }, { name: "Clinic booking", scores: ["5", "4", "3"] }, { name: "Notes app", scores: ["2", "2", "2"] }];
const totals = ideas.map((i) => ({ name: i.name, total: i.scores.reduce((s, x) => s + x, "") }));
totals.sort((a, b) => b.total.localeCompare(a.total)).forEach((t) => console.log(t.name, t.total));
