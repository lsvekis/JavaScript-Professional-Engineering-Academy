const { assert } = academy;
const t = academy.tests();
const cart = { items: [] };
t.test("adds an item", () => { cart.items.push("pen"); assert.equal(cart.items.length, 1); });
t.test("starts empty", () => assert.equal(cart.items.length, 0));
t.run();
