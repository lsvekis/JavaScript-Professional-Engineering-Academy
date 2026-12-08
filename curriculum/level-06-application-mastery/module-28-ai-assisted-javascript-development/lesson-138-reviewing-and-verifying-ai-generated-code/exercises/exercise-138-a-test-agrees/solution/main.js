// Requirement: average([]) is 0; average of numbers is their mean.
const average = (list) => (list.length ? list.reduce((s, n) => s + n, 0) / list.length : 0);
console.log(average([]) === 0 ? "test passes" : "test fails");
