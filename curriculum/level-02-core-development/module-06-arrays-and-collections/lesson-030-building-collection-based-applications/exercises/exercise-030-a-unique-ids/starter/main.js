const notes = [];
function addNote(text) {
  notes.push({ id: notes.length + 1, text });
}
addNote("one");
addNote("two");
notes.splice(0, 1);
addNote("three");
console.log(notes.map((n) => n.id).join(","));
