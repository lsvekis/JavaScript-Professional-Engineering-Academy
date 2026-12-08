const suggestion = "const newest = bookings.last();";
const bookings = ["mon", "tue", "wed"];
console.log("Array.prototype.last exists?", typeof Array.prototype.last === "function");
console.log("real alternatives:", bookings.at(-1), bookings[bookings.length - 1]);
console.log("suggestion was:", suggestion);
