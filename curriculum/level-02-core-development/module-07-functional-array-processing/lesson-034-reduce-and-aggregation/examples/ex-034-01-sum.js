const sales = [120, 340, 90];
const total = sales.reduce((sum, s) => sum + s, 0);
console.log("Total:", total);
console.log("Average:", total / sales.length);
