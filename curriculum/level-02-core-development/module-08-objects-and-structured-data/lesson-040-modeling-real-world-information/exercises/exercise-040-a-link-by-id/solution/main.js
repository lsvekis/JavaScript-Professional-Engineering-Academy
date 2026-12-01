const customers = [{ id: "c1", name: "Ada Lovelace" }];
const orders = [{ id: "o1", customerId: "c1", customerName: "Ada Byron" }];
const customer = customers.find((c) => c.id === orders[0].customerId);
console.log(customer.name);
