const note = document.getElementById("note");
console.log(note.childNodes.length, note.children.length);
const kinds = [...note.childNodes].map((n) => n.nodeType === 1 ? n.tagName : "#text");
console.log(kinds.join(" "));
