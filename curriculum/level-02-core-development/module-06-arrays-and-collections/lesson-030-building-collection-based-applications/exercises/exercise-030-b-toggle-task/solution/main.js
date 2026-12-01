const tasks = [
  { id: 1, title: "Plan", done: false },
  { id: 2, title: "Build", done: true }
];
function toggleTask(id) {
  const task = tasks.find((t) => t.id === id);
  if (!task) return null;
  task.done = !task.done;
  return task.done;
}
console.log(toggleTask(1), toggleTask(2), toggleTask(5));
