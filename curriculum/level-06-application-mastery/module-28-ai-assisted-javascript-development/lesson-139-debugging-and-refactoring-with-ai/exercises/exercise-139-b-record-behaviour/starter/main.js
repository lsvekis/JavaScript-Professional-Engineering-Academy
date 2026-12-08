// compareBehaviour(oldFn, newFn, inputs) returns an array of differences:
//   { input, before, after } for each input (an array of arguments) where JSON.stringify of the results differ.
// Errors count as results: use { error: <error name> } when a call throws.
const oldFormat = (n) => "$" + n.toFixed(2);
const newFormat = (n) => "$" + Number(n).toFixed(2);
console.log(compareBehaviour(oldFormat, newFormat, [[5], [0.5], ["7"], [null]]));
