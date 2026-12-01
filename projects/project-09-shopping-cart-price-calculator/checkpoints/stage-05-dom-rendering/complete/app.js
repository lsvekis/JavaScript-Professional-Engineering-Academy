// Stage 5 · DOM rendering: build the page from data with createElement and textContent.

function formatMoney(amount) {
  return "$" + amount.toFixed(2);
}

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
