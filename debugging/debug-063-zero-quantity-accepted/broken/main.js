const form = document.getElementById("f");
form.noValidate = true;
let result = "blocked";
form.addEventListener("submit", (event) => {
  event.preventDefault();
  result = "ordered " + form.elements.qty.value;
});
form.requestSubmit();
console.log(result);
