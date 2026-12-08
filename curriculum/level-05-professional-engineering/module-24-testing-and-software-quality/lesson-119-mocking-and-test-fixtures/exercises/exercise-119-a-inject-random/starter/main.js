function rollDice() {
  return Math.floor(Math.random() * 6) + 1;
}
const results = [rollDice(), rollDice()];
console.log(results.every((n) => n >= 1 && n <= 6) ? "in range" : "out of range");
console.log("first roll:", results[0]);
