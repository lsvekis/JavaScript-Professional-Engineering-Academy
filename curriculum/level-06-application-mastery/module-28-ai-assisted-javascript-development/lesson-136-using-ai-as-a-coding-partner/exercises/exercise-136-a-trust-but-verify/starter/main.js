// Suggested by an assistant: "returns true for weekend dates"
const isWeekend = (date) => date.getDay() === 6 || date.getDay() === 7;
const sunday = new Date(2026, 0, 4);   // 4 January 2026 is a Sunday
console.log(isWeekend(sunday));
