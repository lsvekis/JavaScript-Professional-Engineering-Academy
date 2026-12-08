const rules = {
  required: () => (v) => (v === "" || v === undefined || v === null ? "is required" : null),
  minLength: (n) => (v) => (typeof v === "string" && v.length < n ? "must be at least " + n + " characters" : null),
  pattern: ([re, label]) => (v) => (!re.test(String(v ?? "")) ? "must be " + label : null)
};
function createValidator(config) {
  const checks = [];
  for (const [field, fieldRules] of Object.entries(config)) {
    for (const [name, option] of Object.entries(fieldRules)) {
      if (!rules[name]) throw new Error("Unknown rule: " + name);
      checks.push({ field, check: rules[name](option) });
    }
  }
  return (obj) => checks.map(({ field, check }) => { const m = check(obj[field]); return m && field + " " + m; }).filter(Boolean);
}
const validate = createValidator({
  name: { required: true, minLength: 2 },
  email: { required: true, pattern: [/^[^@\s]+@[^@\s]+$/, "an email address"] }
});
console.log(validate({ name: "A", email: "ada.example.com" }));
console.log(validate({ name: "Ada", email: "ada@example.com" }));
try { createValidator({ age: { between: [1, 99] } }); } catch (e) { console.log(e.message); }
