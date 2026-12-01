const cart = { items: [{ sku: "A", qty: 1 }] };
const draft = structuredClone(cart);
draft.items[0].qty = 3;
console.log(cart.items[0].qty, draft.items[0].qty);
console.log({ a: 1 } === { a: 1 });
console.log(JSON.stringify({ a: 1 }) === JSON.stringify({ a: 1 }));
