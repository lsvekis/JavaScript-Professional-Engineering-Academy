const { assert } = academy;
const t = academy.tests();
function cartTotal(items, discount = 0) {
  const sum = items.reduce((s, i) => s + i.price * i.qty, 0);
  return Math.round(sum * (1 - discount) * 100) / 100;
}
t.test("adds price times quantity", () => {
  const items = [{ price: 2.5, qty: 2 }, { price: 1.25, qty: 4 }];   // arrange
  const total = cartTotal(items);                                    // act
  assert.equal(total, 10);                                           // assert
});
t.test("applies a discount and rounds to cents", () => assert.equal(cartTotal([{ price: 9.99, qty: 1 }], 0.15), 8.49));
t.test("an empty cart costs nothing", () => assert.equal(cartTotal([]), 0));
t.run();
