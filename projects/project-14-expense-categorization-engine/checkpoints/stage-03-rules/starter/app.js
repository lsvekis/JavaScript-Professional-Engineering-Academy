// app.js · connects the page to the logic file. Provided complete: you will write code like this in Level 3.

let rules = RULES;
const $ = (id) => document.querySelector("#" + id);
const money = (n) => "$" + n.toFixed(2);

function render() {
  const tagged = categorizeAll(TRANSACTIONS, rules);
  $("rows").innerHTML = "";
  for (const t of tagged) {
    const tr = document.createElement("tr");
    for (const v of [t.date, t.description, t.category, money(t.amount)]) { const td = document.createElement("td"); td.textContent = v; tr.append(td); }
    tr.lastChild.className = "num";
    $("rows").append(tr);
  }
  $("totals").innerHTML = "";
  for (const { category, total } of topCategories(totalsByCategory(tagged), 10)) {
    const li = document.createElement("li"); li.textContent = category + ": " + money(total); $("totals").append(li);
  }
  $("months").textContent = Object.entries(monthlyTotals(TRANSACTIONS)).map(([m, v]) => m + ": " + money(v)).join(" · ");
  const left = uncategorized(tagged);
  $("uncat").textContent = left.length ? left.map((t) => t.description).join(", ") : "Everything is categorised.";
}

$("rule-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const r = addRule(rules, $("keyword").value, $("category").value);
  $("rule-error").textContent = r.ok ? "" : r.error;
  if (!r.ok) return;
  rules = r.rules; event.target.reset(); render();
});
render();
