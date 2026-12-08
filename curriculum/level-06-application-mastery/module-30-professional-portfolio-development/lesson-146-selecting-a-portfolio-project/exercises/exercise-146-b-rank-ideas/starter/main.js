// rank(ideas, weights) returns names sorted by weighted score (highest first; ties by name A-Z).
// Any idea with feasible below 2 is excluded (it cannot be finished).
const weights = { value: 3, skills: 2, feasible: 2 };
const ideas = [
  { name: "Budget tracker", value: 3, skills: 3, feasible: 5 },
  { name: "Clinic booking", value: 5, skills: 4, feasible: 3 },
  { name: "Search engine", value: 4, skills: 5, feasible: 1 },
  { name: "Allotment planner", value: 4, skills: 3, feasible: 4 }
];
console.log(rank(ideas, weights));
