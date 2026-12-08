const TEMPLATE = [
  "Write {fn} in JavaScript ({runtime}).",
  "Context: {context}",
  "Constraints: no new dependencies; keep {fn} pure.",
  "Examples:\n{examples}",
  "Output: only the code for {fn}, then a list of edge cases you handled."
].join("\n");
function fill(template, values) {
  const out = template.replace(/\{(\w+)\}/g, (m, key) => values[key] ?? m);
  const left = out.match(/\{\w+\}/g);
  if (left) throw new Error("Unfilled: " + [...new Set(left)].join(", "));
  return out;
}
console.log(fill(TEMPLATE, { fn: "slugify(title)", runtime: "browser", context: "titles of blog posts", examples: "'Hello World!' -> 'hello-world'" }));
try { fill(TEMPLATE, { fn: "x" }); } catch (e) { console.log(e.message); }
