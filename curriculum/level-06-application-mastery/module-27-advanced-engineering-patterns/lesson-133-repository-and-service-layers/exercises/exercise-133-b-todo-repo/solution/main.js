function createTodoRepo() {
  const todos = new Map();
  let nextId = 1;
  return {
    add(title) { const t = { id: nextId++, title, done: false }; todos.set(t.id, t); return { ...t }; },
    complete(id) { const t = todos.get(id); if (!t) return null; t.done = true; return { ...t }; },
    listOpen() { return [...todos.values()].filter((t) => !t.done).map((t) => ({ ...t })); }
  };
}
const repo = createTodoRepo();
repo.add("Write tests"); repo.add("Fix bug"); repo.add("Deploy");
console.log(repo.complete(2));
console.log(repo.complete(9));
console.log(repo.listOpen().map((t) => t.title));
