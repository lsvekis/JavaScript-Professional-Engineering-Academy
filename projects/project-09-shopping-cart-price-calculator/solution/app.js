// Stage 10 · Automated testing: the UI is unchanged from Stage 9; cart.js gained boundary checks and tests.

function formatMoney(amount) {
  return "$" + amount.toFixed(2);
}

// Persistence: the cart and discount code are saved after every change and restored on load.
const STORAGE_KEY = "jspa-cart-v1";

function saveState(state) {
  const data = { cart: state.cart, discountCode: state.discountCode };
  localStorage.setItem(STORAGE_KEY, JSON.stringify(data));
}

function loadState(defaults) {
  try {
    const data = JSON.parse(localStorage.getItem(STORAGE_KEY));
    if (!data || !Array.isArray(data.cart)) return defaults;
    // Never trust stored data: keep only known products with valid quantities.
    const cart = data.cart.filter((item) => defaults.products.some((p) => p.id === item.id) && Number.isInteger(item.quantity) && item.quantity > 0 && item.quantity < 100);
    const discountCode = typeof data.discountCode === "string" && DISCOUNT_CODES[data.discountCode] !== undefined ? data.discountCode : "";
    return { ...defaults, cart, discountCode };
  } catch (error) {
    return defaults; // corrupted JSON: start with an empty cart
  }
}

// One state object describes everything the page shows. Every change goes through update(),
// which creates the next state and renders it. The page never stores data of its own.
let state = loadState({ products: PRODUCTS, cart: [], discountCode: "", taxRate: 0.1 });

function update(action) {
  state = reducer(state, action);
  saveState(state);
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

// Input validation: quantities must be whole numbers from 0 to 99; codes must be known.
function parseQuantity(text) {
  const value = Number(text);
  if (text.trim() === "" || !Number.isInteger(value)) return { ok: false, error: "Enter a whole number." };
  if (value < 0 || value > 99) return { ok: false, error: "Quantity must be between 0 and 99." };
  return { ok: true, value };
}

function checkCode(code) {
  if (code === "") return { ok: true, code: "" };
  if (DISCOUNT_CODES[code] === undefined) return { ok: false, error: "Unknown discount code: " + code };
  return { ok: true, code };
}

function showMessage(text, isError) {
  const el = document.querySelector("#message");
  el.textContent = text;
  el.className = isError ? "error" : "";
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
  if (event.target.dataset.add) { update({ type: "add", id: event.target.dataset.add }); showMessage("Added to the cart.", false); }
});
document.querySelector("#cart-lines").addEventListener("click", (event) => {
  if (event.target.dataset.remove) { update({ type: "remove", id: event.target.dataset.remove }); showMessage("Removed from the cart.", false); }
});
document.querySelector("#cart-lines").addEventListener("change", (event) => {
  const id = event.target.dataset.qty;
  if (!id) return;
  const result = parseQuantity(event.target.value);
  if (!result.ok) {
    showMessage(result.error, true);
    event.target.setAttribute("aria-invalid", "true");
    return; // keep the previous valid state
  }
  update({ type: "quantity", id, quantity: result.value });
  showMessage("Quantity updated.", false);
});
document.querySelector("#code-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const result = checkCode(document.querySelector("#code").value.trim().toUpperCase());
  if (!result.ok) { showMessage(result.error, true); return; }
  update({ type: "code", code: result.code });
  showMessage(result.code ? "Discount " + result.code + " applied." : "Discount removed.", false);
});

document.querySelector("#code").value = state.discountCode;
renderProducts(state.products);
render(state);
