const form = document.querySelector("#f");
form.addEventListener("submit", (event) => {
  event.preventDefault();
  const invalid = [...form.elements].filter((el) => el.name && !el.checkValidity());
  if (invalid.length) invalid[0].focus();
  console.log(invalid.length + " problem(s); focus on", document.activeElement.name);
});
form.elements.email.value = "kim@example.com";
form.requestSubmit();
