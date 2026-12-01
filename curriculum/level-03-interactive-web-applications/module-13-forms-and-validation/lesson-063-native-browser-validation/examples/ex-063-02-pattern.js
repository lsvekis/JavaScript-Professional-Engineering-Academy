const code = document.querySelector("#code");
for (const value of ["ABC-12", "abc-12", "ABC-123"]) {
  code.value = value;
  console.log(value, code.validity.patternMismatch);
}
const pass = document.querySelector("#pass");
pass.value = "short";
console.log(pass.checkValidity());
