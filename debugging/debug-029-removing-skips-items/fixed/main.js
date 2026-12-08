const coupons = [
  { code: "SAVE5", expired: false },
  { code: "OLD1", expired: true },
  { code: "OLD2", expired: true },
  { code: "FREESHIP", expired: false }
];
const active = [];
for (const c of coupons) {
  if (!c.expired) active.push(c.code);
}
console.log("Active:", active.join(", "));
