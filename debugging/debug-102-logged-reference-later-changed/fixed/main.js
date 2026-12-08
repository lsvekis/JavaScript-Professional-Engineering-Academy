const cart = { items: 2, total: 50 };
const before = structuredClone(cart);
cart.total = cart.total * 0.9;
console.log("before: " + before.total + ", after: " + cart.total);
