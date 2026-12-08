const GOAL = 500;
let balance = 0;
let month = 0;
while (balance < GOAL) {
  balance += 100;
  month++;
}
console.log(`Month ${month}: $${balance}`);
