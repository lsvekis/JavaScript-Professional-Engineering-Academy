function gradeFor(score) {
  if (score >= 90) return "A";
  if (score >= 80) return "B";
  if (score >= 70) return "C";
  return "F";
}
console.log(gradeFor(95), gradeFor(84), gradeFor(70), gradeFor(52));
