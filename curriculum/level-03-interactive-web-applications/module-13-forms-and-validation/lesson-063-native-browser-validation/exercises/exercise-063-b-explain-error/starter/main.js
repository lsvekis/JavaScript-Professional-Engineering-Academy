const qty = document.querySelector("#qty");
function problem(field) {
  // TODO: return "Required", "Too small", "Too big" or "OK"
  // using field.validity
}
for (const v of ["", "0", "11", "4"]) {
  qty.value = v;
  console.log(problem(qty));
}
