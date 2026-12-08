const res = await fetch("https://api.example.com/products/1");
console.log("status:", res.status, res.statusText);
console.log("ok:", res.ok);
console.log("type:", res.headers.get("Content-Type"));
const product = await res.json();
console.log("body:", product.name, product.price);
