// createTodoRepo() returns an object with:
//   add(title) -> { id, title, done: false } with ids 1, 2, 3...
//   complete(id) -> the updated copy, or null for an unknown id
//   listOpen() -> copies of todos not done, in id order
const repo = createTodoRepo();
repo.add("Write tests"); repo.add("Fix bug"); repo.add("Deploy");
console.log(repo.complete(2));
console.log(repo.complete(9));
console.log(repo.listOpen().map((t) => t.title));
