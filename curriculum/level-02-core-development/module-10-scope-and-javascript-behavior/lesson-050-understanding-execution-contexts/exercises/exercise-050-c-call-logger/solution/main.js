const log = [];
let depth = 0;
function traced(name, fn) {
  return (...args) => {
    log.push("  ".repeat(depth) + "> " + name);
    depth++;
    const result = fn(...args);
    depth--;
    log.push("  ".repeat(depth) + "< " + name);
    return result;
  };
}
const double = traced("double", (n) => n * 2);
const quad = traced("quad", (n) => double(double(n)));
console.log(quad(3));
console.log(log.join("|"));
