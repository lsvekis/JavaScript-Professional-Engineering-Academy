const migrations = {
  1: (r) => ({ ...r, version: 2, priceCents: Math.round(r.price * 100), price: undefined }),
  2: (r) => ({ ...r, version: 3, status: r.cancelled ? "cancelled" : "booked", cancelled: undefined })
};
const CURRENT = 3;
function upgrade(record) {
  let r = { version: 1, ...record };
  while (r.version < CURRENT) r = migrations[r.version](r);
  return JSON.parse(JSON.stringify(r));     // drops undefined fields
}
console.log(upgrade({ id: "b1", price: 15, cancelled: true }));
console.log(upgrade({ id: "b2", version: 2, priceCents: 900, cancelled: false }));
console.log(upgrade({ id: "b3", version: 3, priceCents: 1200, status: "waiting" }));
