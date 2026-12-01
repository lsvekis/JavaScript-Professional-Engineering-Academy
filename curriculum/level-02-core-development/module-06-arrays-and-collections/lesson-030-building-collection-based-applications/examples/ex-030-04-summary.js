const tasks = [
  { id: 1, done: true },
  { id: 2, done: false },
  { id: 3, done: true }
];
function summary(list) {
  let done = 0;
  for (const t of list) if (t.done) done++;
  return { total: list.length, done, left: list.length - done };
}
const s = summary(tasks);
console.log(`${s.done} of ${s.total} done, ${s.left} left`);
