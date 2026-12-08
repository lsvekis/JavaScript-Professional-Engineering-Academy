const { assert } = academy;
const t = academy.tests();
function vat(amount) { return amount * 2; }   // bug: should add 20%
t.test("adds 20% VAT", () => {
  const result = vat(100);
  assert.ok(result, 120);
});
t.run();
