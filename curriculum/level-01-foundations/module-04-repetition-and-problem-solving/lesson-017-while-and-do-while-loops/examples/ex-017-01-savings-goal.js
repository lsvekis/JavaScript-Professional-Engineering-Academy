let balance = 400;
let months = 0;
while (balance < 1000) {
  balance += 150;
  months++;
}
console.log(`Goal reached in ${months} months with $${balance}`);
