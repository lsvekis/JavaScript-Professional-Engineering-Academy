const validCode = "SAVE10";
const typed = " save10 ";
const accepted = typed.trim().toUpperCase() === validCode;
console.log(accepted ? "Code accepted" : "Invalid code");
