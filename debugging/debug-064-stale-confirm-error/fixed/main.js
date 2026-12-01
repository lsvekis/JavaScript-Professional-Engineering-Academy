const form = document.getElementById("f");
const { pw, confirm } = form.elements;
function checkMatch() {
  confirm.setCustomValidity(confirm.value === pw.value ? "" : "Passwords do not match");
}
confirm.addEventListener("input", checkMatch);
pw.addEventListener("input", checkMatch);
pw.value = "maple";
confirm.value = "maple22";
confirm.dispatchEvent(new Event("input"));
pw.value = "maple22";
pw.dispatchEvent(new Event("input"));
console.log("valid: " + form.checkValidity());
