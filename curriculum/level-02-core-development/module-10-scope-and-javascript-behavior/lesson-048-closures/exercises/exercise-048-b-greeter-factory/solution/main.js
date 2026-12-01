function makeGreeter(greeting) {
  return (name) => `${greeting}, ${name}!`;
}
const hi = makeGreeter("Hi");
console.log(hi("Ada"));
