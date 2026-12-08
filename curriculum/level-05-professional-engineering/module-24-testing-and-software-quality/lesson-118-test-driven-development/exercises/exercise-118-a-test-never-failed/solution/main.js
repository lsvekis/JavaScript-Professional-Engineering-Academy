const { assert } = academy;
const t = academy.tests();
function vat(amount) { return amount * 1.2; }
t.test("adds 20% VAT", () => {
  const result = vat(100);
  assert.equal(result, 120);
});
t.run();
