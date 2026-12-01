const players = [
  { name: "Ada", pts: 31 }, { name: "Bo", pts: 12 },
  { name: "Cy", pts: 44 }, { name: "Di", pts: 27 }
];
const podium = players
  .slice()
  .sort((a, b) => b.pts - a.pts)
  .slice(0, 3)
  .map((p, i) => `${i + 1}. ${p.name}`);
console.log(podium.join(" "));
