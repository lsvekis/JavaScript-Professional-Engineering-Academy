function greet(name = "friend", greeting = "Hello") {
  return `${greeting}, ${name}!`;
}
console.log(greet("Ada"));
console.log(greet("Linus", "Hei"));
