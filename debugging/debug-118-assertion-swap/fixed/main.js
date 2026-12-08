const { assert } = academy;
const t = academy.tests();
const discount = (total) => (total >= 100 ? total * 0.1 : 0);
t.test("10% off orders of 100 or more", () => {
  assert.equal(discount(100), 10);
  assert.equal(discount(150), 15);
});
t.run();
