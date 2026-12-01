const inputs = ["34", "", "abc", "17"];
function describe(text) {
  if (text === "") return "empty";
  const age = Number(text);
  if (Number.isNaN(age)) return "not a number";
  return `age ${age}`;
}
console.log(describe(inputs[0]));
console.log(describe(inputs[1]));
console.log(describe(inputs[2]));
console.log(describe(inputs[3]));
