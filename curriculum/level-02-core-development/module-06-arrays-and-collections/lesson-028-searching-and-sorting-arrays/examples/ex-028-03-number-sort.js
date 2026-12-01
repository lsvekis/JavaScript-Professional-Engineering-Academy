const scores = [40, 100, 9, 25];
console.log([...scores].sort());
console.log([...scores].sort((a, b) => a - b));
console.log([...scores].sort((a, b) => b - a));
console.log(scores);
