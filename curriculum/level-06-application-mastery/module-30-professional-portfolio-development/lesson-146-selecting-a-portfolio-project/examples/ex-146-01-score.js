const weights = { value: 3, skills: 3, feasible: 2, original: 1 };
const ideas = [
  { name: "Studio booking system", value: 5, skills: 5, feasible: 4, original: 3 },
  { name: "Recipe cost calculator", value: 4, skills: 3, feasible: 5, original: 3 },
  { name: "Video streaming clone", value: 2, skills: 5, feasible: 1, original: 1 },
  { name: "Volunteer shift planner", value: 5, skills: 4, feasible: 4, original: 4 }
];
const max = Object.values(weights).reduce((s, w) => s + w * 5, 0);
const scored = ideas.map((i) => ({ name: i.name, score: Object.entries(weights).reduce((s, [k, w]) => s + w * i[k], 0) }))
  .sort((a, b) => b.score - a.score);
for (const s of scored) console.log(String(s.score).padStart(2) + "/" + max, s.name);
