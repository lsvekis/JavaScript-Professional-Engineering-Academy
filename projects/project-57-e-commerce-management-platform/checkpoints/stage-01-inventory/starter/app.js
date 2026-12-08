// app.js · draws the inventory, the order list, the order detail with its actions and the sales report. You write this file.

const KEY = "jspa-shop";
const $ = (id) => document.querySelector("#" + id);
const usd = (cents) => new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" }).format(cents / 100);
let state = loadState();
let selectedId = state.orders[0].id;
const selected = () => state.orders.find((o) => o.id === selectedId);

// The inventory table.
function renderInventory() {
  // TODO (stage 1): a row per product: sku, name, price, stock (+ a 'Low stock' badge), and a 'Restock 10' button (data-restock, aria-label naming the product)
}

// Restocking.
function bindInventory() {
  // TODO (stage 1): Restock buttons → state.products = restock(…, 10), save, render
}

// The order list.
function renderOrders() {
  // TODO (stage 2): a button per order 'o1001 · Ada Park · pending · $44.40' (data-order, aria-current on the selected one)
}

// The selected order.
function renderDetail() {
  // TODO (stage 2): #detail-meta '<id> · <customer> · <date> · <status>'; #promo value; a row per line 'qty × name', unit and total; #totals Subtotal, Discount (−), Shipping, Tax, Total; then renderActions(order)
}

// Choosing orders and promotions.
function bindOrders() {
  // TODO (stage 2): order buttons select an order; the promo select updates the selected (pending) order
}

// Buttons for the allowed status changes.
function renderActions(order) {
  // TODO (stage 3): #actions gets a button per allowed next status ('Mark paid', 'Mark shipped', …) with data-to
}

// Changing an order's status.
function bindActions() {
  // TODO (stage 3): action buttons → transition in try/catch; errors go to #error; success replaces the order and products, saves and renders
}

// The sales report.
function renderReport() {
  // TODO (stage 3): #report: Revenue, Orders counted, Average order, Best seller 'Gel pens (10)', and 'Pending', 'Paid', … counts
}

// Saves products and orders.
function save() {
  // TODO (stage 3): write state to KEY
}

// Loads saved products and orders.
function loadState() {
  // TODO (stage 3): parse KEY in try/catch; use it when products and orders are non-empty arrays; otherwise copies of PRODUCTS and ORDERS
  return { products: structuredClone(PRODUCTS), orders: structuredClone(ORDERS) };
}

function render() {
  renderInventory();
  renderOrders();
  renderDetail();
  renderReport();
}
bindInventory();
bindOrders();
bindActions();
render();
