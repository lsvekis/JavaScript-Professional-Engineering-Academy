const products = Array.from({ length: 23 }, (_, i) => ({ id: i + 1, category: i % 3 === 0 ? "lamps" : "desks", price: 10 + ((i * 7) % 30) }));
function list(url) {
  const q = new URL(url, "http://localhost").searchParams;
  let rows = products;
  if (q.get("category")) rows = rows.filter((p) => p.category === q.get("category"));
  const sort = q.get("sort");
  if (sort) { const key = sort.replace(/^-/, ""), dir = sort.startsWith("-") ? -1 : 1; rows = [...rows].sort((a, b) => (a[key] - b[key]) * dir || a.id - b.id); }
  const limit = Math.min(Number(q.get("limit")) || 10, 50), page = Math.max(Number(q.get("page")) || 1, 1);
  return { data: rows.slice((page - 1) * limit, page * limit).map((p) => p.id), meta: { total: rows.length, page, limit, pages: Math.ceil(rows.length / limit) } };
}
console.log(JSON.stringify(list("/products?category=lamps&limit=3")));
console.log(JSON.stringify(list("/products?category=lamps&limit=3&page=3")));
console.log(JSON.stringify(list("/products?sort=-price&limit=4")));
