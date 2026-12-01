const prices = [12, 48, 75, 30];
const firstBig = prices.find((p) => p > 40);
const where = prices.findIndex((p) => p > 40);
const none = prices.find((p) => p > 100);
console.log(firstBig, where, none);
