const sales = [
  { rep: "Ada", region: "north", amount: 1200 }, { rep: "Ben", region: "south", amount: 800 },
  { rep: "Ada", region: "north", amount: 300 }, { rep: "Cy", region: "south", amount: 1500 },
  { rep: "Ben", region: "south", amount: 200 }
];
const totalsByRep = (list) => list.reduce((totals, s) => ({ ...totals, [s.rep]: (totals[s.rep] ?? 0) + s.amount }), {});
const rankReps = (totals) => Object.entries(totals).sort((a, b) => b[1] - a[1]);
const formatRank = (index, rep, total) => (index + 1) + ". " + rep + ": $" + total + (total >= 1000 ? " (bonus)" : "");
function report(list) {
  rankReps(totalsByRep(list)).forEach(([rep, total], i) => console.log(formatRank(i, rep, total)));
}
report(sales);
