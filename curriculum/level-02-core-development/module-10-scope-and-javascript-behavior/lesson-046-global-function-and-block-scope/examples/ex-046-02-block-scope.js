const scores = [72, 95];
for (const s of scores) {
  const grade = s >= 90 ? "A" : "B";
  console.log(s, grade);
}
try {
  console.log(grade);
} catch (e) {
  console.log(e.name);
}
