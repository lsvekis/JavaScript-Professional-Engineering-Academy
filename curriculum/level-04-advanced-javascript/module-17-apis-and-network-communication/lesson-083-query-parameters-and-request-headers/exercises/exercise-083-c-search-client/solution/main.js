async function search(term, page) {
  const url = new URL("https://api.example.com/products");
  url.searchParams.set("q", term);
  url.searchParams.set("limit", "2");
  url.searchParams.set("page", String(page));
  const res = await fetch(url);
  const items = await res.json();
  const pages = Math.ceil(Number(res.headers.get("X-Total-Count")) / 2);
  return { names: items.map((p) => p.name), page, pages };
}
let page = 1, pages = 1;
do {
  const r = await search("o", page);
  pages = r.pages;
  console.log("page " + r.page + "/" + r.pages + ": " + r.names.join(", "));
  page++;
} while (page <= pages);
