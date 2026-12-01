const expenses = [
  { cat: "food", amount: 12 },
  { cat: "travel", amount: 30 },
  { cat: "food", amount: 8 }
];
const byCat = expenses.reduce((acc, e) => {
  acc[e.cat] = (acc[e.cat] || 0) + e.amount;
  return acc;
}, {});
console.log(byCat.food, byCat.travel);
