const price = 120;
const budget = 150;
const minimumOrder = 25;
const withinBudget = price <= budget;
const meetsMinimum = price >= minimumOrder;
const isRoundAmount = price % 10 === 0;
console.log(withinBudget, meetsMinimum, isRoundAmount);
