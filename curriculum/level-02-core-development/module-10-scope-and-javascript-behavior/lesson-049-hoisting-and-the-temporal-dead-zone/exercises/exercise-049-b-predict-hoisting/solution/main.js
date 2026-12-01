function early() { return "declaration"; }
var v = "var";
let l = "let";
const answers = ["declaration", "undefined", "ReferenceError"];
console.log(answers.join(" | "));
