function update(state, field, value) {
  return { ...state, [field]: value };
}
const form = { name: "", email: "" };
const next = update(form, "email", "ada@example.com");
console.log(next);
console.log(form.email === "");
