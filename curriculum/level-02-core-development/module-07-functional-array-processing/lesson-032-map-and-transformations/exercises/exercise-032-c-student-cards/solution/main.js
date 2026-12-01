const students = [
  { name: "Ada", scores: [90, 85, 95] },
  { name: "Linus", scores: [70, 65, 80] }
];
function toCard(student) {
  let sum = 0;
  for (const s of student.scores) sum += s;
  const average = Math.round((sum / student.scores.length) * 10) / 10;
  return { name: student.name, average, passed: average >= 75 };
}
const cards = students.map(toCard);
cards.forEach((c) => console.log(`${c.name}: ${c.average} (${c.passed ? "passed" : "not passed"})`));
