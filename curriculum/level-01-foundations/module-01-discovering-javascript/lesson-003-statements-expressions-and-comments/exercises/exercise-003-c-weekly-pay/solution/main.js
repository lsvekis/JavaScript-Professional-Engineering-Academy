const hours = 38;
const rate = 22;
const overtimeHours = 6;
// Overtime hours are paid at one and a half times the normal rate.
const weekly = hours * rate;
const overtime = overtimeHours * rate * 1.5;
console.log("Weekly pay:", weekly);
console.log("Overtime pay:", overtime);
console.log("Total pay:", weekly + overtime);
