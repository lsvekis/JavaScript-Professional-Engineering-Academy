const CURRENT = 2;
function migrate(data) {
  if (Array.isArray(data)) data = { version: 1, notes: data };
  if (data.version === 1) data = { version: 2, notes: data.notes.map((text) => ({ text, pinned: false })) };
  return data.version === CURRENT ? data : { version: CURRENT, notes: [] };
}
function load(key) {
  try { return migrate(JSON.parse(localStorage.getItem(key)) ?? { version: CURRENT, notes: [] }); }
  catch { return { version: CURRENT, notes: [] }; }
}
localStorage.setItem("notes", JSON.stringify(["Buy milk", "Call Li"]));
console.log(JSON.stringify(load("notes")));
localStorage.setItem("notes", "{broken");
console.log(JSON.stringify(load("notes")));
