// createNotesApp() returns { add(text), toggle(id), view() }:
//   add: trims text; empty text returns "Note cannot be empty", otherwise stores { id, text, done: false } (ids 1, 2, ...) and returns "Added #<id>"
//   toggle: flips done, returns "Toggled #<id>" or "No note #<id>"
//   view: returns lines "[x] <text>" or "[ ] <text>", open notes first, then done notes, each in id order
const app = createNotesApp();
console.log(app.add("  Buy chalk "), app.add(""), app.add("Book room"), app.toggle(1), app.toggle(9));
console.log(app.view());
