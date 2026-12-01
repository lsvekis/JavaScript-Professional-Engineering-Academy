const form = document.querySelector("#f");
const name = form.elements.name;
name.required = true;
console.log(name.checkValidity());
