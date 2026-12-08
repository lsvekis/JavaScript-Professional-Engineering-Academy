function createCart(owner) {
  const items = [];
  return { owner, items, add(name) { this.items.push(name); } };
}
const ada = createCart("ada");
const sam = createCart("sam");
ada.add("Lamp");
sam.add("Desk");
console.log("ada: " + ada.items.join(", "));
console.log("sam: " + sam.items.join(", "));
