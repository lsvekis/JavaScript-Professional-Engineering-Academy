const prices = [75, 8, 120];
const sorted = [...prices].sort((a, b) => a - b);
console.log(`Cheapest: $${sorted[0]}`);
