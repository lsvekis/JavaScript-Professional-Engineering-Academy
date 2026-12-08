function productsURL(filters) {
  const url = new URL("https://api.example.com/products");
  for (const [key, value] of Object.entries(filters)) {
    if (value !== "" && value != null) url.searchParams.set(key, String(value));
  }
  return url;
}
const url = productsURL({ category: "home", maxPrice: 20, q: "", sort: null });
console.log(url.search);
const items = await (await fetch(url)).json();
console.log(items.map((p) => p.name + " $" + p.price).join(" | "));
