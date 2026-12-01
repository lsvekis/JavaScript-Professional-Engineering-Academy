function greet() {
  return `Hello, ${name}`;
}
function welcome() {
  const name = "Grace";
  return greet();
}
console.log(welcome());
