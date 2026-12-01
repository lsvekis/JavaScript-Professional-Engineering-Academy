const prices = [12, 5, 8, 7, 3];
const TARGET = 15;
let pairs = 0;
for (let i = 0; i < prices.length; i++) {
  for (let j = i + 1; j < prices.length; j++) {
    if (prices[i] + prices[j] === TARGET) {
      console.log(`${prices[i]} + ${prices[j]}`);
      pairs++;
    }
  }
}
