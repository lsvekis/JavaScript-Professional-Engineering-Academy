const items = [{ name: "Pens", price: 3.25 }, { name: "Lamp", price: 24.99 }, { name: "Mug", price: 9.75 }];
function sortedByPrice(list) {
  return [...list].sort((a, b) => a.price - b.price);
}
const names = (list) => list.map((i) => i.name).join(", ");
const byPrice = sortedByPrice(items);
console.log("as entered: " + names(items));
console.log("by price: " + names(byPrice));
