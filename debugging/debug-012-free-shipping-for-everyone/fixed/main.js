const isMember = true;
const total = 30;
const inStock = false;
const freeShipping = (isMember || total >= 50) && inStock;
console.log("Free shipping:", freeShipping);
