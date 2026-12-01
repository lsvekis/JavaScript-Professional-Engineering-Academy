function invalidNames(form) {
  return [...form.elements].filter((el) => el.name && !el.validity.valid).map((el) => el.name);
}
const form = document.querySelector("#signup");
form.elements.user.value = "Al";
form.elements.email.value = "al@example.com";
form.elements.age.value = "9";
console.log(invalidNames(form).join(", "));
