const isStudent = true;
const isSenior = true;
const isWeekday = false;
const discount = (isStudent || isSenior) && isWeekday;
console.log("Discount:", discount);
