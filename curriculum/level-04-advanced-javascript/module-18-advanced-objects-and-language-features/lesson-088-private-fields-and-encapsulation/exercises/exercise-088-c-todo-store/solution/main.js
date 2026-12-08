class TodoStore {
  #todos = [];
  #nextId = 1;
  add(title) {
    if (!title || !title.trim()) throw new TypeError("Title is required");
    const id = this.#nextId++;
    this.#todos.push({ id, title: title.trim(), done: false });
    return id;
  }
  toggle(id) {
    const todo = this.#todos.find((t) => t.id === id);
    if (!todo) throw new RangeError("No todo " + id);
    todo.done = !todo.done;
  }
  get all() { return this.#todos.map((t) => ({ ...t })); }
  get remaining() { return this.#todos.filter((t) => !t.done).length; }
}
const store = new TodoStore();
store.add("Read");
store.add("Write");
store.toggle(1);
console.log("remaining: " + store.remaining);
console.log(store.all.map((t) => t.title + (t.done ? " (done)" : "")).join(", "));
