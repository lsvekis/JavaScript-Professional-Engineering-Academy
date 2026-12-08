const db = academy.db();
(async () => {
  await db.exec("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, password TEXT)");
  await db.run("INSERT INTO users (name, password) VALUES (?, ?)", ["admin", "s3cret"]);
  const name = "admin", password = "' OR '1'='1";
  const unsafe = await db.all("SELECT name FROM users WHERE name = '" + name + "' AND password = '" + password + "'");
  console.log("string-built query matched:", unsafe.length, "row(s)");
  const safe = await db.all("SELECT name FROM users WHERE name = ? AND password = ?", [name, password]);
  console.log("parameterised query matched:", safe.length, "row(s)");
})();
