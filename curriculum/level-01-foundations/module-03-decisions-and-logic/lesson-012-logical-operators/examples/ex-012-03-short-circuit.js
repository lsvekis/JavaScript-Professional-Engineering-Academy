function check(label, value) {
  console.log("checking", label);
  return value;
}
console.log(check("A", false) && check("B", true));
console.log(check("C", true) || check("D", true));
