const { assert } = academy;
const t = academy.tests();
function shippingCost(weightKg, express) {
  if (weightKg <= 0) throw new RangeError("weight must be positive");
  const base = weightKg <= 1 ? 4 : weightKg <= 5 ? 8 : 8 + Math.ceil(weightKg - 5) * 1.5;
  return express ? base * 2 : base;
}
const cases = [[0.5, false, 4], [1, false, 4], [1.01, false, 8], [5, true, 16], [6.2, false, 11], [10, true, 31]];
t.describe("shippingCost", () => {
  for (const [kg, express, want] of cases) t.test(`${kg} kg${express ? " express" : ""} costs ${want}`, () => assert.equal(shippingCost(kg, express), want));
  t.test("rejects zero weight", () => assert.throws(() => shippingCost(0), RangeError));
});
t.run();
