function setError(field, message) {
  const id = field.id + "-error";
  document.getElementById(id).textContent = message;
  field.setAttribute("aria-describedby", id);
  if (message) field.setAttribute("aria-invalid", "true");
  else field.removeAttribute("aria-invalid");
}
const city = document.querySelector("#city");
setError(city, "Enter a city");
console.log(city.getAttribute("aria-invalid"), city.getAttribute("aria-describedby"), document.querySelector("#city-error").textContent);
