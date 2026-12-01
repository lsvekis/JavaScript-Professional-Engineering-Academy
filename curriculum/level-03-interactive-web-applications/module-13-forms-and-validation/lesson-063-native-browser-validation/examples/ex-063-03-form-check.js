const form = document.querySelector("#f");
form.addEventListener("submit", (e) => { e.preventDefault(); console.log("submitted"); });
form.addEventListener("invalid", (e) => console.log("invalid:", e.target.name), true);
form.requestSubmit();
form.elements.name.value = "Kim";
form.elements.email.value = "kim@example.com";
console.log(form.checkValidity());
form.requestSubmit();
