const { assert } = academy;
const t = academy.tests();
const TABLE = [[1000, "M"], [900, "CM"], [500, "D"], [400, "CD"], [100, "C"], [90, "XC"], [50, "L"], [40, "XL"], [10, "X"], [9, "IX"], [5, "V"], [4, "IV"], [1, "I"]];
function toRoman(n) {
  if (!Number.isInteger(n) || n < 1 || n > 3999) throw new RangeError("toRoman needs a whole number from 1 to 3999");
  let out = "";
  for (const [value, symbol] of TABLE) while (n >= value) { out += symbol; n -= value; }
  return out;
}
for (const [n, r] of [[1, "I"], [4, "IV"], [9, "IX"], [14, "XIV"], [40, "XL"], [1994, "MCMXCIV"]]) t.test(n + " is " + r, () => assert.equal(toRoman(n), r));
t.test("0 and 4000 are out of range", () => { assert.throws(() => toRoman(0), RangeError); assert.throws(() => toRoman(4000), RangeError); });
t.run();
