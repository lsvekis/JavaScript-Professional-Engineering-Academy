const products = Array.from({ length: 2000 }, (_, i) => ({ id: "p" + i, price: i % 50 }));
const orderIds = Array.from({ length: 2000 }, (_, i) => "p" + ((i * 13) % 2000));
let comparisons = 0;
const total = orderIds.reduce((sum, id) => sum + products.find((p) => { comparisons++; return p.id === id; }).price, 0);
console.log("total:", total);
console.log("comparisons under 5000:", comparisons < 5000);
