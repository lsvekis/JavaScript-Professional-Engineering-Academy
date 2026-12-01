const price = document.querySelector("#price");
const qty = document.querySelector("#qty");
const total = document.querySelector("#total");
const amount = Number(price.value) * Number(qty.value);
total.textContent = `Total: $${amount.toFixed(2)}`;
