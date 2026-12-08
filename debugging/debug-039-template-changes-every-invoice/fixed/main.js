const template = { number: 0, customer: { name: "" } };
function newInvoice(n, name) {
  const inv = structuredClone(template);
  inv.number = n;
  inv.customer.name = name;
  return inv;
}
const inv1 = newInvoice(1, "Ada");
const inv2 = newInvoice(2, "Grace");
console.log(inv1.customer.name, inv2.customer.name);
