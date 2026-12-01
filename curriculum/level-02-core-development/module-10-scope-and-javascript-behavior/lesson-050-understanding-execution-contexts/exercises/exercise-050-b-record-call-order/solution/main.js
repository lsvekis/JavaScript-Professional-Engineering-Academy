const trace = [];
function load() {
  trace.push("load in");
  parse();
  trace.push("load out");
}
function parse() {
  trace.push("parse");
}
load();
const order = ["load in", "parse", "load out"];
console.log(order.join(", "));
