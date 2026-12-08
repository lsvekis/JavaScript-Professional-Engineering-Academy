function rank(ideas, weights) {
  const score = (i) => Object.entries(weights).reduce((s, [k, w]) => s + w * i[k], 0);
  return ideas.filter((i) => i.feasible >= 2)
    .map((i) => ({ name: i.name, score: score(i) }))
    .sort((a, b) => b.score - a.score || a.name.localeCompare(b.name))
    .map((i) => i.name);
}
const weights = { value: 3, skills: 2, feasible: 2 };
const ideas = [
  { name: "Budget tracker", value: 3, skills: 3, feasible: 5 },
  { name: "Clinic booking", value: 5, skills: 4, feasible: 3 },
  { name: "Search engine", value: 4, skills: 5, feasible: 1 },
  { name: "Allotment planner", value: 4, skills: 3, feasible: 4 }
];
console.log(rank(ideas, weights));
