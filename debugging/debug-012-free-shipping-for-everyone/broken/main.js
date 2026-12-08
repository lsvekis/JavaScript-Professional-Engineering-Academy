// Rule: (member OR total at least 50) AND in stock
const isMember = true;
const total = 30;
const inStock = false;
const freeShipping = isMember || total >= 50 && inStock;
console.log("Free shipping:", freeShipping);
