const saved = "Ada.Lovelace@Example.com";
const typed = "  ada.lovelace@example.com ";
// TODO: compare the two emails ignoring case and surrounding spaces
const same = saved === typed;
console.log("Same email:", same);
