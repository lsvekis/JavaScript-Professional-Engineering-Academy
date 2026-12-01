// Stage 7 · Application state

function formatMoney(amount) {
  return "$" + amount.toFixed(2);
}

// One state object describes everything the page shows. Every change goes through update(),
// which creates the next state and renders it. The page never stores data of its own.
let state = { products: PRODUCTS, cart: [], discountCode: "", taxRate: 0.1 };

function update(action) {
  state = reducer(state, action);
  render(state);
}

function reducer(state, action) {
  switch (action.type) {
    case "add": return { ...state, cart: addItem(state.cart, action.id) };
    case "remove": return { ...state, cart: removeItem(state.cart, action.id) };
    case "quantity": return { ...state, cart: setQuantity(state.cart, action.id, action.quantity) };
    case "code": return { ...state, discountCode: action.code };
    default: return state;
  }
}

function render(state) {
  const summary = totals(state.cart, state.products, state.discountCode, state.taxRate);
  const body = document.querySelector("#cart-lines");
  body.replaceChildren();
  for (const line of summary.lines) {
    const row = document.createElement("tr");
    const name = document.createElement("td"); name.textContent = line.name;
    const price = document.createElement("td"); price.textContent = formatMoney(line.price);
    const qty = document.createElement("td");
    const input = document.createElement("input");
    input.type = "number"; input.min = "0"; input.max = "99"; input.value = String(line.quantity);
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

function renderProducts(products) {
  const list = document.querySelector("#product-list");
  list.replaceChildren();
  for (const product of products) {
    const li = document.createElement("li");
    const label = document.createElement("span");
    label.textContent = product.name + " · " + formatMoney(product.price);
    const add = document.createElement("button");
    add.type = "button"; add.dataset.add = product.id; add.textContent = "Add";
    add.setAttribute("aria-label", "Add " + product.name);
    li.append(label, add);
    list.append(li);
  }
}

document.querySelector("#product-list").addEventListener("click", (event) => {
  if (event.target.dataset.add) update({ type: "add", id: event.target.dataset.add });
});
document.querySelector("#cart-lines").addEventListener("click", (event) => {
  if (event.target.dataset.remove) update({ type: "remove", id: event.target.dataset.remove });
});
document.querySelector("#cart-lines").addEventListener("change", (event) => {
  if (event.target.dataset.qty) update({ type: "quantity", id: event.target.dataset.qty, quantity: Number(event.target.value) });
});
document.querySelector("#code-form").addEventListener("submit", (event) => {
  event.preventDefault();
  update({ type: "code", code: document.querySelector("#code").value.trim().toUpperCase() });
});

renderProducts(state.products);
render(state);
