const user = document.querySelector("#user");
const checkUser = (v) => /^[a-z]{3,}$/.test(v) ? "" : "Use 3+ lower case letters";
function validate() {
  user.setCustomValidity(checkUser(user.value));
}
user.addEventListener("input", validate);
user.value = "Al";
user.dispatchEvent(new Event("input"));
console.log(user.validity.customError, user.validationMessage);
user.value = "alma";
user.dispatchEvent(new Event("input"));
console.log(user.validity.customError, user.checkValidity());
