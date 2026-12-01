const books = [];
let nextId = 1;
function addBook(title, pages) {
  const id = nextId++;
  books.push({ id, title, pages, finished: false });
  return id;
}
function finishBook(id) {
  const book = books.find((b) => b.id === id);
  if (!book) return false;
  book.finished = true;
  return true;
}
function removeBook(id) {
  const i = books.findIndex((b) => b.id === id);
  if (i === -1) return false;
  books.splice(i, 1);
  return true;
}
function stats() {
  let finished = 0, pagesRead = 0;
  for (const b of books) if (b.finished) { finished++; pagesRead += b.pages; }
  return { count: books.length, finished, pagesRead };
}
const dune = addBook("Dune", 412);
const emma = addBook("Emma", 320);
const ulysses = addBook("Ulysses", 730);
finishBook(dune);
finishBook(emma);
removeBook(ulysses);
const s = stats();
console.log(`${s.count} books, ${s.finished} finished, ${s.pagesRead} pages read`);
