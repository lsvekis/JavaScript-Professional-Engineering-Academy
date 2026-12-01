// app.js · connects the page to the logic file. Provided complete: you will write code like this in Level 3.

let items = ITEMS;
const $ = (id) => document.querySelector("#" + id);

function render() {
  const low = new Set(lowStock(items).map((i) => i.sku));
  $("rows").innerHTML = "";
  for (const i of items) {
    const tr = document.createElement("tr");
    for (const v of [i.sku, i.name, i.qty, low.has(i.sku) ? "Reorder" : "OK"]) { const td = document.createElement("td"); td.textContent = v; tr.append(td); }
    tr.children[2].className = "num";
    if (low.has(i.sku)) tr.lastChild.className = "low";
    $("rows").append(tr);
  }
  $("value").textContent = "$" + stockValue(items).toFixed(2);
  $("reorder").innerHTML = "";
  const list = reorderList(items);
  if (list.length === 0) $("reorder").innerHTML = "<li>Nothing to reorder.</li>";
  for (const r of list) { const li = document.createElement("li"); li.textContent = r.order + " × " + r.name + " (" + r.sku + ")"; $("reorder").append(li); }
  $("receive").disabled = list.length === 0;
}

$("adjust-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const d = parseDelta($("delta").value);
  if (!d.ok) { $("adjust-msg").textContent = d.error; return; }
  const r = adjustStock(items, $("sku").value, d.value);
  $("adjust-msg").textContent = r.ok ? "Updated " + $("sku").value.trim().toUpperCase() + "." : r.error;
  if (r.ok) { items = r.items; render(); }
});

$("receive").addEventListener("click", () => {
  const r = receiveShipment(items, reorderList(items).map(({ sku, order }) => ({ sku, qty: order })));
  $("adjust-msg").textContent = r.ok ? "Shipment received." : r.error;
  if (r.ok) { items = r.items; render(); }
});
render();
