const phone = document.getElementById("phone");
function report(field, message) {
  document.getElementById(field.id + "-msg").textContent = message;
  field.style.borderColor = message ? "red" : "";
}
report(phone, "Use digits only");
console.log(phone.getAttribute("aria-describedby"), phone.getAttribute("aria-invalid"), document.getElementById("phone-msg").textContent);
