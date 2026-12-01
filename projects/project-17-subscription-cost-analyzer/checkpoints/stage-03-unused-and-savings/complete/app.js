// app.js · connects the page to the logic file. Provided complete: you will write code like this in Level 3.

let subs = SUBSCRIPTIONS;
const cancelled = new Set();
const $ = (id) => document.querySelector("#" + id);
const money = (n) => "$" + n.toFixed(2);

function render() {
  $("rows").innerHTML = "";
  for (const s of subs) {
    const tr = document.createElement("tr");
    tr.innerHTML = "<td><input type=\"checkbox\"></td><td></td><td></td><td class=\"num\"></td><td class=\"num\"></td>";
    const box = tr.querySelector("input");
    box.checked = cancelled.has(s.name); box.dataset.name = s.name; box.setAttribute("aria-label", "Cancel " + s.name);
    tr.children[1].textContent = s.name; tr.children[2].textContent = s.cycle + " " + money(s.price);
    tr.children[3].textContent = money(monthlyCost(s)); tr.children[4].textContent = s.lastUsedDays + " days ago";
    $("rows").append(tr);
  }
  $("total").textContent = money(totalMonthly(subs)) + " a month · " + money(totalYearly(subs)) + " a year";
  $("categories").textContent = Object.entries(byCategory(subs)).map(([k, v]) => k + " " + money(v)).join(" · ");
  $("top").textContent = "Most expensive: " + mostExpensive(subs, 3).join(", ");
  const u = unused(subs, Number($("days").value));
  $("unused").textContent = u.length ? "Not used recently: " + u.join(", ") : "Everything has been used recently.";
  const save = savings(subs, cancelled);
  $("savings").textContent = cancelled.size ? "Cancelling " + cancelled.size + " saves " + money(save.monthly) + " a month (" + money(save.yearly) + " a year)" : "Tick subscriptions to see the saving.";
}

$("rows").addEventListener("change", (event) => {
  const name = event.target.dataset.name;
  if (event.target.checked) cancelled.add(name); else cancelled.delete(name);
  render();
});
$("days").addEventListener("input", render);
$("tick-unused").addEventListener("click", () => { for (const n of unused(subs, Number($("days").value))) cancelled.add(n); render(); });
$("add-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const s = { name: $("name").value, price: $("price").value, cycle: $("cycle").value };
  const errors = validateSubscription(s, subs);
  $("add-error").textContent = Object.values(errors).join(" ");
  if (Object.keys(errors).length) return;
  subs = [...subs, { name: s.name.trim(), price: Number(s.price), cycle: s.cycle, category: "other", lastUsedDays: 0 }];
  event.target.reset(); render();
});
render();
