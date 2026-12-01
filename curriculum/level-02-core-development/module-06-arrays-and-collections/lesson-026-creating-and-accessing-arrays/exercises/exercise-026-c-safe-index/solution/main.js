const products = ["Lamp", "Rug", "Chair"];
function itemAt(list, index) {
  if (!Number.isInteger(index) || index < 0 || index >= list.length) return "No item";
  return list[index];
}
console.log(itemAt(products, 1));
console.log(itemAt(products, 3));
console.log(itemAt(products, -1));
