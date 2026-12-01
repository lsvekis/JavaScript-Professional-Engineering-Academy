const courses = [
  { title: "JS Basics", lessons: [{ mins: 12, done: true }, { mins: 20, done: true }, { mins: 15, done: false }] },
  { title: "DOM", lessons: [{ mins: 25, done: false }, { mins: 10, done: false }] }
];
function courseSummary(course) {
  let done = 0, minutesLeft = 0;
  for (const l of course.lessons) {
    if (l.done) done++;
    else minutesLeft += l.mins;
  }
  return { title: course.title, total: course.lessons.length, done, minutesLeft };
}
for (const c of courses) {
  const s = courseSummary(c);
  console.log(`${s.title}: ${s.done}/${s.total} done, ${s.minutesLeft} min left`);
}
