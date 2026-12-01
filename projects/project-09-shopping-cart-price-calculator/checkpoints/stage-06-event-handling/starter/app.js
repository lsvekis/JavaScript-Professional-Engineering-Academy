// Stage 6 · Event handling: buttons and inputs change the cart, then the page is rendered again.

function formatMoney(amount) {
  return "$" + amount.toFixed(2);
}

let cart = [];

function renderProducts(products) {
  const list = document.querySelector("#product-list");
  list.replaceChildren();
  for (const product of products) {
    const li = document.createElement("li");
    const label = document.createElement("span");
    label.textContent = product.name + " · " + formatMoney(product.price);
    const add = document.createElement("button");
    add.type = "button";
    add.dataset.add = product.id;
    add.textContent = "Add";
    add.setAttribute("aria-label", "Add " + product.name);
    li.append(label, add);
    list.append(li);
  }
}

function renderCart(cart, products) {
  const summary = totals(cart, products, "", 0.1);
  const body = document.querySelector("#cart-lines");
  body.replaceChildren();
  for (const line of summary.lines) {
    const row = document.createElement("tr");
    const name = document.createElement("td"); name.textContent = line.name;
    const price = document.createElement("td"); price.textContent = formatMoney(line.price);
    const qty = document.createElement("td");
    const input = document.createElement("input");
    input.type = "number"; input.min = "0"; input.value = String(line.quantity);
    input.dataset.qty = line.id;
    input.setAttribute("aria-label", "Quantity of " + line.name);
    qty.append(input);
    const total = document.createElement("td"); total.textContent = formatMoney(line.total);
    const actions = document.createElement("td");
    const remove = document.createElement("button");
    remove.type = "button"; remove.dataset.remove = line.id; remove.textContent = "Remove";
    remove.setAttribute("aria-label", "Remove " + line.name);
    actions.append(remove);
    row.append(name, price, qty, total, actions);
    body.append(row);
  }
  document.querySelector("#empty").hidden = summary.lines.length > 0;
  document.querySelector("#subtotal").textContent = formatMoney(summary.subtotal);
  document.querySelector("#discount").textContent = formatMoney(summary.discount);
  document.querySelector("#tax").textContent = formatMoney(summary.tax);
  document.querySelector("#total").textContent = formatMoney(summary.total);
}

// One listener on each container handles every button inside it (event delegation).
// TODO 1: listen for "click" on #product-list. If event.target.dataset.add holds an id,
//         set cart = addItem(cart, id) and render the cart again.
// TODO 2: listen for "click" on #cart-lines. If event.target.dataset.remove holds an id,
//         set cart = removeItem(cart, id) and render again.
document.querySelector("#cart-lines").addEventListener("change", (event) => {
  const id = event.target.dataset.qty;
  if (!id) return;
  cart = setQuantity(cart, id, Number(event.target.value));
  renderCart(cart, PRODUCTS);
});

renderProducts(PRODUCTS);
renderCart(cart, PRODUCTS);
