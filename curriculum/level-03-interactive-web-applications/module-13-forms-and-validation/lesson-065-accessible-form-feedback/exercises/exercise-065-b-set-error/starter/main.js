function setError(field, message) {
  // TODO: put message in the element with id field.id + "-error",
  // set aria-describedby to that id, and set aria-invalid="true"
  // when there is a message or remove aria-invalid when there is not
}
const city = document.querySelector("#city");
setError(city, "Enter a city");
console.log(city.getAttribute("aria-invalid"), city.getAttribute("aria-describedby"), document.querySelector("#city-error").textContent);
