const books = [
  { title: "Dune", year: 1965, genre: "sci-fi" },
  { title: "Emma", year: 1815, genre: "classic" },
  { title: "Neuromancer", year: 1984, genre: "sci-fi" },
  { title: "Dracula", year: 1897, genre: "classic" }
];
function query(list, { q = "", genre = "all", sort = "title" }) {
  const needle = q.trim().toLowerCase();
  const found = list.filter((b) => b.title.toLowerCase().includes(needle) && (genre === "all" || b.genre === genre));
  return [...found].sort((a, b) => (sort === "year" ? a.year - b.year : a.title.localeCompare(b.title)));
}
console.log(query(books, { genre: "sci-fi", sort: "year" }).map((b) => b.title).join(", "));
console.log(query(books, { q: "d" }).map((b) => b.title).join(", "));
