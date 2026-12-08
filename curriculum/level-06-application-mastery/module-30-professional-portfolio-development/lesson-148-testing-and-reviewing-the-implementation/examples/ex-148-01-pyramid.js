function pyramid(suite) {
  const { unit, integration, e2e } = suite;
  const total = unit + integration + e2e;
  const shape = unit >= integration && integration >= e2e ? "pyramid" : "inverted or uneven";
  const time = (unit * 0.01 + integration * 0.3 + e2e * 5).toFixed(1);
  return shape + ", " + total + " tests, about " + time + " s";
}
console.log(pyramid({ unit: 120, integration: 25, e2e: 4 }));
console.log(pyramid({ unit: 10, integration: 15, e2e: 40 }));
