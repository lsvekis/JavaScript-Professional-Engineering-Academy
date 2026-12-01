const saved = "Ada.Lovelace@Example.com";
const typed = "  ada.lovelace@example.com ";
const same = saved.trim().toLowerCase() === typed.trim().toLowerCase();
console.log("Same email:", same);
