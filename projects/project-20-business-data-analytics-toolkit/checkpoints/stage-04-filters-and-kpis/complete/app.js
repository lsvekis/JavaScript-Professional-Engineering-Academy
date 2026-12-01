// app.js · connects the page to the logic file. Provided complete: you will write code like this in Level 3.

const $ = (id) => document.querySelector("#" + id);
const money = (n) => "$" + n.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const ALL = enrichOrders(ORDERS, CUSTOMERS);

function render() {
  const error = validateRange($("from").value, $("to").value);
  $("filter-error").textContent = error;
  if (error) return;
  const keep = createFilter({ from: $("from").value, to: $("to").value, country: $("country").value });
  const shown = ALL.filter(keep);
  const k = kpis(shown);
  $("kpis").innerHTML = "";
  for (const [label, value] of [["Orders", k.orders], ["Revenue", money(k.revenue)], ["Average order", money(k.average)], ["Customers", k.customers]]) {
    const d = document.createElement("div"); d.innerHTML = "<dt></dt><dd></dd>"; d.children[0].textContent = label; d.children[1].textContent = value; $("kpis").append(d);
  }
  $("months").textContent = Object.entries(revenueBy(shown, (o) => o.date.slice(0, 7))).map(([m, v]) => m + " " + money(v)).join(" · ") || "No orders.";
  $("countries").textContent = Object.entries(revenueBy(shown, (o) => o.country)).map(([c, v]) => c + " " + money(v)).join(" · ") || "No orders.";
  $("customers").innerHTML = "";
  for (const s of customerStats(shown)) {
    const tr = document.createElement("tr"); tr.innerHTML = "<td></td><td class=\"num\"></td><td class=\"num\"></td>";
    tr.children[0].textContent = s.customer; tr.children[1].textContent = s.orders; tr.children[2].textContent = money(s.revenue);
    $("customers").append(tr);
  }
  $("products").textContent = topProducts(shown).map((p) => p.sku + " " + money(p.revenue)).join(" · ") + " · repeat customers " + repeatRate(shown) + "%";
}
$("filter-form").addEventListener("submit", (event) => { event.preventDefault(); render(); });
render();
