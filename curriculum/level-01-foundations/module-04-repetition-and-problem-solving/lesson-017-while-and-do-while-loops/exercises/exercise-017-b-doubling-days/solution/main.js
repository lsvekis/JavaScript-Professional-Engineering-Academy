let followers = 50;
let days = 0;
while (followers < 1000) {
  followers *= 2;
  days++;
}
console.log(`${days} days, ${followers} followers`);
