const order = { id: 11, total: 18 };
const name = order?.customer.name ?? "Guest";
console.log(`Receipt for ${name}`);
