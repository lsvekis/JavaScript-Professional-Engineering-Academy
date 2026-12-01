const form = document.querySelector("#f");
const status = document.querySelector("#status");
form.addEventListener("submit", (event) => {
  event.preventDefault();
  const fields = [...form.elements].filter((el) => el.name);
  const invalid = [];
  for (const el of fields) {
    const v = el.validity;
    const message = v.valueMissing ? "Required" : v.valid ? "" : "Invalid";
    document.getElementById(el.id + "-error").textContent = message;
    if (message) {
      el.setAttribute("aria-invalid", "true");
      invalid.push(el);
    } else el.removeAttribute("aria-invalid");
  }
  if (invalid.length) invalid[0].focus();
  status.textContent = invalid.length ? invalid.length + " error(s)" : "Thanks!";
});
form.elements.name.value = "Ana";
form.requestSubmit();
console.log(status.textContent, document.activeElement.id);
