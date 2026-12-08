const defaultClock = () => new Date("2026-01-01T00:00:00Z");
function createInvoices(deps = {}) {
  const clock = deps.clock ?? defaultClock;
  return { dueDate: () => { const d = clock(); d.setUTCDate(d.getUTCDate() + 30); return d.toISOString().slice(0, 10); } };
}
const invoices = createInvoices({ clock: () => new Date("2026-03-01T00:00:00Z") });
console.log("due " + invoices.dueDate());
