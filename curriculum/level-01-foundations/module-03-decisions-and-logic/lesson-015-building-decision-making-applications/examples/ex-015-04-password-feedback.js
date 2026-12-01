const password = "sunshine";
const longEnough = password.length >= 8;
const hasDigit = /[0-9]/.test(password);
const hasUpper = password !== password.toLowerCase();
if (!longEnough) console.log("Add more characters");
if (!hasDigit) console.log("Add a digit");
if (!hasUpper) console.log("Add a capital letter");
if (longEnough && hasDigit && hasUpper) console.log("Strong password");
