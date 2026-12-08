// app.js · draws the inventory, the order list, the order detail with its actions and the sales report. You write this file.

const KEY = "jspa-shop";
const $ = (id) => document.querySelector("#" + id);
const usd = (cents) => new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" }).format(cents / 100);
let state = loadState();
let selectedId = state.orders[0].id;
const selected = () => state.orders.find((o) => o.id === selectedId);

// The inventory table.
function renderInventory() {
  const low = new Set(lowStock(state.products).map((p) => p.sku));
  $("inventory").replaceChildren(...state.products.map((p) => {
    const tr = document.createElement("tr");
    tr.dataset.sku = p.sku;
    const stock = document.createElement("td");
    stock.append(String(p.stock));
    if (low.has(p.sku)) stock.append(Object.assign(document.createElement("span"), { className: "badge", textContent: "Low stock" }));
    const b = Object.assign(document.createElement("button"), { type: "button", textContent: "Restock 10" });
    b.dataset.restock = p.sku;
    b.setAttribute("aria-label", "Restock 10 " + p.name);
    const action = document.createElement("td");
    action.append(b);
    tr.append(...[p.sku, p.name, usd(p.price)].map((v) => Object.assign(document.createElement("td"), { textContent: v })), stock, action);
    return tr;
  }));
}

// Restocking.
function bindInventory() {
  $("inventory").addEventListener("click", (event) => {
    const b = event.target.closest("[data-restock]");
    if (!b) return;
    state = { ...state, products: restock(state.products, b.dataset.restock, 10) };
    save();
    render();
  });
}

// The order list.
function renderOrders() {
  $("orders").replaceChildren(...state.orders.map((o) => {
    const li = document.createElement("li");
    const b = Object.assign(document.createElement("button"), { type: "button", textContent: o.id + " · " + o.customer + " · " + o.status + " · " + usd(priceOrder(o, state.products).total) });
    b.dataset.order = o.id;
    b.setAttribute("aria-current", String(o.id === selectedId));
    li.append(b);
    return li;
  }));
}

// The selected order.
function renderDetail() {
  const o = selected();
  const price = priceOrder(o, state.products);
  $("detail-meta").textContent = o.id + " · " + o.customer + " · " + o.date + " · " + o.status;
  $("promo").value = o.promo;
  $("promo").disabled = o.status !== "pending";
  $("lines").replaceChildren(...price.lines.map((l) => {
    const tr = document.createElement("tr");
    for (const v of [l.qty + " × " + l.name, usd(l.unit), usd(l.total)]) tr.append(Object.assign(document.createElement("td"), { textContent: v }));
    return tr;
  }));
  $("totals").replaceChildren(...[["Subtotal", usd(price.subtotal)], ["Discount", "−" + usd(price.discount)], ["Shipping", usd(price.shipping)], ["Tax", usd(price.tax)], ["Total", usd(price.total)]].flatMap(([k, v]) => [Object.assign(document.createElement("dt"), { textContent: k }), Object.assign(document.createElement("dd"), { textContent: v })]));
  renderActions(o);
}

// Choosing orders and promotions.
function bindOrders() {
  $("orders").addEventListener("click", (event) => {
    const b = event.target.closest("[data-order]");
    if (!b) return;
    selectedId = b.dataset.order;
    $("error").textContent = "";
    render();
  });
  $("promo").addEventListener("change", () => {
    state = { ...state, orders: state.orders.map((o) => (o.id === selectedId ? { ...o, promo: $("promo").value } : o)) };
    save();
    render();
  });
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
