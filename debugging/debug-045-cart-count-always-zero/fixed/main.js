const cart = new Map();
function add(name) {
  cart.set(name, (cart.get(name) ?? 0) + 1);
}
add("Mug");
add("Mug");
console.log(`Mug: ${cart.get("Mug")}`);
