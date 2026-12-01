const cart = {
  prices: [10, 20],
  total() {
    let sum = 0;
    for (const p of this?.prices ?? [NaN]) sum += p;
    return sum;
  }
};
function show(getTotal) {
  console.log("Total:", getTotal());
}
show(() => cart.total());
