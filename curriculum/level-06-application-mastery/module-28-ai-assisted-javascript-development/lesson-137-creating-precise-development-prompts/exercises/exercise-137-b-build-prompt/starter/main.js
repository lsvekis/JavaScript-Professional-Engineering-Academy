// buildPrompt({ goal, context, constraints = [], examples = [], format }) returns a string with these lines:
//   "Goal: <goal>"
//   "Context: <context>"
//   "Constraints: <constraints joined with '; '>"      (only when there are constraints)
//   "Examples:" followed by one line per example "- <input> -> <output>"   (only when there are examples)
//   "Output: <format>"
// It throws Error("Missing <field>") for the first missing of goal, context, format (in that order).
console.log(buildPrompt({
  goal: "Write parsePrice(text)",
  context: "Prices come from a CSV export like '£1,234.50'",
  constraints: ["no libraries", "return a number of pence"],
  examples: [["'£1,234.50'", "123450"], ["''", "null"]],
  format: "only the function"
}));
try { buildPrompt({ goal: "x", format: "y" }); } catch (e) { console.log(e.message); }
