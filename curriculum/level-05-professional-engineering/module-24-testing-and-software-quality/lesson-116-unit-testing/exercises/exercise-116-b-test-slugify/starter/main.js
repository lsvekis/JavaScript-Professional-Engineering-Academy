const { assert } = academy;
const t = academy.tests();
function slugify(title) {
  return title.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
}
// Write at least four tests with these exact names:
//   "lower-cases and joins words"      slugify("Hello World") is "hello-world"
//   "removes accents"                  slugify("Café Déjà Vu") is "cafe-deja-vu"
//   "collapses symbols and spaces"     slugify("  JS -- & Node!! ") is "js-node"
//   "empty title gives empty slug"     slugify("") is ""
t.run();
