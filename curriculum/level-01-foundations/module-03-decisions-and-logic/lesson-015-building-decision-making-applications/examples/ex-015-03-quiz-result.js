const correct = 7;
const total = 10;
const percent = correct / total * 100;
let result;
if (total === 0) {
  result = "No questions answered";
} else if (percent >= 90) {
  result = "Excellent";
} else if (percent >= 70) {
  result = "Pass";
} else {
  result = `Not yet: ${70 - percent} points below the pass mark`;
}
console.log(`${percent}%: ${result}`);
