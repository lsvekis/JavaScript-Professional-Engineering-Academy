const rules = {
  title: (v) => (v.trim() ? "" : "Title is required"),
  end: (v, all) => (v >= all.start ? "" : "End must be on or after the start")
};
function validateForm(form) {
  const all = Object.fromEntries(new FormData(form));
  const errors = {};
  for (const [name, rule] of Object.entries(rules)) {
    const message = rule(all[name], all);
    form.elements[name].setCustomValidity(message);
    if (message) errors[name] = message;
  }
  return errors;
}
const form = document.querySelector("#event");
console.log(JSON.stringify(validateForm(form)));
console.log(form.checkValidity());
