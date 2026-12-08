const save = document.querySelector("#save");
function setValid(valid) {
  save.disabled = !valid;
}
setValid(true);
console.log("Disabled: " + save.disabled);
