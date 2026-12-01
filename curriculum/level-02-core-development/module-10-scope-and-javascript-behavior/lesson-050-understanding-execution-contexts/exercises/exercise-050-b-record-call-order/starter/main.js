const trace = [];
function load() {
  trace.push("load in");
  parse();
  trace.push("load out");
}
function parse() {
  trace.push("parse");
}
// TODO: call load, then set order to the array you expect trace to equal
const order = [];
console.log(order.join(", "));
