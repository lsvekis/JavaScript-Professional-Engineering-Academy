async function getPage(page, limit) {
  const url = new URL("https://api.example.com/products");
  url.searchParams.set("limit", limit);
  url.searchParams.set("page", page);
  const res = await fetch(url);
  const total = Number(res.headers.get("X-Total-Count"));
  return { items: await res.json(), pages: Math.ceil(total / limit) };
}
let page = 1, pages = 1;
do {
  const result = await getPage(page, 4);
  pages = result.pages;
  console.log("page " + page + " of " + pages + ": " + result.items.map((p) => p.id).join(","));
  page++;
} while (page <= pages);
