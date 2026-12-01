const state = { lines: [{ name: "Lamp", price: 30, qty: 2 }, { name: "Bulb", price: 5, qty: 3 }] };
function render() {
  // TODO: one <tr> per line with two <td>: name and line total (price * qty)
  // and #total text "Total: $75"
}
render();
console.log(document.querySelector("#rows").children.length, document.querySelector("#total").textContent);
