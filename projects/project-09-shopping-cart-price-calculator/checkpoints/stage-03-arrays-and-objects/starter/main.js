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
  // TODO: loop over products and return the one whose id matches; otherwise return undefined
}

function addItem(cart, id, quantity) {
  // TODO: if the id is already in the cart, increase its quantity.
  // Otherwise push a new { id, quantity } object. Return the cart.
}

function cartSubtotal(cart, products) {
  // TODO: add price × quantity for every item in the cart, rounded to cents
}

const cart = [];
addItem(cart, "A", 1);
addItem(cart, "B", 1);
addItem(cart, "A", 1);
console.log(cart);
console.log("Subtotal:", cartSubtotal(cart, PRODUCTS));
