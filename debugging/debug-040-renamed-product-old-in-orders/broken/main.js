const products = [{ id: "p1", name: "Mug" }];
const orders = [{ id: "o1", lines: [{ productId: "p1", name: "Mug", qty: 2 }] }];
products[0].name = "Travel Mug";
function lineLabel(line) {
  return `${line.name} x${line.qty}`;
}
const label = lineLabel(orders[0].lines[0]);
console.log(label);
