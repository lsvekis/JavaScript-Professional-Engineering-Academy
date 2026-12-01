let signedIn = null;
const form = document.querySelector("#login");
form.addEventListener("submit", (event) => {
  event.preventDefault();
  signedIn = form.elements.user.value;
});
form.requestSubmit();
console.log("Signed in as", signedIn);
