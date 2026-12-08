const tasks = [
  { task: "Write JSDoc comments for a utility", verifiable: 3, risk: 1 },
  { task: "Generate test cases for a date parser", verifiable: 3, risk: 1 },
  { task: "Write the password hashing code", verifiable: 1, risk: 3 },
  { task: "Explain a stack trace", verifiable: 2, risk: 1 },
  { task: "Choose the database for the product", verifiable: 1, risk: 3 }
];
for (const t of tasks) {
  const advice = t.verifiable - t.risk >= 1 ? "good fit" : t.verifiable - t.risk === 0 ? "use with care" : "keep human-led";
  console.log(advice.padEnd(15), t.task);
}
