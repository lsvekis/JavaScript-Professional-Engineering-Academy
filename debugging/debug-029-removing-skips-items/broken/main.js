const coupons = [
  { code: "SAVE5", expired: false },
  { code: "OLD1", expired: true },
  { code: "OLD2", expired: true },
  { code: "FREESHIP", expired: false }
];
for (let i = 0; i < coupons.length; i++) {
  if (coupons[i].expired) coupons.splice(i, 1);
}
const active = [];
for (const c of coupons) active.push(c.code);
console.log("Active:", active.join(", "));
