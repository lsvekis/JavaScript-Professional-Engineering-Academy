const qty = document.querySelector("#qty");
function problem(field) {
  const v = field.validity;
  if (v.valueMissing) return "Required";
  if (v.rangeUnderflow) return "Too small";
  if (v.rangeOverflow) return "Too big";
  return "OK";
}
for (const v of ["", "0", "11", "4"]) {
  qty.value = v;
  console.log(problem(qty));
}
