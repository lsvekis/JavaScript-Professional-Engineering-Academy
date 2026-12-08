const wanted = ["ui", "state", "storage", "api", "validation", "testing", "a11y", "deploy"];
const features = {
  "Browse classes": ["ui", "state", "api"],
  "Book a place": ["ui", "validation", "storage", "api"],
  "Admin editor": ["ui", "validation", "a11y"],
  "CI pipeline": ["testing", "deploy"]
};
const covered = new Set(Object.values(features).flat());
for (const skill of wanted) console.log((covered.has(skill) ? "✓ " : "✗ ") + skill);
console.log("coverage:", [...covered].filter((s) => wanted.includes(s)).length + "/" + wanted.length);
