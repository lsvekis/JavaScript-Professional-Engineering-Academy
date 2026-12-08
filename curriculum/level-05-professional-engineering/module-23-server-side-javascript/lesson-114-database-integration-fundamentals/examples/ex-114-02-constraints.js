const db = academy.db();
(async () => {
  await db.exec("CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT UNIQUE NOT NULL, name TEXT)");
  await db.run("INSERT INTO users (email, name) VALUES (?, ?)", ["ada@example.com", "Ada"]);
  for (const [email, name] of [["ada@example.com", "Ada again"], [null, "No email"], ["sam@example.com", "Sam"]]) {
    try {
      const r = await db.run("INSERT INTO users (email, name) VALUES (?, ?)", [email, name]);
      console.log("inserted id", r.lastID);
    } catch (e) { console.log(e.name + ": " + e.message); }
  }
})();
