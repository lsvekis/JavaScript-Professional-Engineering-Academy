const { assert } = academy;
function bookClass(cls, daysAhead) {
  if (daysAhead > 7) return "You can book up to 7 days ahead";
  cls.booked++;
  return "Booked";
}
const t = academy.tests();
t.test("Given a class 3 days ahead, when I book, then it is booked", () => assert.equal(bookClass({ booked: 0 }, 3), "Booked"));
t.test("Given a class 8 days ahead, when I book, then I am told the limit", () => assert.equal(bookClass({ booked: 0 }, 8), "You can book up to 7 days ahead"));
t.run();
