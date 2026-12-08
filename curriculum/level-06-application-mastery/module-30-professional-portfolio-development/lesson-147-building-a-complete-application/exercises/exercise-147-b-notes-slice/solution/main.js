function createNotesApp() {
  const repo = { notes: new Map(), nextId: 1 };
  return {
    add(text) {
      const t = String(text).trim();
      if (!t) return "Note cannot be empty";
      const id = repo.nextId++;
      repo.notes.set(id, { id, text: t, done: false });
      return "Added #" + id;
    },
    toggle(id) {
      const n = repo.notes.get(id);
      if (!n) return "No note #" + id;
      n.done = !n.done;
      return "Toggled #" + id;
    },
    view() {
      return [...repo.notes.values()].sort((a, b) => a.done - b.done || a.id - b.id).map((n) => (n.done ? "[x] " : "[ ] ") + n.text);
    }
  };
}
const app = createNotesApp();
console.log(app.add("  Buy chalk "), app.add(""), app.add("Book room"), app.toggle(1), app.toggle(9));
console.log(app.view());
