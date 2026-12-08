const db = academy.db();
(async () => {
  await db.exec("CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT, author TEXT)");
  for (const [t, a] of [["Dune", "Herbert"], ["Emma", "Austen"], ["Persuasion", "Austen"]]) await db.run("INSERT INTO books (title, author) VALUES (?, ?)", [t, a]);
  const author = "Austen' OR '1'='1";
  const rows = await db.all("SELECT title FROM books WHERE author = '" + author + "'");
  console.log(rows.length, "books found");
})();
