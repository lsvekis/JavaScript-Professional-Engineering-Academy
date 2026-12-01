function showError(field, message) {
  const box = document.getElementById(field.getAttribute("aria-describedby"));
  box.textContent = message;
  if (message) field.setAttribute("aria-invalid", "true");
  else field.removeAttribute("aria-invalid");
}
const name = document.querySelector("#name");
showError(name, "Enter your name");
console.log(name.getAttribute("aria-invalid"), document.querySelector("#name-error").textContent);
showError(name, "");
console.log(name.getAttribute("aria-invalid"), JSON.stringify(document.querySelector("#name-error").textContent));
