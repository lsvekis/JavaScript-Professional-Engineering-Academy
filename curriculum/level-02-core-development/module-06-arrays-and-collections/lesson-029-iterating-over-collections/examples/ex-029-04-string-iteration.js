const code = "A1B2C3";
let letters = "";
let digits = 0;
for (const ch of code) {
  if (ch >= "0" && ch <= "9") digits++;
  else letters += ch;
}
console.log(letters, digits);
