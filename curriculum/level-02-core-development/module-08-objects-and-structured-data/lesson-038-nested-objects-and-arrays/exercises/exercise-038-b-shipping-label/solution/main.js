const order = {
  id: "A-17",
  customer: { first: "Grace", last: "Hopper", address: { street: "1 Navy Way", city: "Arlington", zip: "22201" } },
  items: [{ name: "Notebook" }, { name: "Pen" }]
};
const c = order.customer;
const a = c.address;
console.log(`${c.first} ${c.last}`);
console.log(a.street);
console.log(`${a.city} ${a.zip} (${order.items.length} items)`);
