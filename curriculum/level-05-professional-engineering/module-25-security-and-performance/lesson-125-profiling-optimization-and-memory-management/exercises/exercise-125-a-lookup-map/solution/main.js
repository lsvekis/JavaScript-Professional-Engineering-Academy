const products = Array.from({ length: 2000 }, (_, i) => ({ id: "p" + i, price: i % 50 }));
const orderIds = Array.from({ length: 2000 }, (_, i) => "p" + ((i * 13) % 2000));
let comparisons = 0;
const byId = new Map(products.map((p) => [p.id, p]));
const total = orderIds.reduce((sum, id) => { comparisons++; return sum + byId.get(id).price; }, 0);
console.log("total:", total);
console.log("comparisons under 5000:", comparisons < 5000);
