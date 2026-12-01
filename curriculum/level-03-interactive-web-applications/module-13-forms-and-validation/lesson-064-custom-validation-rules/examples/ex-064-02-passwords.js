const { pw, confirm } = document.querySelector("#f").elements;
function checkMatch() {
  confirm.setCustomValidity(confirm.value === pw.value ? "" : "Passwords do not match");
}
pw.addEventListener("input", checkMatch);
confirm.addEventListener("input", checkMatch);
pw.value = "sunflower7";
confirm.value = "sunflower7";
confirm.dispatchEvent(new Event("input"));
console.log(confirm.validity.valid);
pw.value = "sunflower8";
pw.dispatchEvent(new Event("input"));
console.log(confirm.validity.valid, confirm.validationMessage);
