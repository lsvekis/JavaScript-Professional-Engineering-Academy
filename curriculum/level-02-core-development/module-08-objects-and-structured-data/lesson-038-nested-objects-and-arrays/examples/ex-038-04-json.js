const order = { id: 7, items: [{ sku: "M1", qty: 2 }] };
const text = JSON.stringify(order);
console.log(text);
const back = JSON.parse(text);
console.log(back.items[0].qty);
