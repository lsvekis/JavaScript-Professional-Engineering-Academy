const notes = [];
let nextId = 1;
function addNote(text) {
  notes.push({ id: nextId++, text });
}
addNote("one");
addNote("two");
notes.splice(0, 1);
addNote("three");
console.log(notes.map((n) => n.id).join(","));
