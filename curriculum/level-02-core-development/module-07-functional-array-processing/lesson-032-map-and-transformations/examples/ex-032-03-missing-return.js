const nums = [1, 2, 3];
const wrong = nums.map((n) => { n * 10; });
const right = nums.map((n) => { return n * 10; });
console.log(wrong);
console.log(right);
