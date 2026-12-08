function paginate(rows, query, basePath) {
  const limit = Math.min(Math.max(Math.floor(Number(query.get("limit")) || 10), 1), 100);
  const page = Math.max(Math.floor(Number(query.get("page")) || 1), 1);
  const total = rows.length, pages = Math.max(1, Math.ceil(total / limit));
  const link = (p) => `${basePath}?page=${p}&limit=${limit}`;
  return {
    data: rows.slice((page - 1) * limit, page * limit),
    meta: { page, limit, total, pages },
    links: { next: page < pages ? link(page + 1) : null, prev: page > 1 ? link(page - 1) : null }
  };
}
const rows = Array.from({ length: 12 }, (_, i) => i + 1);
console.log(JSON.stringify(paginate(rows, new URLSearchParams("page=2&limit=5"), "/orders")));
console.log(JSON.stringify(paginate(rows, new URLSearchParams("limit=500"), "/orders").meta));
