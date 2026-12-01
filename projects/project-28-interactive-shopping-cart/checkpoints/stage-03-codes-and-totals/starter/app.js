// app.js · draws the products and the cart, and handles adding, quantities, removing and discount codes. You write this file.

const STORAGE_KEY = "jspa-cart";
const $ = (id) => document.querySelector("#" + id);
let code = ""; // the accepted discount code, if any

// Draws the product list.
function renderProducts() {
  $("products").replaceChildren(...PRODUCTS.map((p) => {
    const li = document.createElement("li");
    const text = document.createElement("span");
    text.textContent = p.name + " · " + formatMoney(p.price);
    const b = document.createElement("button");
    b.type = "button";
    b.dataset.id = p.id;
    b.textContent = "Add";
    b.setAttribute("aria-label", "Add " + p.name + " to cart");
    li.append(text, b);
    return li;
  }));
}

// Draws the cart table.
function renderCart() {
  const lines = cartLines(cart, PRODUCTS);
  $("cart-empty").hidden = lines.length > 0;
  $("cart-table").hidden = lines.length === 0;
  $("cart-body").replaceChildren(...lines.map((l) => {
    const tr = document.createElement("tr");
    const name = document.createElement("td");
    name.textContent = l.name;
    const qtyCell = document.createElement("td");
    const qty = document.createElement("input");
    qty.type = "number";
    qty.min = "0";
    qty.max = String(MAX_QTY);
    qty.value = String(l.qty);
    qty.dataset.id = l.id;
    qty.setAttribute("aria-label", "Quantity of " + l.name);
    qtyCell.append(qty);
    const total = document.createElement("td");
    total.className = "num line-total";
    total.textContent = formatMoney(l.total);
    const rm = document.createElement("td");
    const b = document.createElement("button");
    b.type = "button";
    b.className = "secondary";
    b.dataset.remove = l.id;
    b.textContent = "Remove";
    b.setAttribute("aria-label", "Remove " + l.name);
    rm.append(b);
    tr.append(name, qtyCell, total, rm);
    return tr;
  }));
  $("subtotal").textContent = formatMoney(subtotal(lines));
}

// Connects the product and cart events (event delegation).
function bindEvents() {
  $("products").addEventListener("click", (event) => {
    const b = event.target.closest("button[data-id]");
    if (!b) return;
    cart = addToCart(cart, b.dataset.id);
    $("announce").textContent = PRODUCTS.find((p) => p.id === b.dataset.id).name + " added.";
    update();
  });
  $("cart-body").addEventListener("change", (event) => {
    if (!event.target.matches("input[data-id]")) return;
    cart = setQty(cart, event.target.dataset.id, Number(event.target.value));
    update();
  });
  $("cart-body").addEventListener("click", (event) => {
    const b = event.target.closest("button[data-remove]");
    if (!b) return;
    cart = removeFromCart(cart, b.dataset.remove);
    update();
  });
}

// Draws the totals.
function renderTotals() {
  // TODO (stage 3): work out the subtotal, check the accepted code with applyCode, then show discount, shipping ('Free' when 0 and the cart is not empty) and total
}

// Connects the discount code form.
function bindCode() {
  // TODO (stage 3): submit: applyCode on the current subtotal; keep the code only when ok; show the message and aria-invalid; renderTotals()
}

// Saves the cart.
function saveCart(list) {
  // TODO (stage 3): localStorage.setItem(STORAGE_KEY, JSON.stringify(list))
}

// Loads the cart, or the sample when nothing valid is saved.
function loadCart() {
  // TODO (stage 3): parse inside try/catch; accept an array of { id: string, qty: whole number }; otherwise SAMPLE_CART
  return SAMPLE_CART;
}

function update() {
  saveCart(cart);
  renderCart();
  renderTotals();
}

let cart = loadCart();
renderProducts();
renderCart();
renderTotals();
bindEvents();
bindCode();
