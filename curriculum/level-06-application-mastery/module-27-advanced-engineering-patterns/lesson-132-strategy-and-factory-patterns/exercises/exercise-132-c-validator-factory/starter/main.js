// rules is a registry: rule name -> (option) => (value) => error message or null.
//   required:  (on) => value is "" / undefined / null -> "is required"
//   minLength: (n) => string shorter than n -> "must be at least <n> characters"
//   pattern:   ([re, label]) => value does not match re -> "must be <label>"
// createValidator(config): config is { field: { ruleName: option, ... } }.
//   Returns validate(obj) -> array of "<field> <message>" for every failing rule, in config order.
//   Throws Error("Unknown rule: <name>") when the config names a rule that is not registered.
const rules = {};
const validate = createValidator({
  name: { required: true, minLength: 2 },
  email: { required: true, pattern: [/^[^@\s]+@[^@\s]+$/, "an email address"] }
});
console.log(validate({ name: "A", email: "ada.example.com" }));
console.log(validate({ name: "Ada", email: "ada@example.com" }));
try { createValidator({ age: { between: [1, 99] } }); } catch (e) { console.log(e.message); }
