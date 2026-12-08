// paginate(rows, query, basePath) where query is a URLSearchParams with optional page and limit:
//   limit defaults to 10, must be 1-100 (clamp); page defaults to 1, at least 1
//   returns { data, meta: { page, limit, total, pages }, links: { next, prev } }
//   links are full paths like "/orders?page=3&limit=5", or null when there is no such page
const rows = Array.from({ length: 12 }, (_, i) => i + 1);
console.log(JSON.stringify(paginate(rows, new URLSearchParams("page=2&limit=5"), "/orders")));
console.log(JSON.stringify(paginate(rows, new URLSearchParams("limit=500"), "/orders").meta));
