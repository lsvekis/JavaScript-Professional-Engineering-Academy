const { assert } = academy;
const t = academy.tests();
function slugify(title) {
  return title.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
}
t.test("lower-cases and joins words", () => assert.equal(slugify("Hello World"), "hello-world"));
t.test("removes accents", () => assert.equal(slugify("Café Déjà Vu"), "cafe-deja-vu"));
t.test("collapses symbols and spaces", () => assert.equal(slugify("  JS -- & Node!! "), "js-node"));
t.test("empty title gives empty slug", () => assert.equal(slugify(""), ""));
t.run();
