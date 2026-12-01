localStorage.setItem("draft", "Dear team,");
const draft = document.querySelector("#draft");
draft.value = localStorage.getItem("draft") ?? "";
draft.addEventListener("input", () => localStorage.setItem("draft", draft.value));
draft.value += " thanks!";
draft.dispatchEvent(new Event("input"));
console.log(localStorage.getItem("draft"));
