const sorters = [
  { label: "cheapest first", compare: (a, b) => a.price - b.price },
  { label: "name A-Z", compare: (a, b) => a.name.localeCompare(b.name) },
  { label: "best rated", compare: (a, b) => b.rating - a.rating }
];
const products = [
  { name: "Lamp", price: 30, rating: 4.1 },
  { name: "Desk", price: 120, rating: 4.7 },
  { name: "Chair", price: 85, rating: 3.9 }
];
for (const s of sorters) console.log(s.label + ":", [...products].sort(s.compare).map((p) => p.name).join(", "));
