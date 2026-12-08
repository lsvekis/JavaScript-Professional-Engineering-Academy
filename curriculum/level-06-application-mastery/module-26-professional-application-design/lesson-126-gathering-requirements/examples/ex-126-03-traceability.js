const requirements = ["R1", "R2", "R3", "R4"];
const tests = [
  { name: "books a class 7 days ahead", covers: ["R1"] },
  { name: "rejects booking 8 days ahead", covers: ["R1"] },
  { name: "cancels and frees the place", covers: ["R2", "R3"] }
];
for (const r of requirements) {
  const covering = tests.filter((t) => t.covers.includes(r)).map((t) => t.name);
  console.log(r, covering.length ? covering.length + " test(s)" : "NOT COVERED");
}
