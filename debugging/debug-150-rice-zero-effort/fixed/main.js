const ideas = [{ name: "Waiting list", reach: 300, impact: 2, confidence: 0.8, effort: 3 }, { name: "Fix typo", reach: 50, impact: 0.25, confidence: 1, effort: 0 }];
const rice = (i) => { if (!(i.effort > 0)) throw new Error(i.name + ": effort must be greater than 0"); return (i.reach * i.impact * i.confidence) / i.effort; };
try {
  for (const i of [...ideas].sort((a, b) => rice(b) - rice(a))) console.log(rice(i), i.name);
} catch (e) { console.log("Error: " + e.message); }
