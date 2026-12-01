// Rule: students OR seniors get a discount, but only on weekdays.
const isStudent = false;
const isSenior = true;
const isWeekday = false;
const discount = isStudent || isSenior && isWeekday;
console.log("Discount:", discount);
