const tasks = [];
let nextId = 1;
function addTask(title) {
  const task = { id: nextId++, title, done: false };
  tasks.push(task);
  return task;
}
function printList() {
  for (const t of tasks) console.log(`${t.done ? "[x]" : "[ ]"} ${t.id} ${t.title}`);
}
addTask("Buy milk");
addTask("Call Ada");
printList();
