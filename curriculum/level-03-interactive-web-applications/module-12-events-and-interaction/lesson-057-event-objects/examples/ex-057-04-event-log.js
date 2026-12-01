const input = document.querySelector("#name");
const log = (event) => console.log(event.type, event.target.value);
for (const type of ["focus", "input", "blur"]) input.addEventListener(type, log);
input.dispatchEvent(new FocusEvent("focus"));
input.value = "Ada L";
input.dispatchEvent(new Event("input"));
input.dispatchEvent(new FocusEvent("blur"));
