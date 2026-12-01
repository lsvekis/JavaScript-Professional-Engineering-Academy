const button = document.querySelector("#menu-button");
const menu = document.querySelector("#menu");
// TODO: on click, toggle menu.hidden and set aria-expanded to "true" or "false"
button.click();
console.log(menu.hidden, button.getAttribute("aria-expanded"));
