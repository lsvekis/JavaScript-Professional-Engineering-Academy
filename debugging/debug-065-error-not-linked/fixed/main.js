const phone = document.getElementById("phone");
function report(field, message) {
  const id = field.id + "-msg";
  document.getElementById(id).textContent = message;
  field.style.borderColor = message ? "red" : "";
  field.setAttribute("aria-describedby", id);
  if (message) field.setAttribute("aria-invalid", "true");
  else field.removeAttribute("aria-invalid");
}
report(phone, "Use digits only");
console.log(phone.getAttribute("aria-describedby"), phone.getAttribute("aria-invalid"), document.getElementById("phone-msg").textContent);
