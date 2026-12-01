const players = [
  { name: "Ada", score: 82 },
  { name: "Grace", score: 95 },
  { name: "Linus", score: 70 },
  { name: "Margaret", score: 88 }
];
function topThree(list) {
  const sorted = [...list].sort((a, b) => b.score - a.score);
  return sorted.slice(0, 3).map((p) => p.name);
}
console.log(topThree(players).join(", "));
