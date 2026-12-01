// app.js · connects the page to the logic file. Provided complete: you will write code like this in Level 3.

const input = document.querySelector("#pw");
const toggle = document.querySelector("#toggle");

function update() {
  if (input.value === "") {
    document.querySelector("#meter").value = 0;
    document.querySelector("#label").textContent = "Type a password";
    document.querySelector("#advice").textContent = "";
    return;
  }
  const result = assess(input.value);
  document.querySelector("#meter").value = result.score;
  document.querySelector("#label").textContent = result.label + " (" + result.score + " of 6)";
  document.querySelector("#advice").textContent = result.advice;
}

input.addEventListener("input", update);
toggle.addEventListener("click", () => {
  const show = input.type === "password";
  input.type = show ? "text" : "password";
  toggle.textContent = show ? "Hide" : "Show";
  toggle.setAttribute("aria-pressed", String(show));
});
