const RATE = 3;
const minutes = 60;
const hours = Math.floor(minutes / 60) + 1;
console.log(`Fee: $${hours * RATE}`);
