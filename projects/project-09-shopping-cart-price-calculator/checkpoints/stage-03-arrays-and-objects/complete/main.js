// Stage 3 · Arrays and objects
// Products are records (objects) in a list (array). The cart lists product ids and quantities.
// Editable product data. Change a price here (or use the product editor on the website) and run again.
const PRODUCTS = [
  { id: "A", name: "Product A", price: 25 },
  { id: "B", name: "Product B", price: 40 },
  { id: "C", name: "Product C", price: 15 },
];

function roundMoney(amount) {
  return Math.round(amount * 100) / 100;
}

function findProduct(products, id) {
  for (const product of products) {
    if (product.id === id) return product;
  }
  return undefined;
}

function addItem(cart, id, quantity) {
  for (const item of cart) {
    if (item.id === id) {
      item.quantity += quantity;
      return cart;
    }
  }
  cart.push({ id: id, quantity: quantity });
  return cart;
}

function cartSubtotal(cart, products) {
  let sum = 0;
  for (const item of cart) {
    const product = findProduct(products, item.id);
    sum += product.price * item.quantity;
  }
  return roundMoney(sum);
}

const cart = [];
addItem(cart, "A", 1);
addItem(cart, "B", 1);
addItem(cart, "A", 1);
console.log(cart);
console.log("Subtotal:", cartSubtotal(cart, PRODUCTS));
