const nick = document.querySelector("#nick");
function validate() {
  if (nick.value.length < 3) nick.setCustomValidity("Too short");
}
nick.value = "Jo";
validate();
nick.value = "Jojo";
validate();
console.log(nick.checkValidity());
