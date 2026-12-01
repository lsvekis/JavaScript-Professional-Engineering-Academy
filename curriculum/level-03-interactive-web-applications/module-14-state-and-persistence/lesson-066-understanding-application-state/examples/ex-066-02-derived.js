const state = { items: [{ name: "Tea", price: 4 }, { name: "Mug", price: 12 }] };
const total = (s) => s.items.reduce((sum, i) => sum + i.price, 0);
console.log(total(state));
state.items.push({ name: "Spoon", price: 3 });
console.log(total(state));
document.querySelector("#total").textContent = "$" + total(state);
console.log(document.querySelector("#total").textContent);
