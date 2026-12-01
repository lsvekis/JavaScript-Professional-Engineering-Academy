"""Shopping Cart vertical slice (Project 09): ten preserved stages, each with starter/ and complete/."""
import json, os
from authoring import w, d, REPO

ROOT = os.path.join(REPO, "projects/project-09-shopping-cart-price-calculator")

PRODUCTS_JS = d('''
// Editable product data. Change a price here (or use the product editor on the website) and run again.
const PRODUCTS = [
  { id: "A", name: "Product A", price: 25 },
  { id: "B", name: "Product B", price: 40 },
  { id: "C", name: "Product C", price: 15 },
];
''')

# ---------------------------------------------------------------- stage 1 (worker)
S1_COMPLETE = d('''
// Stage 1 · Variables and calculations
// Prices for the three products and the quantities in the cart.
const priceA = 25;
const priceB = 40;
const priceC = 15;
const qtyA = 2;
const qtyB = 1;
const qtyC = 0;

const discountPercent = 10; // the SAVE10 code gives 10% off
const taxRate = 0.1;        // 10% tax, charged after the discount

const subtotal = priceA * qtyA + priceB * qtyB + priceC * qtyC;
const discount = subtotal * discountPercent / 100;
const taxable = subtotal - discount;
const tax = taxable * taxRate;
const total = taxable + tax;

console.log("Subtotal:", subtotal);
console.log("Discount:", discount);
console.log("Tax:", tax);
console.log("Total:", total);
''')
S1_STARTER = d('''
// Stage 1 · Variables and calculations
// Prices for the three products and the quantities in the cart.
const priceA = 25;
const priceB = 40;
const priceC = 15;
const qtyA = 2;
const qtyB = 1;
const qtyC = 0;

const discountPercent = 10; // the SAVE10 code gives 10% off
const taxRate = 0.1;        // 10% tax, charged after the discount

// TODO 1: subtotal = each price times its quantity, added together
const subtotal = 0;
// TODO 2: discount = subtotal * discountPercent / 100
const discount = 0;
// TODO 3: taxable = subtotal minus discount; tax = taxable * taxRate
const taxable = 0;
const tax = 0;
// TODO 4: total = taxable plus tax
const total = 0;

console.log("Subtotal:", subtotal);
console.log("Discount:", discount);
console.log("Tax:", tax);
console.log("Total:", total);
''')
S1_TESTS = [
 {"name": "Subtotal of 2 × A and 1 × B is 90", "kind": "value", "expr": "subtotal", "expect": 90},
 {"name": "SAVE10 discount is 9", "kind": "value", "expr": "discount", "expect": 9},
 {"name": "Tax is 10% of the discounted amount", "kind": "value", "expr": "tax", "expect": 8.1},
 {"name": "Total is 89.1", "kind": "value", "expr": "total", "expect": 89.1},
 {"name": "Prints the four summary lines", "kind": "output", "expect": ["Subtotal: 90", "Discount: 9", "Tax: 8.1", "Total: 89.1"]},
]

# ---------------------------------------------------------------- stage 2 (worker)
S2_FUNCS = '''
// Stage 2 · Functions
// Money is rounded to cents so results such as 0.1 * 3 never show long decimals.
function roundMoney(amount) {
  return Math.round(amount * 100) / 100;
}

function lineTotal(price, quantity) {
  return roundMoney(price * quantity);
}

function discountAmount(subtotal, percent) {
  return roundMoney(subtotal * percent / 100);
}

function taxAmount(amount, rate) {
  return roundMoney(amount * rate);
}

function cartTotal(subtotal, discountPercent, taxRate) {
  const taxable = subtotal - discountAmount(subtotal, discountPercent);
  return roundMoney(taxable + taxAmount(taxable, taxRate));
}
'''
S2_MAIN = '''
const subtotal = lineTotal(25, 2) + lineTotal(40, 1) + lineTotal(15, 0);
console.log("Subtotal:", subtotal);
console.log("Discount:", discountAmount(subtotal, 10));
console.log("Total:", cartTotal(subtotal, 10, 0.1));
console.log("Rounded:", roundMoney(0.1 * 3));
'''
S2_COMPLETE = d(S2_FUNCS + S2_MAIN)
S2_STARTER = d('''
// Stage 2 · Functions
// Money is rounded to cents so results such as 0.1 * 3 never show long decimals.
function roundMoney(amount) {
  return Math.round(amount * 100) / 100;
}

function lineTotal(price, quantity) {
  // TODO: return price times quantity, rounded with roundMoney
}

function discountAmount(subtotal, percent) {
  // TODO: return the discount for this percentage, rounded
}

function taxAmount(amount, rate) {
  // TODO: return amount times rate, rounded
}

function cartTotal(subtotal, discountPercent, taxRate) {
  // TODO: subtract the discount, then add tax on what is left. Round the result.
}
''' + S2_MAIN)
S2_TESTS = [
 {"name": "lineTotal(25, 2) is 50", "kind": "value", "expr": "lineTotal(25, 2)", "expect": 50},
 {"name": "lineTotal rounds to cents", "kind": "value", "expr": "lineTotal(0.1, 3)", "expect": 0.3, "hidden": True},
 {"name": "discountAmount(90, 10) is 9", "kind": "value", "expr": "discountAmount(90, 10)", "expect": 9},
 {"name": "discountAmount(90, 0) is 0", "kind": "value", "expr": "discountAmount(90, 0)", "expect": 0, "hidden": True},
 {"name": "taxAmount(81, 0.1) is 8.1", "kind": "value", "expr": "taxAmount(81, 0.1)", "expect": 8.1},
 {"name": "cartTotal(90, 10, 0.1) is 89.1", "kind": "value", "expr": "cartTotal(90, 10, 0.1)", "expect": 89.1},
 {"name": "cartTotal works for another cart", "kind": "value", "expr": "cartTotal(45, 0, 0.1)", "expect": 49.5, "hidden": True},
]

# ---------------------------------------------------------------- stage 3 (worker)
S3_COMPLETE = d('''
// Stage 3 · Arrays and objects
// Products are records (objects) in a list (array). The cart lists product ids and quantities.
''' + PRODUCTS_JS + '''
function roundMoney(amount) {
  return Math.round(amount * 100) / 100;
}

function findProduct(products, id) {
  for (const product of products) {
    if (product.id === id) return product;
  }
  return undefined;
}

function addItem(cart, id, quantity) {
  for (const item of cart) {
    if (item.id === id) {
      item.quantity += quantity;
      return cart;
    }
  }
  cart.push({ id: id, quantity: quantity });
  return cart;
}

function cartSubtotal(cart, products) {
  let sum = 0;
  for (const item of cart) {
    const product = findProduct(products, item.id);
    sum += product.price * item.quantity;
  }
  return roundMoney(sum);
}

const cart = [];
addItem(cart, "A", 1);
addItem(cart, "B", 1);
addItem(cart, "A", 1);
console.log(cart);
console.log("Subtotal:", cartSubtotal(cart, PRODUCTS));
''')
S3_STARTER = d('''
// Stage 3 · Arrays and objects
// Products are records (objects) in a list (array). The cart lists product ids and quantities.
''' + PRODUCTS_JS + '''
function roundMoney(amount) {
  return Math.round(amount * 100) / 100;
}

function findProduct(products, id) {
  // TODO: loop over products and return the one whose id matches; otherwise return undefined
}

function addItem(cart, id, quantity) {
  // TODO: if the id is already in the cart, increase its quantity.
  // Otherwise push a new { id, quantity } object. Return the cart.
}

function cartSubtotal(cart, products) {
  // TODO: add price × quantity for every item in the cart, rounded to cents
}

const cart = [];
addItem(cart, "A", 1);
addItem(cart, "B", 1);
addItem(cart, "A", 1);
console.log(cart);
console.log("Subtotal:", cartSubtotal(cart, PRODUCTS));
''')
S3_TESTS = [
 {"name": "findProduct finds Product B", "kind": "value", "expr": "findProduct(PRODUCTS, 'B')", "expect": {"id": "B", "name": "Product B", "price": 40}},
 {"name": "findProduct returns undefined for an unknown id", "kind": "value", "expr": "findProduct(PRODUCTS, 'Z')", "expect": None, "hidden": True},
 {"name": "Adding A twice merges the line", "kind": "value", "expr": "addItem(addItem([], 'A', 1), 'A', 1)", "expect": [{"id": "A", "quantity": 2}]},
 {"name": "The example cart is A × 2 and B × 1", "kind": "value", "expr": "cart", "expect": [{"id": "A", "quantity": 2}, {"id": "B", "quantity": 1}]},
 {"name": "Subtotal of the example cart is 90", "kind": "value", "expr": "cartSubtotal(cart, PRODUCTS)", "expect": 90},
 {"name": "Subtotal with Product C", "kind": "value", "expr": "cartSubtotal([{ id: 'C', quantity: 3 }], PRODUCTS)", "expect": 45, "hidden": True},
]
# findProduct undefined: JSON null != undefined; use a check instead
S3_TESTS[1] = {"name": "findProduct returns undefined for an unknown id", "kind": "check", "code": "return findProduct(PRODUCTS, 'Z') === undefined", "expectText": "findProduct(PRODUCTS, 'Z') === undefined", "hidden": True}

# ---------------------------------------------------------------- stage 4 (worker) and the shared logic module
CART_LOGIC_V4 = '''
// cart.js · pure functions: they never change their inputs, they return new values.
function roundMoney(amount) {
  return Math.round(amount * 100) / 100;
}

function addItem(cart, id, quantity = 1) {
  const existing = cart.find((item) => item.id === id);
  if (existing) {
    return cart.map((item) => (item.id === id ? { ...item, quantity: item.quantity + quantity } : item));
  }
  return [...cart, { id, quantity }];
}

function removeItem(cart, id) {
  return cart.filter((item) => item.id !== id);
}

function setQuantity(cart, id, quantity) {
  if (quantity <= 0) return removeItem(cart, id);
  return cart.map((item) => (item.id === id ? { ...item, quantity } : item));
}

function lineItems(cart, products) {
  return cart
    .filter((item) => item.quantity > 0)
    .map((item) => {
      const product = products.find((p) => p.id === item.id);
      return { id: item.id, name: product.name, price: product.price, quantity: item.quantity, total: roundMoney(product.price * item.quantity) };
    });
}

const DISCOUNT_CODES = { SAVE10: 10 };

function totals(cart, products, discountCode = "", taxRate = 0.1) {
  const lines = lineItems(cart, products);
  const subtotal = roundMoney(lines.reduce((sum, line) => sum + line.total, 0));
  const percent = DISCOUNT_CODES[discountCode] || 0;
  const discount = roundMoney(subtotal * percent / 100);
  const tax = roundMoney((subtotal - discount) * taxRate);
  const total = roundMoney(subtotal - discount + tax);
  return { lines, subtotal, discount, tax, total };
}
'''
S4_MAIN = '''
let cart = [];
cart = addItem(cart, "A");
cart = addItem(cart, "A");
cart = addItem(cart, "B");
const summary = totals(cart, PRODUCTS, "SAVE10");
console.table(summary.lines);
console.log("Subtotal:", summary.subtotal, "Discount:", summary.discount, "Tax:", summary.tax, "Total:", summary.total);
'''
S4_COMPLETE = d("// Stage 4 · Array transformations (map, filter, find, reduce)\n" + PRODUCTS_JS + CART_LOGIC_V4 + S4_MAIN)
S4_STARTER = d("// Stage 4 · Array transformations (map, filter, find, reduce)\n" + PRODUCTS_JS + '''
function roundMoney(amount) {
  return Math.round(amount * 100) / 100;
}

function addItem(cart, id, quantity = 1) {
  // TODO: return a NEW array. If the id exists, map it to a copy with a larger quantity;
  // otherwise return [...cart, { id, quantity }]. Do not change the original cart.
}

function removeItem(cart, id) {
  // TODO: return a new array without the item (use filter)
}

function setQuantity(cart, id, quantity) {
  if (quantity <= 0) return removeItem(cart, id);
  return cart.map((item) => (item.id === id ? { ...item, quantity } : item));
}

function lineItems(cart, products) {
  // TODO: filter out zero quantities, then map each item to
  // { id, name, price, quantity, total } using products.find(...)
}

const DISCOUNT_CODES = { SAVE10: 10 };

function totals(cart, products, discountCode = "", taxRate = 0.1) {
  const lines = lineItems(cart, products);
  // TODO: subtotal = reduce over lines adding line.total (rounded)
  const subtotal = 0;
  const percent = DISCOUNT_CODES[discountCode] || 0;
  const discount = roundMoney(subtotal * percent / 100);
  const tax = roundMoney((subtotal - discount) * taxRate);
  const total = roundMoney(subtotal - discount + tax);
  return { lines, subtotal, discount, tax, total };
}
''' + S4_MAIN)
S4_TESTS = [
 {"name": "addItem returns a new array and leaves the original unchanged", "kind": "check", "code": "const original = [{ id: 'A', quantity: 1 }]; const next = addItem(original, 'A'); return next !== original && original[0].quantity === 1 && next[0].quantity === 2", "expectText": "original unchanged, new array has quantity 2"},
 {"name": "removeItem removes only the chosen product", "kind": "value", "expr": "removeItem([{ id: 'A', quantity: 2 }, { id: 'B', quantity: 1 }], 'A')", "expect": [{"id": "B", "quantity": 1}]},
 {"name": "lineItems builds named lines with totals", "kind": "value", "expr": "lineItems([{ id: 'C', quantity: 3 }], PRODUCTS)", "expect": [{"id": "C", "name": "Product C", "price": 15, "quantity": 3, "total": 45}]},
 {"name": "lineItems skips zero quantities", "kind": "value", "expr": "lineItems([{ id: 'A', quantity: 0 }], PRODUCTS)", "expect": [], "hidden": True},
 {"name": "totals with SAVE10 matches Stage 1", "kind": "value", "expr": "(({ subtotal, discount, tax, total }) => ({ subtotal, discount, tax, total }))(totals(cart, PRODUCTS, 'SAVE10'))", "expect": {"subtotal": 90, "discount": 9, "tax": 8.1, "total": 89.1}},
 {"name": "An unknown code gives no discount", "kind": "value", "expr": "totals(cart, PRODUCTS, 'FREE').discount", "expect": 0, "hidden": True},
]

# ---------------------------------------------------------------- DOM stages: shared files
INDEX_5 = d('''
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Shopping Cart</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <main class="cart-app">
    <h1>Shopping Cart</h1>
    <section aria-labelledby="products-h">
      <h2 id="products-h">Products</h2>
      <ul id="product-list" class="products"></ul>
    </section>
    <section aria-labelledby="cart-h">
      <h2 id="cart-h">Your cart</h2>
      <table class="cart">
        <thead><tr><th scope="col">Product</th><th scope="col">Price</th><th scope="col">Qty</th><th scope="col">Line total</th><th scope="col"><span class="visually-hidden">Actions</span></th></tr></thead>
        <tbody id="cart-lines"></tbody>
      </table>
      <p id="empty" hidden>Your cart is empty.</p>
      __CODE_FORM__
      <dl class="summary">
        <dt>Subtotal</dt><dd id="subtotal">$0.00</dd>
        <dt>Discount</dt><dd id="discount">$0.00</dd>
        <dt>Tax (10%)</dt><dd id="tax">$0.00</dd>
        <dt>Total</dt><dd id="total">$0.00</dd>
      </dl>
      <p id="message" role="status" aria-live="polite"></p>
    </section>
  </main>
  <script src="products.js"></script>
  <script src="cart.js"></script>
  <script src="app.js"></script>
</body>
</html>
''')
CODE_FORM = '''<form id="code-form" class="code-form">
        <label for="code">Discount code</label>
        <input id="code" name="code" autocomplete="off" placeholder="SAVE10">
        <button type="submit">Apply</button>
      </form>'''
STYLE = d('''
.cart-app { max-width: 720px; margin: 0 auto; font: 16px/1.5 system-ui, sans-serif; color: #1b1f2a; }
h1 { font-size: 1.6rem; margin: .2em 0 .6em; }
h2 { font-size: 1.1rem; margin: 1em 0 .4em; }
.products { list-style: none; padding: 0; display: flex; gap: 8px; flex-wrap: wrap; }
.products li { border: 1px solid #d7dce5; border-radius: 10px; padding: 8px 12px; display: flex; gap: 10px; align-items: center; }
.cart { width: 100%; border-collapse: collapse; }
.cart th, .cart td { text-align: left; padding: 6px 8px; border-bottom: 1px solid #e3e7ee; }
.cart input { width: 4.5em; }
.summary { display: grid; grid-template-columns: 1fr auto; gap: 4px 16px; max-width: 300px; margin-left: auto; }
.summary dd { margin: 0; text-align: right; font-variant-numeric: tabular-nums; }
.summary dt:last-of-type, .summary dd:last-of-type { font-weight: 700; }
button { font: inherit; padding: 4px 10px; border-radius: 8px; border: 1px solid #b9c1cf; background: #fff; cursor: pointer; }
button:focus-visible, input:focus-visible { outline: 3px solid #2f5bd3; outline-offset: 2px; }
.code-form { display: flex; gap: 8px; align-items: center; margin: 12px 0; flex-wrap: wrap; }
.error { color: #b3261e; }
.visually-hidden { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
''')

def money_helpers():
    return '''
function formatMoney(amount) {
  return "$" + amount.toFixed(2);
}
'''

APP_5 = d('''
// Stage 5 · DOM rendering: build the page from data with createElement and textContent.
''' + money_helpers() + '''
let cart = [{ id: "A", quantity: 2 }, { id: "B", quantity: 1 }];

function renderProducts(products) {
  const list = document.querySelector("#product-list");
  list.replaceChildren();
  for (const product of products) {
    const li = document.createElement("li");
    li.textContent = product.name + " · " + formatMoney(product.price);
    list.append(li);
  }
}

function renderCart(cart, products) {
  const summary = totals(cart, products, "", 0.1);
  const body = document.querySelector("#cart-lines");
  body.replaceChildren();
  for (const line of summary.lines) {
    const row = document.createElement("tr");
    for (const text of [line.name, formatMoney(line.price), String(line.quantity), formatMoney(line.total), ""]) {
      const cell = document.createElement("td");
      cell.textContent = text;
      row.append(cell);
    }
    body.append(row);
  }
  document.querySelector("#empty").hidden = summary.lines.length > 0;
  document.querySelector("#subtotal").textContent = formatMoney(summary.subtotal);
  document.querySelector("#discount").textContent = formatMoney(summary.discount);
  document.querySelector("#tax").textContent = formatMoney(summary.tax);
  document.querySelector("#total").textContent = formatMoney(summary.total);
}

renderProducts(PRODUCTS);
renderCart(cart, PRODUCTS);
console.log("Rendered", cart.length, "cart lines");
''')
APP_5_STARTER = d('''
// Stage 5 · DOM rendering: build the page from data with createElement and textContent.
''' + money_helpers() + '''
let cart = [{ id: "A", quantity: 2 }, { id: "B", quantity: 1 }];

function renderProducts(products) {
  const list = document.querySelector("#product-list");
  list.replaceChildren();
  for (const product of products) {
    const li = document.createElement("li");
    li.textContent = product.name + " · " + formatMoney(product.price);
    list.append(li);
  }
}

function renderCart(cart, products) {
  const summary = totals(cart, products, "", 0.1);
  const body = document.querySelector("#cart-lines");
  body.replaceChildren();
  // TODO 1: for each line in summary.lines, create a <tr> with five <td> cells:
  //         name, formatted price, quantity, formatted line total, and an empty cell.
  //         Use textContent (never innerHTML) for the cell text.
  document.querySelector("#empty").hidden = summary.lines.length > 0;
  // TODO 2: write the four formatted amounts into #subtotal, #discount, #tax and #total
}

renderProducts(PRODUCTS);
renderCart(cart, PRODUCTS);
console.log("Rendered", cart.length, "cart lines");
''')
S5_TESTS = [
 {"name": "Shows three products", "kind": "check", "code": "return document.querySelectorAll('#product-list li').length === 3", "expectText": "3 product list items"},
 {"name": "Renders two cart rows", "kind": "check", "code": "return document.querySelectorAll('#cart-lines tr').length === 2", "expectText": "2 rows in the cart table"},
 {"name": "First row shows Product A × 2 = $50.00", "kind": "check", "code": "const c = [...document.querySelectorAll('#cart-lines tr:first-child td')].map((td) => td.textContent); return c[0] === 'Product A' && c[2] === '2' && c[3] === '$50.00'", "expectText": "Product A | $25.00 | 2 | $50.00"},
 {"name": "Summary shows subtotal $90.00 and total $99.00", "kind": "check", "code": "return document.querySelector('#subtotal').textContent === '$90.00' && document.querySelector('#total').textContent === '$99.00'", "expectText": "#subtotal $90.00, #total $99.00 (no discount code at this stage)"},
 {"name": "Uses textContent, not innerHTML, for cart text", "kind": "check", "code": "return !/innerHTML\\s*=/.test(__jspa.source)", "expectText": "no innerHTML assignments in the code"},
]

# stage 6: events
APP_6 = d('''
// Stage 6 · Event handling: buttons and inputs change the cart, then the page is rendered again.
''' + money_helpers() + '''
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
document.querySelector("#product-list").addEventListener("click", (event) => {
  const id = event.target.dataset.add;
  if (!id) return;
  cart = addItem(cart, id);
  renderCart(cart, PRODUCTS);
});
document.querySelector("#cart-lines").addEventListener("click", (event) => {
  const id = event.target.dataset.remove;
  if (!id) return;
  cart = removeItem(cart, id);
  renderCart(cart, PRODUCTS);
});
document.querySelector("#cart-lines").addEventListener("change", (event) => {
  const id = event.target.dataset.qty;
  if (!id) return;
  cart = setQuantity(cart, id, Number(event.target.value));
  renderCart(cart, PRODUCTS);
});

renderProducts(PRODUCTS);
renderCart(cart, PRODUCTS);
''')
APP_6_STARTER = APP_6.replace('''document.querySelector("#product-list").addEventListener("click", (event) => {
  const id = event.target.dataset.add;
  if (!id) return;
  cart = addItem(cart, id);
  renderCart(cart, PRODUCTS);
});
document.querySelector("#cart-lines").addEventListener("click", (event) => {
  const id = event.target.dataset.remove;
  if (!id) return;
  cart = removeItem(cart, id);
  renderCart(cart, PRODUCTS);
});''', '''// TODO 1: listen for "click" on #product-list. If event.target.dataset.add holds an id,
//         set cart = addItem(cart, id) and render the cart again.
// TODO 2: listen for "click" on #cart-lines. If event.target.dataset.remove holds an id,
//         set cart = removeItem(cart, id) and render again.''')
assert APP_6_STARTER != APP_6
UI = {
 "addA": "document.querySelector('[data-add=\"A\"]').click()",
 "addB": "document.querySelector('[data-add=\"B\"]').click()",
 "txt": "(s) => document.querySelector(s).textContent",
}
S6_TESTS = [
 {"name": "The cart starts empty", "kind": "check", "code": "return document.querySelectorAll('#cart-lines tr').length === 0 && !document.querySelector('#empty').hidden", "expectText": "no rows, the empty message is visible"},
 {"name": "Clicking Add twice on Product A and once on B gives subtotal $90.00", "kind": "check", "code": UI["addA"] + "; " + UI["addA"] + "; " + UI["addB"] + "; return document.querySelector('#subtotal').textContent === '$90.00' && document.querySelectorAll('#cart-lines tr').length === 2", "expectText": "2 rows, #subtotal $90.00"},
 {"name": "Changing the quantity of A to 3 updates the line total", "kind": "check", "code": "const i = document.querySelector('[data-qty=\"A\"]'); i.value = '3'; i.dispatchEvent(new Event('change', { bubbles: true })); return document.querySelector('#subtotal').textContent === '$115.00'", "expectText": "#subtotal $115.00"},
 {"name": "Remove deletes the Product B line", "kind": "check", "code": "document.querySelector('[data-remove=\"B\"]').click(); return document.querySelectorAll('#cart-lines tr').length === 1 && document.querySelector('#subtotal').textContent === '$75.00'", "expectText": "1 row, #subtotal $75.00"},
]

# stage 7: state
STATE_APP = '''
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
'''
RENDER_STATE = '''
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
'''
EVENTS_7 = '''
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
'''
APP_7 = d("// Stage 7 · Application state\n" + money_helpers() + STATE_APP + RENDER_STATE + EVENTS_7)
APP_7_STARTER = d("// Stage 7 · Application state\n" + money_helpers() + STATE_APP.replace('''    case "add": return { ...state, cart: addItem(state.cart, action.id) };
    case "remove": return { ...state, cart: removeItem(state.cart, action.id) };
    case "quantity": return { ...state, cart: setQuantity(state.cart, action.id, action.quantity) };
    case "code": return { ...state, discountCode: action.code };''', '''    case "add": return { ...state, cart: addItem(state.cart, action.id) };
    // TODO: handle "remove", "quantity" and "code" actions.
    // Each case returns a NEW state object: { ...state, cart: ... } or { ...state, discountCode: ... }''') + RENDER_STATE + EVENTS_7)
S7_TESTS = [
 {"name": "Adding products updates state.cart", "kind": "check", "code": UI["addA"] + "; " + UI["addA"] + "; " + UI["addB"] + "; return JSON.stringify(state.cart) === JSON.stringify([{ id: 'A', quantity: 2 }, { id: 'B', quantity: 1 }])", "expectText": "state.cart is [{id: \"A\", quantity: 2}, {id: \"B\", quantity: 1}]"},
 {"name": "Applying SAVE10 stores the code and shows the discount", "kind": "check", "code": "document.querySelector('#code').value = 'save10'; document.querySelector('#code-form').requestSubmit(); return state.discountCode === 'SAVE10' && document.querySelector('#discount').textContent === '$9.00' && document.querySelector('#total').textContent === '$89.10'", "expectText": "state.discountCode SAVE10, #discount $9.00, #total $89.10"},
 {"name": "Removing B changes state and the page together", "kind": "check", "code": "document.querySelector('[data-remove=\"B\"]').click(); return state.cart.length === 1 && document.querySelectorAll('#cart-lines tr').length === 1", "expectText": "1 item in state and 1 row on the page"},
 {"name": "Each update creates a new state object", "kind": "check", "code": "const before = state; " + UI["addB"] + "; return before !== state && before.cart.length === 1", "expectText": "the previous state object is unchanged"},
]

# stage 8: validation
VALIDATION = '''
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
'''
EVENTS_8 = '''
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
'''
APP_8 = d("// Stage 8 · Input validation\n" + money_helpers() + STATE_APP + VALIDATION + RENDER_STATE + EVENTS_8 + "\nrenderProducts(state.products);\nrender(state);\n")
APP_8_STARTER = d("// Stage 8 · Input validation\n" + money_helpers() + STATE_APP + '''
// Input validation: quantities must be whole numbers from 0 to 99; codes must be known.
function parseQuantity(text) {
  // TODO: return { ok: false, error: "Enter a whole number." } for empty or non-integer text,
  //       { ok: false, error: "Quantity must be between 0 and 99." } outside 0–99,
  //       otherwise { ok: true, value }.
  return { ok: true, value: Number(text) };
}

function checkCode(code) {
  // TODO: "" is allowed (no code). Unknown codes return
  //       { ok: false, error: "Unknown discount code: " + code }.
  return { ok: true, code };
}

function showMessage(text, isError) {
  const el = document.querySelector("#message");
  el.textContent = text;
  el.className = isError ? "error" : "";
}
''' + RENDER_STATE + EVENTS_8 + "\nrenderProducts(state.products);\nrender(state);\n")
S8_TESTS = [
 {"name": "parseQuantity accepts 3", "kind": "value", "expr": "parseQuantity('3')", "expect": {"ok": True, "value": 3}},
 {"name": "parseQuantity rejects 2.5", "kind": "value", "expr": "parseQuantity('2.5').ok", "expect": False},
 {"name": "parseQuantity rejects an empty field", "kind": "value", "expr": "parseQuantity('  ').ok", "expect": False, "hidden": True},
 {"name": "parseQuantity rejects 100 (boundary)", "kind": "value", "expr": "parseQuantity('100').ok", "expect": False},
 {"name": "parseQuantity accepts 99 and 0 (boundaries)", "kind": "value", "expr": "[parseQuantity('99').ok, parseQuantity('0').ok]", "expect": [True, True], "hidden": True},
 {"name": "An unknown code shows an error and keeps the total", "kind": "check", "code": UI["addA"] + "; document.querySelector('#code').value = 'FREE'; document.querySelector('#code-form').requestSubmit(); return document.querySelector('#message').textContent === 'Unknown discount code: FREE' && state.discountCode === ''", "expectText": "#message shows the error, state.discountCode stays empty"},
 {"name": "An invalid quantity is rejected without changing state", "kind": "check", "code": "const i = document.querySelector('[data-qty=\"A\"]'); i.value = '-4'; i.dispatchEvent(new Event('change', { bubbles: true })); return state.cart[0].quantity === 1 && document.querySelector('#message').className === 'error'", "expectText": "quantity stays 1, error message shown"},
]

# stage 9: persistence
PERSIST = '''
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
'''
STATE_APP_9 = STATE_APP.replace('let state = { products: PRODUCTS, cart: [], discountCode: "", taxRate: 0.1 };', 'let state = loadState({ products: PRODUCTS, cart: [], discountCode: "", taxRate: 0.1 });').replace('''  state = reducer(state, action);
  render(state);''', '''  state = reducer(state, action);
  saveState(state);
  render(state);''')
APP_9 = d("// Stage 9 · Browser persistence\n" + money_helpers() + PERSIST + STATE_APP_9 + VALIDATION + RENDER_STATE + EVENTS_8 + "\ndocument.querySelector(\"#code\").value = state.discountCode;\nrenderProducts(state.products);\nrender(state);\n")
APP_9_STARTER = d("// Stage 9 · Browser persistence\n" + money_helpers() + '''
// Persistence: the cart and discount code are saved after every change and restored on load.
const STORAGE_KEY = "jspa-cart-v1";

function saveState(state) {
  // TODO: store { cart: state.cart, discountCode: state.discountCode } as JSON under STORAGE_KEY
}

function loadState(defaults) {
  // TODO: read STORAGE_KEY, parse it inside try/catch, keep only valid items
  //       (known product ids, whole quantities from 1 to 99) and a known code.
  //       Return defaults when nothing valid is stored.
  return defaults;
}
''' + STATE_APP_9 + VALIDATION + RENDER_STATE + EVENTS_8 + "\ndocument.querySelector(\"#code\").value = state.discountCode;\nrenderProducts(state.products);\nrender(state);\n")
S9_TESTS = [
 {"name": "Adding a product saves the cart as JSON", "kind": "check", "code": UI["addA"] + "; const saved = JSON.parse(localStorage.getItem('jspa-cart-v1')); return Array.isArray(saved.cart) && saved.cart.some((i) => i.id === 'A')", "expectText": "localStorage['jspa-cart-v1'].cart contains Product A"},
 {"name": "loadState restores a saved cart", "kind": "check", "code": "localStorage.setItem('jspa-cart-v1', JSON.stringify({ cart: [{ id: 'C', quantity: 3 }], discountCode: 'SAVE10' })); const s = loadState({ products: PRODUCTS, cart: [], discountCode: '', taxRate: 0.1 }); return s.cart.length === 1 && s.cart[0].id === 'C' && s.discountCode === 'SAVE10'", "expectText": "cart [{id: \"C\", quantity: 3}], code SAVE10"},
 {"name": "Corrupted storage falls back to an empty cart", "kind": "check", "code": "localStorage.setItem('jspa-cart-v1', '{not json'); return loadState({ products: PRODUCTS, cart: [], discountCode: '', taxRate: 0.1 }).cart.length === 0", "expectText": "no crash, empty cart"},
 {"name": "Invalid stored items are dropped", "kind": "check", "code": "localStorage.setItem('jspa-cart-v1', JSON.stringify({ cart: [{ id: 'Z', quantity: 1 }, { id: 'A', quantity: -2 }, { id: 'B', quantity: 2 }] })); const s = loadState({ products: PRODUCTS, cart: [], discountCode: '', taxRate: 0.1 }); return s.cart.length === 1 && s.cart[0].id === 'B'", "expectText": "only {id: \"B\", quantity: 2} is kept", "hidden": True},
]

# stage 10: testing — final logic file with exports, plus a test suite
CART_FINAL = d('''
// cart.js · Shopping cart logic (final version). Pure functions with no DOM access,
// so the same file runs in the browser and in Node.js tests.
function roundMoney(amount) {
  return Math.round(amount * 100) / 100;
}

function addItem(cart, id, quantity = 1) {
  const existing = cart.find((item) => item.id === id);
  if (existing) {
    return cart.map((item) => (item.id === id ? { ...item, quantity: Math.min(99, item.quantity + quantity) } : item));
  }
  return [...cart, { id, quantity }];
}

function removeItem(cart, id) {
  return cart.filter((item) => item.id !== id);
}

function setQuantity(cart, id, quantity) {
  if (!Number.isInteger(quantity) || quantity < 0 || quantity > 99) {
    throw new RangeError("Quantity must be a whole number from 0 to 99");
  }
  if (quantity === 0) return removeItem(cart, id);
  return cart.map((item) => (item.id === id ? { ...item, quantity } : item));
}

function lineItems(cart, products) {
  return cart
    .filter((item) => item.quantity > 0)
    .map((item) => {
      const product = products.find((p) => p.id === item.id);
      if (!product) throw new Error("Unknown product: " + item.id);
      return { id: item.id, name: product.name, price: product.price, quantity: item.quantity, total: roundMoney(product.price * item.quantity) };
    });
}

const DISCOUNT_CODES = { SAVE10: 10 };

function totals(cart, products, discountCode = "", taxRate = 0.1) {
  const lines = lineItems(cart, products);
  const subtotal = roundMoney(lines.reduce((sum, line) => sum + line.total, 0));
  const percent = DISCOUNT_CODES[discountCode] || 0;
  const discount = roundMoney(subtotal * percent / 100);
  const tax = roundMoney((subtotal - discount) * taxRate);
  const total = roundMoney(subtotal - discount + tax);
  return { lines, subtotal, discount, tax, total };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { roundMoney, addItem, removeItem, setQuantity, lineItems, totals, DISCOUNT_CODES };
}
''')
STAGE10_LOGIC_TESTS = [
 {"name": "Empty cart totals are all zero", "kind": "value", "expr": "(({ subtotal, discount, tax, total }) => ({ subtotal, discount, tax, total }))(totals([], PRODUCTS))", "expect": {"subtotal": 0, "discount": 0, "tax": 0, "total": 0}},
 {"name": "The reference cart: 2 × A + 1 × B with SAVE10", "kind": "value", "expr": "totals([{ id: 'A', quantity: 2 }, { id: 'B', quantity: 1 }], PRODUCTS, 'SAVE10').total", "expect": 89.1},
 {"name": "addItem merges lines for the same product", "kind": "value", "expr": "addItem(addItem([], 'C'), 'C', 2)", "expect": [{"id": "C", "quantity": 3}]},
 {"name": "addItem caps a line at 99 (boundary)", "kind": "value", "expr": "addItem([{ id: 'A', quantity: 98 }], 'A', 5)", "expect": [{"id": "A", "quantity": 99}]},
 {"name": "setQuantity(…, 0) removes the line", "kind": "value", "expr": "setQuantity([{ id: 'A', quantity: 2 }], 'A', 0)", "expect": []},
 {"name": "setQuantity rejects 100", "kind": "throws", "expr": "setQuantity([{ id: 'A', quantity: 2 }], 'A', 100)", "errorName": "RangeError"},
 {"name": "setQuantity rejects 1.5", "kind": "throws", "expr": "setQuantity([{ id: 'A', quantity: 2 }], 'A', 1.5)", "errorName": "RangeError", "hidden": True},
 {"name": "Unknown codes give no discount", "kind": "value", "expr": "totals([{ id: 'A', quantity: 1 }], PRODUCTS, 'save10').discount", "expect": 0},
 {"name": "Money is rounded to cents", "kind": "value", "expr": "totals([{ id: 'X', quantity: 3 }], [{ id: 'X', name: 'X', price: 0.1 }], '', 0).total", "expect": 0.3},
 {"name": "Unknown product ids throw a clear error", "kind": "throws", "expr": "lineItems([{ id: 'Z', quantity: 1 }], PRODUCTS)", "errorName": "Error", "hidden": True},
 {"name": "Inputs are never mutated", "kind": "check", "code": "const c = [{ id: 'A', quantity: 1 }]; const frozen = JSON.stringify(c); addItem(c, 'A'); removeItem(c, 'A'); setQuantity(c, 'A', 5); totals(c, PRODUCTS, 'SAVE10'); return JSON.stringify(c) === frozen", "expectText": "the original cart is unchanged after every function"},
 {"name": "Changing a product price changes the totals", "kind": "value", "expr": "totals([{ id: 'A', quantity: 2 }], [{ id: 'A', name: 'Product A', price: 30 }]).subtotal", "expect": 60, "hidden": True},
]
STAGE10_UI_TESTS = [
 {"name": "Acceptance: add 2 × A and 1 × B, apply SAVE10, total $89.10", "kind": "check", "code": "localStorage.clear(); state = { ...state, cart: [], discountCode: '' }; render(state); " + UI["addA"] + "; " + UI["addA"] + "; " + UI["addB"] + "; document.querySelector('#code').value = 'SAVE10'; document.querySelector('#code-form').requestSubmit(); const t = " + UI["txt"] + "; return t('#subtotal') === '$90.00' && t('#discount') === '$9.00' && t('#tax') === '$8.10' && t('#total') === '$89.10'", "expectText": "$90.00 / $9.00 / $8.10 / $89.10"},
 {"name": "Acceptance: invalid quantity shows an accessible error", "kind": "check", "code": "const i = document.querySelector('[data-qty=\"A\"]'); i.value = 'abc'; i.dispatchEvent(new Event('change', { bubbles: true })); const m = document.querySelector('#message'); return m.getAttribute('role') === 'status' && m.textContent === 'Enter a whole number.' && i.getAttribute('aria-invalid') === 'true'", "expectText": "role=status message and aria-invalid on the field"},
 {"name": "Acceptance: the cart is saved for the next visit", "kind": "check", "code": "return JSON.parse(localStorage.getItem('jspa-cart-v1')).cart.length === 2", "expectText": "2 saved cart lines"},
 {"name": "Acceptance: product names are rendered as text, not HTML", "kind": "check", "code": "state = { ...state, products: [{ id: 'A', name: '<img src=x onerror=window.__xss=1>', price: 1 }], cart: [{ id: 'A', quantity: 1 }] }; render(state); return document.querySelector('#cart-lines td').textContent.startsWith('<img') && !document.querySelector('#cart-lines img') && !window.__xss", "expectText": "the name appears as literal text; no <img> element is created"},
]
APP_10 = APP_9.replace("// Stage 9 · Browser persistence", "// Stage 10 · Automated testing: the UI is unchanged from Stage 9; cart.js gained boundary checks and tests.")

NODE_TEST = d('''
// Run with: node --test
// Uses only Node's built-in test runner (Node 18+). No dependencies.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const cart = require(path.join(__dirname, "../solution/cart.js"));
const PRODUCTS = require(path.join(__dirname, "../sample-data/products.json"));

test("reference cart with SAVE10 totals 89.10", () => {
  const t = cart.totals([{ id: "A", quantity: 2 }, { id: "B", quantity: 1 }], PRODUCTS, "SAVE10");
  assert.deepEqual({ subtotal: t.subtotal, discount: t.discount, tax: t.tax, total: t.total }, { subtotal: 90, discount: 9, tax: 8.1, total: 89.1 });
});
test("empty cart totals are zero", () => {
  assert.equal(cart.totals([], PRODUCTS).total, 0);
});
test("addItem merges and caps at 99", () => {
  assert.deepEqual(cart.addItem([{ id: "A", quantity: 98 }], "A", 5), [{ id: "A", quantity: 99 }]);
});
test("setQuantity validates its input", () => {
  assert.throws(() => cart.setQuantity([{ id: "A", quantity: 1 }], "A", 100), RangeError);
  assert.throws(() => cart.setQuantity([{ id: "A", quantity: 1 }], "A", 1.5), RangeError);
  assert.deepEqual(cart.setQuantity([{ id: "A", quantity: 1 }], "A", 0), []);
});
test("functions never mutate their inputs", () => {
  const c = [{ id: "A", quantity: 1 }];
  const before = JSON.stringify(c);
  cart.addItem(c, "A"); cart.removeItem(c, "A"); cart.setQuantity(c, "A", 4); cart.totals(c, PRODUCTS, "SAVE10");
  assert.equal(JSON.stringify(c), before);
});
test("unknown discount codes are ignored", () => {
  assert.equal(cart.totals([{ id: "A", quantity: 1 }], PRODUCTS, "FREE").discount, 0);
});
''')

def stage_files_dom(app_js, cart_js, code_form=True):
    html = INDEX_5.replace("__CODE_FORM__", CODE_FORM if code_form else "")
    html = "\n".join(l for l in html.split("\n") if l.strip() != "") + "\n"
    return {"index.html": html, "style.css": STYLE, "products.js": PRODUCTS_JS, "cart.js": cart_js, "app.js": app_js}

CART_V4_FILE = d("// cart.js · Shopping cart logic from Stage 4 (pure functions).\n" + CART_LOGIC_V4)

STAGES = [
 dict(n=1, slug="variables-and-calculations", title="Variables and calculations", env="worker", lessons=["lesson-006", "lesson-008"], level=1, goal="Calculate the subtotal, discount, tax and total for a fixed cart using variables and arithmetic.", concepts=["const", "arithmetic", "operator precedence"],
      steps=["Read the prices and quantities.", "Calculate the subtotal from each price × quantity.", "Apply the 10% SAVE10 discount, then 10% tax on what is left.", "Run Tests: the reference cart (2 × A, 1 × B) must total 89.1."],
      starter={"main.js": S1_STARTER}, complete={"main.js": S1_COMPLETE}, tests=S1_TESTS),
 dict(n=2, slug="functions", title="Functions", env="worker", lessons=["lesson-021", "lesson-023"], level=1, goal="Move each calculation into a named function so it can be reused and tested.", concepts=["function declarations", "parameters", "return values", "rounding money"],
      steps=["Implement lineTotal, discountAmount, taxAmount and cartTotal.", "Use roundMoney so amounts are rounded to cents.", "Run Tests, including extra cases with other values."],
      starter={"main.js": S2_STARTER}, complete={"main.js": S2_COMPLETE}, tests=S2_TESTS),
 dict(n=3, slug="arrays-and-objects", title="Arrays and objects", env="worker", lessons=["lesson-026", "lesson-036"], level=2, goal="Represent products and cart lines as objects in arrays, so the cart can hold any products.", concepts=["arrays", "objects", "for...of"],
      steps=["Implement findProduct with a loop.", "Implement addItem so adding the same product twice increases its quantity.", "Implement cartSubtotal.", "Run Tests."],
      starter={"main.js": S3_STARTER}, complete={"main.js": S3_COMPLETE}, tests=S3_TESTS),
 dict(n=4, slug="array-transformations", title="Array transformations", env="worker", lessons=["lesson-032", "lesson-033", "lesson-034"], level=2, goal="Rewrite the cart logic as pure functions with map, filter, find and reduce.", concepts=["map", "filter", "reduce", "immutability"],
      steps=["Make addItem and removeItem return new arrays without changing the original.", "Build lineItems with filter and map.", "Calculate the subtotal with reduce.", "Run Tests: the totals must match Stage 1."],
      starter={"main.js": S4_STARTER}, complete={"main.js": S4_COMPLETE}, tests=S4_TESTS),
 dict(n=5, slug="dom-rendering", title="DOM rendering", env="dom", lessons=["lesson-053", "lesson-054"], level=3, goal="Show the products and the cart on a web page, built from data with createElement and textContent.", concepts=["DOM", "createElement", "textContent"], scripts=["products.js", "cart.js", "app.js"],
      steps=["Open app.js and complete renderCart.", "Create one table row per cart line, using textContent for every cell.", "Write the four summary amounts.", "Run the app and the tests."],
      starter=stage_files_dom(APP_5_STARTER, CART_V4_FILE, False), complete=stage_files_dom(APP_5, CART_V4_FILE, False), tests=S5_TESTS),
 dict(n=6, slug="event-handling", title="Event handling", env="dom", lessons=["lesson-056", "lesson-059"], level=3, goal="Let the user add, remove and change quantities with buttons and inputs.", concepts=["addEventListener", "event delegation", "data attributes"], scripts=["products.js", "cart.js", "app.js"],
      steps=["Add a click listener on the product list that adds the clicked product.", "Add a click listener on the cart table that removes a line.", "Run the app, click the buttons and watch the totals change.", "Run Tests."],
      starter=stage_files_dom(APP_6_STARTER, CART_V4_FILE, False), complete=stage_files_dom(APP_6, CART_V4_FILE, False), tests=S6_TESTS),
 dict(n=7, slug="application-state", title="Application state", env="dom", lessons=["lesson-066", "lesson-067"], level=3, inspect="state", goal="Keep everything the page shows in one state object and change it only through actions.", concepts=["state", "reducer", "render(state)"], scripts=["products.js", "cart.js", "app.js"],
      steps=["Complete the reducer for remove, quantity and code actions.", "Each case returns a new state object.", "Open the State Inspector, click Add and watch state change.", "Run Tests."],
      starter=stage_files_dom(APP_7_STARTER, CART_V4_FILE), complete=stage_files_dom(APP_7, CART_V4_FILE), tests=S7_TESTS),
 dict(n=8, slug="input-validation", title="Input validation", env="dom", lessons=["lesson-063", "lesson-064", "lesson-065"], level=3, inspect="state", goal="Reject invalid quantities and unknown discount codes with clear, accessible messages.", concepts=["validation", "boundary values", "aria-live"], scripts=["products.js", "cart.js", "app.js"],
      steps=["Implement parseQuantity for whole numbers 0 to 99.", "Implement checkCode for known discount codes.", "Try typing -4, 2.5 and FREE in the app.", "Run Tests, including boundary cases."],
      starter=stage_files_dom(APP_8_STARTER, CART_V4_FILE), complete=stage_files_dom(APP_8, CART_V4_FILE), tests=S8_TESTS),
 dict(n=9, slug="browser-persistence", title="Browser persistence", env="dom", lessons=["lesson-068", "lesson-069"], level=3, inspect="state", storage=True, goal="Save the cart so it is still there after a reload, and survive corrupted data.", concepts=["localStorage", "JSON", "defensive loading"], scripts=["products.js", "cart.js", "app.js"],
      steps=["Implement saveState with JSON.stringify.", "Implement loadState with JSON.parse inside try/catch, keeping only valid items.", "Add items, press Reload Preview and check the cart is restored.", "Run Tests."],
      starter=stage_files_dom(APP_9_STARTER, CART_V4_FILE), complete=stage_files_dom(APP_9, CART_V4_FILE), tests=S9_TESTS),
 dict(n=10, slug="automated-testing", title="Automated testing", env="dom", lessons=["lesson-116", "lesson-120"], level=5, inspect="state", storage=True, goal="Protect the finished cart with unit tests for the logic and acceptance tests for the interface.", concepts=["unit tests", "boundary tests", "acceptance tests", "regression"], scripts=["products.js", "cart.js", "app.js"],
      steps=["Read cart.js: it now validates quantities and throws clear errors.", "Run the logic tests (they run in a worker against cart.js only).", "Run the acceptance tests against the whole page.", "Break a rule on purpose (for example remove the 99 cap) and watch a test fail: that is a regression test doing its job."],
      starter=stage_files_dom(APP_10, CART_V4_FILE), complete=stage_files_dom(APP_10, CART_FINAL), tests=STAGE10_UI_TESTS, logicTests=STAGE10_LOGIC_TESTS),
]

def write_project():
    import shutil
    if os.path.isdir(ROOT):
        for sub in ("checkpoints", "solution", "starter"):
            p = os.path.join(ROOT, sub)
            if os.path.isdir(p): shutil.rmtree(p)
    stages_meta = []
    for s in STAGES:
        sdir = "checkpoints/stage-%02d-%s" % (s["n"], s["slug"])
        for kind in ("starter", "complete"):
            for fn, txt in s[kind].items():
                w(os.path.join(ROOT, sdir, kind, fn), txt)
        tests = {"stage": s["n"], "runtime": s["env"], "tests": s["tests"]}
        if s.get("logicTests"): tests["logicTests"] = s["logicTests"]
        w(os.path.join(ROOT, sdir, "tests.json"), json.dumps(tests, indent=2))
        readme = "# Stage %d · %s\n\n%s\n\n**Runs in:** %s  \n**Builds on lessons:** %s  \n**Concepts:** %s\n\n## Steps\n\n%s\n\n## Files\n\n- `starter/`: where you begin this stage (TODO comments mark the work).\n- `complete/`: the finished stage. It is also the starting point of the next stage.\n- `tests.json`: the checks the website runs for this stage.\n\n%s\n" % (
            s["n"], s["title"], s["goal"], "browser page (open complete/index.html)" if s["env"] == "dom" else "any JavaScript console (browser or `node complete/main.js`)",
            ", ".join(s["lessons"]), ", ".join(s["concepts"]), "\n".join("%d. %s" % (i + 1, x) for i, x in enumerate(s["steps"])),
            "Open `complete/index.html` directly in a browser to run this stage without the website." if s["env"] == "dom" else "Run `node complete/main.js` to see the output.")
        w(os.path.join(ROOT, sdir, "README.md"), readme)
        m = {k: v for k, v in s.items() if k not in ("starter", "complete", "tests", "logicTests")}
        m.update({"dir": sdir, "starterFiles": sorted(s["starter"].keys()), "completeFiles": sorted(s["complete"].keys())})
        stages_meta.append(m)
    # starter = stage 1 starter; solution = stage 10 complete (generated copies, checked by the validator)
    for fn, txt in STAGES[0]["starter"].items(): w(os.path.join(ROOT, "starter", fn), txt)
    for fn, txt in STAGES[-1]["complete"].items(): w(os.path.join(ROOT, "solution", fn), txt)
    w(os.path.join(ROOT, "tests/cart.test.js"), NODE_TEST)
    w(os.path.join(ROOT, "tests/README.md"), "# Tests\n\n- `cart.test.js`: Node.js unit tests for `solution/cart.js`. Run `node --test` from this folder (Node 18 or later, no installation needed).\n- Each `checkpoints/stage-*/tests.json` file holds the checks the website runs for that stage. Stage 10 has both logic tests and page acceptance tests.\n")
    w(os.path.join(ROOT, "sample-data/products.json"), json.dumps([{"id": "A", "name": "Product A", "price": 25}, {"id": "B", "name": "Product B", "price": 40}, {"id": "C", "name": "Product C", "price": 15}], indent=2))
    project = {
     "id": "project-09", "title": "Shopping Cart Price Calculator", "level": 1, "runtime": "browser", "version": "1.0.0",
     "summary": "A shopping cart that grows with you: from three variables in Stage 1 to a validated, persistent, tested browser application in Stage 10.",
     "problem": "Online shops must calculate totals correctly every time: quantities change, discount codes are typed wrongly, customers reload the page, and one rounding mistake costs money. This project builds that cart step by step, keeping every stage as its own working version.",
     "recurring": "This is the academy's recurring example. Stages 1–2 fit Level 1; Stages 3–4 return in Level 2 (arrays and objects), Stages 5–9 in Level 3 (DOM, events, state, persistence) and Stage 10 in Level 5 (testing). Each stage links to the lessons it uses.",
     "requirements": ["Products A (25), B (40) and C (15) are editable data, not hard-coded in the logic.", "Users can add products, remove lines and change quantities.", "The discount code SAVE10 gives 10% off the subtotal; other codes are rejected with a message.", "Tax of 10% is charged on the discounted amount.", "Every amount is rounded to cents and shown as $0.00.", "Quantities must be whole numbers from 0 to 99; 0 removes the line.", "The cart and discount code survive a page reload.", "Product names and other data are rendered as text, never as HTML.", "All logic is covered by automated tests, including boundary cases."],
     "userStories": ["As a shopper, I want to add products and see the total update immediately, so I know what I will pay.", "As a shopper, I want to change a quantity or remove a product, so the cart matches what I need.", "As a shopper, I want to apply a discount code and be told clearly if it is not valid.", "As a shopper, I want my cart to still be there if I reload the page.", "As a developer, I want the price logic separate from the page and covered by tests, so I can change it safely."],
     "acceptance": ["Given 2 × Product A and 1 × Product B with SAVE10, the page shows subtotal $90.00, discount $9.00, tax $8.10 and total $89.10.", "Typing abc as a quantity shows 'Enter a whole number.' and leaves the cart unchanged.", "After a reload, the same cart lines and discount code are restored.", "A product name containing HTML is displayed as text."],
     "architecture": {"layers": [{"name": "Data", "file": "products.js", "role": "Product records (editable)."}, {"name": "Logic", "file": "cart.js", "role": "Pure functions: addItem, removeItem, setQuantity, lineItems, totals. No DOM access, so it runs in Node tests."}, {"name": "State", "file": "app.js", "role": "One state object, changed only by update(action) through reducer()."}, {"name": "Presentation", "file": "app.js", "role": "render(state) rebuilds the cart table and summary with textContent."}, {"name": "Persistence", "file": "app.js", "role": "saveState / loadState with JSON in localStorage (validated on load)."}], "flow": "User event → update(action) → reducer(state, action) → new state → saveState → render(state)"},
     "stages": stages_meta,
     "files": {"starter": sorted(STAGES[0]["starter"].keys()), "solution": sorted(STAGES[-1]["complete"].keys())},
     "tests": {"browser": "checkpoints/stage-*/tests.json", "node": "tests/cart.test.js"},
     "sampleData": ["sample-data/products.json"],
     "troubleshooting": [{"problem": "The total shows NaN.", "fix": "A quantity or price is not a number. Log the values; quantities from inputs are strings until you convert them with Number()."}, {"problem": "Clicking Add does nothing.", "fix": "Check that the listener is on #product-list and that the button has data-add. Log event.target to see what was clicked."}, {"problem": "The cart does not survive a reload on the website.", "fix": "Use the Reload Preview button: it keeps the sandbox's storage. Running again with Run App also keeps it; Clear Storage empties it."}, {"problem": "Opening index.html from disk shows a blank cart.", "fix": "Keep products.js, cart.js and app.js next to index.html: the page loads them with <script> tags in that order."}],
     "extensions": ["Add a second discount code, BULK20, that only applies when the subtotal is at least $100. Write the boundary tests first.", "Show a per-line discount when a product has 5 or more items, and keep the totals tests passing.", "Add an 'Undo last change' button by keeping a history of previous state objects."],
     "prompts": ["Context: I am building the academy's Shopping Cart (Stage 8, validation). Task: review my parseQuantity function for edge cases. Constraints: do not rewrite the function; list inputs I have not handled and the output each should produce. Expected behaviour: whole numbers 0–99 accepted, everything else rejected with a message. Testing: give each edge case as a test I can add to tests.json.", "Context: My cart total is $0.01 off for some carts. Task: help me find where rounding happens and whether it is applied consistently. Constraints: ask for my totals() function before suggesting changes. Expected behaviour: all amounts rounded to cents once per step. Testing: suggest two carts that would expose the problem.", "Context: I want to add BULK20 (20% off when the subtotal is at least $100). Task: help me plan the change with tests first. Constraints: keep cart.js free of DOM code; existing tests must still pass. Expected behaviour: boundary at exactly $100. Testing: list the tests to write before the implementation."],
     "readme": "README.md",
    }
    w(os.path.join(ROOT, "project.json"), json.dumps(project, indent=2, ensure_ascii=False))
    print("project-09 written:", len(STAGES), "stages")

if __name__ == "__main__":
    write_project()
