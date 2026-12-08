const oldDiscount = (d) => d || 10;           // existing behaviour: 0 means "use default 10"
const newDiscount = (d) => d ?? 10;           // suggested "modern" refactor
console.log(oldDiscount(0), newDiscount(0));
