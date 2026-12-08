const hits = { member: 0, bigOrder: 0, none: 0 };
function discount(order) {
  if (order.member) { hits.member++; return 0.1; }
  if (order.total > 500) { hits.bigOrder++; return 0.05; }
  hits.none++; return 0;
}
const { assert } = academy;
assert.equal(discount({ member: true, total: 20 }), 0.1);
assert.equal(discount({ member: false, total: 20 }), 0);
const covered = Object.values(hits).filter((n) => n > 0).length;
console.log("branches covered:", covered + "/3", "(" + Math.round(covered / 3 * 100) + "%)");
console.log("never run:", Object.keys(hits).filter((k) => hits[k] === 0));
