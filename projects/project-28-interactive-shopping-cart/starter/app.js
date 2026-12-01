// app.js · draws the products and the cart, and handles adding, quantities, removing and discount codes. You write this file.

const STORAGE_KEY = "jspa-cart";
const $ = (id) => document.querySelector("#" + id);
let code = ""; // the accepted discount code, if any

// Draws the product list.
function renderProducts() {
  // TODO (stage 1): one <li> per product: name, formatMoney(price) and an Add button with data-id and aria-label 'Add Name to cart'
}

// Draws the cart table.
function renderCart() {
  // TODO (stage 1): show #cart-empty or the table; one row per line: name, a number input (data-id, aria-label 'Quantity of Name'), td.line-total, a Remove button; set #subtotal
}

// Connects the product and cart events (event delegation).
function bindEvents() {
  // TODO (stage 2): a click listener on #products (add + announce 'Name added.'), a change listener on #cart-body (setQty with Number(value)) and a click listener on #cart-body for Remove; each calls update()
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
