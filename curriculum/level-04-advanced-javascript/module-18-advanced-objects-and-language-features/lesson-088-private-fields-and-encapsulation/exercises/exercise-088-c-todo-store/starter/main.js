// class TodoStore with private #todos (array) and #nextId (starts at 1).
//   add(title)   -> returns the new id; throws TypeError("Title is required") for empty titles
//   toggle(id)   -> flips done; throws RangeError("No todo " + id) if missing
//   get all      -> a COPY of the todos (array of { id, title, done } copies)
//   get remaining -> number of todos not done
// Then: add "Read", add "Write", toggle 1, print remaining and the titles of all.
