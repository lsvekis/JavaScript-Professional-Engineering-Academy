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
  // TODO 1: for each line in summary.lines, create a <tr> with five <td> cells:
  //         name, formatted price, quantity, formatted line total, and an empty cell.
  //         Use textContent (never innerHTML) for the cell text.
  document.querySelector("#empty").hidden = summary.lines.length > 0;
  // TODO 2: write the four formatted amounts into #subtotal, #discount, #tax and #total
}

renderProducts(PRODUCTS);
renderCart(cart, PRODUCTS);
console.log("Rendered", cart.length, "cart lines");
