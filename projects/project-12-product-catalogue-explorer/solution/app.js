// app.js · connects the page to the logic file. Provided complete: you will write code like this in Level 3.

const $ = (id) => document.querySelector("#" + id);

function options() {
  const max = $("max").value.trim();
  return { category: $("category").value, maxPrice: max === "" ? null : Number(max), inStockOnly: $("in-stock").checked, query: $("query").value, sort: $("sort").value };
}

function render() {
  const shown = applyFilters(PRODUCTS, options());
  $("grid").innerHTML = "";
  for (const p of shown) {
    const li = document.createElement("li");
    li.innerHTML = "<strong></strong><div class=\"price\"></div><div class=\"small muted\"></div>";
    li.querySelector("strong").textContent = p.name;
    li.querySelector(".price").textContent = "$" + p.price;
    li.querySelector(".muted").textContent = "★ " + p.rating + " · " + (p.stock > 0 ? p.stock + " in stock" : "out of stock");
    $("grid").append(li);
  }
  const s = priceStats(shown);
  $("summary").textContent = s.count === 0 ? "No products match." : s.count + " products from $" + s.min + " to $" + s.max + ", average $" + s.average.toFixed(2);
  $("counts").textContent = Object.entries(categoryCounts(shown)).map(([k, n]) => k + ": " + n).join(" · ");
}

$("filters").addEventListener("input", render);
$("filters").addEventListener("change", render);
$("filters").addEventListener("submit", (e) => e.preventDefault());
render();
