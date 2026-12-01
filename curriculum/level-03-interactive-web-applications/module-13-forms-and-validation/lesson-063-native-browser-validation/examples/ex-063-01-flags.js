const age = document.querySelector("#age");
for (const value of ["", "12", "200", "30"]) {
  age.value = value;
  const v = age.validity;
  console.log(JSON.stringify(value), v.valueMissing, v.rangeUnderflow, v.rangeOverflow, v.valid);
}
