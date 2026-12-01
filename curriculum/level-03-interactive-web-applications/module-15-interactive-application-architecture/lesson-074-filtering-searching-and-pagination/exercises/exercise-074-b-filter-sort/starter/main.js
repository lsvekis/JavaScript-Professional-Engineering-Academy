const books = [
  { title: "Dune", year: 1965, genre: "sci-fi" },
  { title: "Emma", year: 1815, genre: "classic" },
  { title: "Neuromancer", year: 1984, genre: "sci-fi" },
  { title: "Dracula", year: 1897, genre: "classic" }
];
function query(list, { q = "", genre = "all", sort = "title" }) {
  // TODO: search titles (case-insensitive), filter by genre unless "all",
  // sort by "title" (A-Z) or "year" (oldest first) on a copy
}
console.log(query(books, { genre: "sci-fi", sort: "year" }).map((b) => b.title).join(", "));
console.log(query(books, { q: "d" }).map((b) => b.title).join(", "));
