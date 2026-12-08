const sales = [
  { rep: "Ada", region: "north", amount: 1200 }, { rep: "Ben", region: "south", amount: 800 },
  { rep: "Ada", region: "north", amount: 300 }, { rep: "Cy", region: "south", amount: 1500 },
  { rep: "Ben", region: "south", amount: 200 }
];
function report(s) {
  var r = {};
  for (var i = 0; i < s.length; i++) { if (!r[s[i].rep]) r[s[i].rep] = 0; r[s[i].rep] = r[s[i].rep] + s[i].amount; }
  var k = Object.keys(r).sort(function (a, b) { return r[b] - r[a]; });
  for (var j = 0; j < k.length; j++) { var b = r[k[j]] >= 1000 ? " (bonus)" : ""; console.log((j + 1) + ". " + k[j] + ": $" + r[k[j]] + b); }
}
report(sales);
// Refactor into: totalsByRep(sales) -> Map or object, rankReps(totals) -> [[rep, total], ...] highest first,
// formatRank(index, rep, total) -> "1. Ada: $1500 (bonus)", and a new report(sales) that only prints.
// The printed output must stay exactly the same.
