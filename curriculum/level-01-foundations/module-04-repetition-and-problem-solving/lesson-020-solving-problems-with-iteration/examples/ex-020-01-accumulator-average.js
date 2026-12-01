const scores = [72, 85, 90, 64];
let sum = 0;
for (const s of scores) {
  sum += s;
}
const average = sum / scores.length;
console.log("Sum:", sum, "Average:", average);
