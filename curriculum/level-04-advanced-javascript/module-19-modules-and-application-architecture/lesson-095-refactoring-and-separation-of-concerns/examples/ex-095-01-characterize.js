function shippingOld(weight, country) {
  if (country == "CA") { if (weight > 5) { return 20; } else { return 10; } }
  else { if (weight > 5) { return 35; } else { return 18; } }
}
const cases = [[1, "CA"], [6, "CA"], [1, "US"], [6, "US"], [5, "CA"]];
const expected = cases.map(([w, c]) => shippingOld(w, c));
console.log("recorded:", expected);
const RATES = { CA: { light: 10, heavy: 20 }, other: { light: 18, heavy: 35 } };
function shipping(weight, country) {
  const rates = RATES[country] ?? RATES.other;
  return weight > 5 ? rates.heavy : rates.light;
}
const same = cases.every(([w, c], i) => shipping(w, c) === expected[i]);
console.log("refactor keeps behaviour:", same);
