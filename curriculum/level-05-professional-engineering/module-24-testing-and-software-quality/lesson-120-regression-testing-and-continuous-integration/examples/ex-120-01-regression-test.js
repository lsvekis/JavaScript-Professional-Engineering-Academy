const { assert } = academy;
// Issue #212: "Orders over $1,000 show the wrong total" (thousands separator parsed as a decimal point)
function parsePrice(text) { return Number(text.replace(/[$,\s]/g, "")); }
const t = academy.tests();
t.test("parses simple prices", () => assert.equal(parsePrice("$12.50"), 12.5));
t.test("regression #212: thousands separators", () => assert.equal(parsePrice("$1,299.00"), 1299));
t.test("regression #212: spaces around the amount", () => assert.equal(parsePrice(" $ 2,000 "), 2000));
t.run();
