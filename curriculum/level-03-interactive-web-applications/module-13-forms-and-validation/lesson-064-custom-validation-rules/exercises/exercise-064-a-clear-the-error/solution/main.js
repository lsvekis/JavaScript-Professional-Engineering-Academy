const nick = document.querySelector("#nick");
function validate() {
  nick.setCustomValidity(nick.value.length < 3 ? "Too short" : "");
}
nick.value = "Jo";
validate();
nick.value = "Jojo";
validate();
console.log(nick.checkValidity());
