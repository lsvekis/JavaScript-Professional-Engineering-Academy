const form = document.querySelector("#f");
const status = document.querySelector("#status");
form.addEventListener("submit", (event) => {
  event.preventDefault();
  status.textContent = "Saved \u201c" + form.elements.q.value + "\u201d";
});
form.requestSubmit();
console.log(status.getAttribute("role"), status.textContent);
