const db = academy.db();
(async () => {
  await db.exec("CREATE TABLE tasks (id INTEGER PRIMARY KEY, title TEXT NOT NULL, done INTEGER DEFAULT 0)");
  for (const t of ["Write report", "Book venue", "Send invites"]) await db.run("INSERT INTO tasks (title) VALUES (?)", [t]);
  await db.run("UPDATE tasks SET done = 1 WHERE id = ?", [2]);
  await db.run("DELETE FROM tasks WHERE title = ?", ["Send invites"]);
  for (const row of await db.all("SELECT id, title, done FROM tasks ORDER BY id")) console.log(row.id, row.title, row.done ? "✓" : "·");
  console.log(await db.get("SELECT COUNT(*) AS open FROM tasks WHERE done = 0"));
})();
