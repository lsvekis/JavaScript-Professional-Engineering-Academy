const cart = [{ name: "Tea", qty: 2 }, { name: "Cake", qty: 1 }];
const items = cart.reduce((n, line) => n + line.qty, 0);
const text = `${items} items: ${cart.map((l) => l.name).join(", ")}`;
document.querySelector("#summary").textContent = text;
console.log(document.querySelector("#summary").textContent);
