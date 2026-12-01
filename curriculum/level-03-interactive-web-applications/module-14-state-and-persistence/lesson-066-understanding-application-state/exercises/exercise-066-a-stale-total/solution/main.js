const state = { prices: [5, 10] };
function addPrice(p) {
  state.prices.push(p);
}
const getTotal = () => state.prices.reduce((a, b) => a + b, 0);
addPrice(20);
console.log("Total:", getTotal());
