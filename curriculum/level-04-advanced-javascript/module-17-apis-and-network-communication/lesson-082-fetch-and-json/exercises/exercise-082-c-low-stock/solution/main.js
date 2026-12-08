const lowStock = (products) => products.filter((p) => p.stock < 10).sort((a, b) => a.stock - b.stock);
const res = await fetch("https://api.example.com/products");
const products = await res.json();
console.log("Low stock (under 10):");
for (const p of lowStock(products)) console.log("- " + p.name + ": " + p.stock + (p.stock === 0 ? " (sold out)" : ""));
