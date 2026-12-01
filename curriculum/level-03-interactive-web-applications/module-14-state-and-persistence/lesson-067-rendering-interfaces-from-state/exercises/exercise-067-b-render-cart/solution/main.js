const state = { lines: [{ name: "Lamp", price: 30, qty: 2 }, { name: "Bulb", price: 5, qty: 3 }] };
function render() {
  const cell = (text) => Object.assign(document.createElement("td"), { textContent: text });
  document.querySelector("#rows").replaceChildren(...state.lines.map((l) => {
    const tr = document.createElement("tr");
    tr.append(cell(l.name), cell(l.price * l.qty));
    return tr;
  }));
  const total = state.lines.reduce((sum, l) => sum + l.price * l.qty, 0);
  document.querySelector("#total").textContent = "Total: $" + total;
}
render();
console.log(document.querySelector("#rows").children.length, document.querySelector("#total").textContent);
