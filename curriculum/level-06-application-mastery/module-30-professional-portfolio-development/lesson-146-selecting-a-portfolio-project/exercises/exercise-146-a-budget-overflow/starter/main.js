const features = [["auth", 5], ["catalogue", 4], ["cart", 4], ["payments", 8], ["reviews", 5], ["recommendations", 10]];
const weeksAvailable = 4, daysPerWeek = 5;
const needed = features.reduce((s, [, d]) => s + d, 0);
console.log("need", needed, "days, have", weeksAvailable * daysPerWeek);
