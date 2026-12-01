const isMember = false;
const total = 45;
const inStock = true;
console.log((isMember || total >= 50) && inStock);
const isWeekend = true;
console.log(isWeekend && !isMember);
