const books = ["Dune", "Emma", "Middlemarch", "The Hobbit", "Moby Dick"];
const query = "m";
const results = books.filter((b) => b.toLowerCase().includes(query.toLowerCase()));
console.log(results.join(", "));
