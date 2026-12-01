const sales = [
  { rep: "Ada", amount: 300 },
  { rep: "Bo", amount: 900 },
  { rep: "Cy", amount: 150 },
  { rep: "Di", amount: 700 }
];
const topTwo = sales
  .slice()
  .sort((a, b) => b.amount - a.amount)
  .slice(0, 2)
  .map((s) => s.rep);
console.log(topTwo);
