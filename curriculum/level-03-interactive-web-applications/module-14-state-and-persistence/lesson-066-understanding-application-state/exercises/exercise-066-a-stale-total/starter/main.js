const state = { prices: [5, 10], total: 15 };
function addPrice(p) {
  state.prices.push(p);
}
addPrice(20);
console.log("Total:", state.total);
