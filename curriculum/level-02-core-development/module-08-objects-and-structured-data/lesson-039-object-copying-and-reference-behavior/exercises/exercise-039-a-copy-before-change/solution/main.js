const prices = [10, 20, 30];
const discounted = [...prices];
for (let i = 0; i < discounted.length; i++) discounted[i] = discounted[i] * 0.5;
console.log(prices, discounted);
