let signedIn = null;
const form = document.querySelector("#login");
form.addEventListener("submit", () => {
  signedIn = form.elements.user.value;
});
form.requestSubmit();
console.log("Signed in as", signedIn);
