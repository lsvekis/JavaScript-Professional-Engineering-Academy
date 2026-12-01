const week = ["Mon", "Tue", "Wed", "Thu", "Fri"];
const midweek = week.slice(1, 4);
const all = week.concat(["Sat", "Sun"]);
console.log(midweek);
console.log(week.length, all.length);
