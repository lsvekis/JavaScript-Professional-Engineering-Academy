const tasks = [
  { id: 1, title: "A" },
  { id: 2, title: "B" },
  { id: 3, title: "C" }
];
function removeTask(id) {
  const i = tasks.findIndex((t) => t.id === id);
  if (i === -1) return null;
  return tasks.splice(i, 1)[0];
}
console.log(removeTask(2).title);
console.log(tasks.map((t) => t.id).join(","));
console.log(removeTask(2));
