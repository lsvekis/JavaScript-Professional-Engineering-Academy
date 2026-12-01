const tasks = [
  { id: 1, title: "Buy milk", done: false },
  { id: 2, title: "Call Ada", done: false }
];
function completeTask(id) {
  const task = tasks.find((t) => t.id === id);
  if (!task) return false;
  task.done = true;
  return true;
}
console.log(completeTask(2), completeTask(9));
console.log(tasks[1].done);
