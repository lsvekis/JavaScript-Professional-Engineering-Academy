function rollDice(random = Math.random) {
  return Math.floor(random() * 6) + 1;
}
const results = [rollDice(() => 0.99), rollDice(() => 0)];
console.log(results.every((n) => n >= 1 && n <= 6) ? "in range" : "out of range");
console.log("first roll:", results[0]);
