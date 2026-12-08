// before
const byName = (list) => [...list].sort((a, b) => a.name.localeCompare(b.name));
const byPrice = (list) => [...list].sort((a, b) => a.price - b.price);
const byStock = (list) => [...list].sort((a, b) => a.stock - b.stock);
// after
const sortBy = (list, key) => [...list].sort((a, b) => typeof a[key] === "string" ? a[key].localeCompare(b[key]) : a[key] - b[key]);
const res = await fetch("https://api.example.com/products?category=office");
const products = await res.json();
const names = (list) => list.map((p) => p.name).join(", ");
console.log(names(sortBy(products, "price")), "|", names(byPrice(products)));
console.log(names(sortBy(products, "name")) === names(byName(products)), names(sortBy(products, "stock")) === names(byStock(products)));
