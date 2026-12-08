const invoices = [{ id: 1, owner: 7, total: 120 }, { id: 2, owner: 9, total: 80 }];
function getInvoice(user, id) {
  if (!user) return { status: 401, body: "Sign in required" };
  const invoice = invoices.find((i) => i.id === id);
  if (!invoice) return { status: 404, body: "Not found" };
  if (invoice.owner !== user.id && user.role !== "admin") return { status: 403, body: "Not your invoice" };
  return { status: 200, body: "Invoice " + id + ": $" + invoice.total };
}
const sam = { id: 7, role: "customer" }, admin = { id: 1, role: "admin" };
for (const [user, id] of [[null, 1], [sam, 1], [sam, 2], [admin, 2], [sam, 3]]) {
  const r = getInvoice(user, id);
  console.log(r.status, r.body);
}
