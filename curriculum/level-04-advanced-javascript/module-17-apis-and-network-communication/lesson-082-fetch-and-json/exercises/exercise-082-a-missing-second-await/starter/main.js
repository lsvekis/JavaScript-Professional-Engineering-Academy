const res = await fetch("https://api.example.com/products?category=outdoor");
const products = res.json();
console.log(products.length + " outdoor products");
