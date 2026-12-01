localStorage.setItem("draft", "Dear team,");
const draft = document.querySelector("#draft");
// TODO 1: restore the saved draft into the textarea ("" if none)
// TODO 2: save the textarea value under "draft" on every input event
draft.value += " thanks!";
draft.dispatchEvent(new Event("input"));
console.log(localStorage.getItem("draft"));
