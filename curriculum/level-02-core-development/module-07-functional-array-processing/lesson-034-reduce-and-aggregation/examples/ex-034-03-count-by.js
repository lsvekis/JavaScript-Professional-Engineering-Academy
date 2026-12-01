const orders = ["tea", "coffee", "tea", "tea"];
const counts = orders.reduce((acc, drink) => {
  acc[drink] = (acc[drink] || 0) + 1;
  return acc;
}, {});
console.log(counts);
