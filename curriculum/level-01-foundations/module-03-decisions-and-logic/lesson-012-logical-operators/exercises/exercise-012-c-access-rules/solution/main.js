const age = 15;
const hasCard = true;
const hasParent = false;
const finesOwed = 0;
const canBorrow = hasCard && finesOwed === 0;
const canEnterAlone = age >= 16 || hasParent;
const mustPay = !(finesOwed === 0);
console.log(canBorrow, canEnterAlone, mustPay);
