const products = [1, 2, 3, 4, 5];
function page(n, limit) {
  const start = (n - 1) * limit;
  return products.slice(start, start + limit);
}
console.log("page 1: " + page(1, 2).join(","));
console.log("page 2: " + page(2, 2).join(","));
