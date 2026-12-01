const sales = [
  { region: "North", product: "Lamp", units: 5, price: 30 },
  { region: "South", product: "Rug", units: 2, price: 120 },
  { region: "North", product: "Rug", units: 1, price: 120 },
  { region: "East", product: "Lamp", units: 8, price: 30 },
  { region: "South", product: "Lamp", units: 0, price: 30 }
];
function revenueByRegion(rows) {
  return rows
    .filter((r) => r.units > 0)
    .reduce((acc, r) => {
      acc[r.region] = (acc[r.region] || 0) + r.units * r.price;
      return acc;
    }, {});
}
function bestRegion(rows) {
  return Object.entries(revenueByRegion(rows)).sort((a, b) => b[1] - a[1])[0][0];
}
const totals = revenueByRegion(sales);
console.log(Object.entries(totals).map(([region, value]) => `${region} ${value}`).join(" | "));
console.log("Best:", bestRegion(sales));
