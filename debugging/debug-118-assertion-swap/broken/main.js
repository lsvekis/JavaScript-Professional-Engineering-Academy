const { assert } = academy;
const t = academy.tests();
const discount = (total) => (total > 100 ? total * 0.1 : 0);
t.test("10% off orders of 100 or more", () => {
  assert.equal(10, discount(100));
  assert.equal(15, discount(150));
});
t.run();
