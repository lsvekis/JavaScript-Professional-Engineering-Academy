const order = { id: 7, total: 40 };
console.log(order.discount);
console.log(order.discount === undefined);
console.log("total" in order, "discount" in order);
