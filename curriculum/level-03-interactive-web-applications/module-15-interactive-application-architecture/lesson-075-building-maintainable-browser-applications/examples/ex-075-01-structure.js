const config = { storageKey: "tasks:v1" };
const logic = {
  add: (tasks, title) => [...tasks, { id: tasks.length + 1, title, done: false }],
  remaining: (tasks) => tasks.filter((t) => !t.done).length
};
function createStorage(store, key) {
  return {
    load() { try { return JSON.parse(store.getItem(key)) ?? []; } catch { return []; } },
    save(value) { try { store.setItem(key, JSON.stringify(value)); } catch {} }
  };
}
function TaskSummary(tasks) {
  return Object.assign(document.createElement("p"), { textContent: logic.remaining(tasks) + " remaining" });
}
function start(root, storage) {
  let tasks = storage.load();
  tasks = logic.add(tasks, "Write README");
  storage.save(tasks);
  root.replaceChildren(TaskSummary(tasks));
}
start(document.querySelector("#app"), createStorage(localStorage, config.storageKey));
console.log(document.querySelector("#app").textContent, localStorage.getItem(config.storageKey));
