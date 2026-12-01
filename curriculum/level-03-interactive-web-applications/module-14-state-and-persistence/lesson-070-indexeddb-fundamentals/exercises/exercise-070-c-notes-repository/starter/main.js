// Advanced (previews Lessons 78-79). You may use this helper:
const done = (r) => new Promise((ok, fail) => { r.onsuccess = () => ok(r.result); r.onerror = () => fail(r.error); });
// Write createNotesRepo() -> Promise of { add(note), byTag(tag), remove(id) }
// Database "repo", version 1, store "notes" (keyPath "id", autoIncrement)
// with an index "byTag" on "tag". add resolves with the new id.
// Then: add three notes (two tagged "work"), log the texts tagged "work"
// joined with ", ", remove the first work note, and log the count again.
