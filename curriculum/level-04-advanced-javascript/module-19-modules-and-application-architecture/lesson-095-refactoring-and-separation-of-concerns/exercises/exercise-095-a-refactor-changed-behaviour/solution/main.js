function gradeOld(score) {
  if (score >= 90) return "A";
  else if (score >= 80) return "B";
  else if (score >= 70) return "C";
  else return "F";
}
const BANDS = [[90, "A"], [80, "B"], [70, "C"]];
function grade(score) {
  for (const [min, letter] of BANDS) if (score >= min) return letter;
  return "F";
}
const scores = [95, 85, 75, 65, 90];
console.log(scores.map(grade).join(" "));
console.log("same:", scores.every((s) => grade(s) === gradeOld(s)));
