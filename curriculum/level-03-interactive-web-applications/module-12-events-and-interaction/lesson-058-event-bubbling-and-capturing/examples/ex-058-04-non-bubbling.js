const form = document.getElementById("form");
const email = document.getElementById("email");
form.addEventListener("focus", () => console.log("form heard focus"));
form.addEventListener("focusin", () => console.log("form heard focusin"));
form.addEventListener("change", () => console.log("form heard change"));
email.dispatchEvent(new FocusEvent("focus"));
email.dispatchEvent(new FocusEvent("focusin", { bubbles: true }));
email.dispatchEvent(new Event("change"));
email.dispatchEvent(new Event("change", { bubbles: true }));
