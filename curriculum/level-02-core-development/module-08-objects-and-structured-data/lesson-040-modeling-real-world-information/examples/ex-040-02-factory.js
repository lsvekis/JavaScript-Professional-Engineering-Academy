function createBook({ title, author, year = null, tags = [] }) {
  if (!title || !title.trim()) throw new Error("Title is required");
  return { id: "b" + Math.abs(title.length * 7919 % 1000), title: title.trim(), author: author ?? "Unknown", year, tags: [...tags] };
}
const b = createBook({ title: " Dune ", author: "Frank Herbert", tags: ["sci-fi"] });
console.log(b.title, b.year, b.tags);
console.log(Object.keys(createBook({ title: "Emma" })).join(","));
