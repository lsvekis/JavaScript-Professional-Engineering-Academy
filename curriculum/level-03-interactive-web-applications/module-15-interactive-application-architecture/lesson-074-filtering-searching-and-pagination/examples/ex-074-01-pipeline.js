const products = [
  { name: "Desk lamp", cat: "lighting", price: 35 },
  { name: "Floor lamp", cat: "lighting", price: 80 },
  { name: "Oak desk", cat: "furniture", price: 220 },
  { name: "Lamp shade", cat: "lighting", price: 15 },
  { name: "Desk mat", cat: "office", price: 20 }
];
const bySearch = (list, q) => list.filter((p) => p.name.toLowerCase().includes(q.trim().toLowerCase()));
const byCat = (list, cat) => (cat === "all" ? list : list.filter((p) => p.cat === cat));
const byPrice = (list) => [...list].sort((a, b) => a.price - b.price);
const paginate = (list, page, size) => list.slice((page - 1) * size, page * size);
const state = { q: "lamp", cat: "lighting", page: 1, size: 2 };
const results = byPrice(byCat(bySearch(products, state.q), state.cat));
console.log(results.length, Math.ceil(results.length / state.size));
console.log(paginate(results, state.page, state.size).map((p) => p.name).join(", "));
