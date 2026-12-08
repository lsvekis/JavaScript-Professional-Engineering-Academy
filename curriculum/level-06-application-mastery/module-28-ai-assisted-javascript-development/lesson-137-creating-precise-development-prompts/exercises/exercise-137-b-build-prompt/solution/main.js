function buildPrompt({ goal, context, constraints = [], examples = [], format }) {
  for (const [k, v] of [["goal", goal], ["context", context], ["format", format]]) if (!v) throw new Error("Missing " + k);
  const lines = ["Goal: " + goal, "Context: " + context];
  if (constraints.length) lines.push("Constraints: " + constraints.join("; "));
  if (examples.length) lines.push("Examples:", ...examples.map(([i, o]) => "- " + i + " -> " + o));
  lines.push("Output: " + format);
  return lines.join("\n");
}
console.log(buildPrompt({
  goal: "Write parsePrice(text)",
  context: "Prices come from a CSV export like '£1,234.50'",
  constraints: ["no libraries", "return a number of pence"],
  examples: [["'£1,234.50'", "123450"], ["''", "null"]],
  format: "only the function"
}));
try { buildPrompt({ goal: "x", format: "y" }); } catch (e) { console.log(e.message); }
