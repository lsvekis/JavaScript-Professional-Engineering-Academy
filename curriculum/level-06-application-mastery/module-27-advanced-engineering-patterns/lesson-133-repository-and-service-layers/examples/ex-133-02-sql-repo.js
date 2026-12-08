const db = academy.db();
const sqlMembers = {
  async create(data) { const r = await db.run("INSERT INTO members (name, email) VALUES (?, ?)", [data.name, data.email]); return { id: r.lastID, ...data }; },
  async findByEmail(email) { return (await db.get("SELECT id, name, email FROM members WHERE email = ?", [email])) ?? null; },
  async count() { return (await db.get("SELECT COUNT(*) AS n FROM members")).n; }
};
(async () => {
  await db.exec("CREATE TABLE members (id INTEGER PRIMARY KEY, name TEXT, email TEXT UNIQUE)");
  await sqlMembers.create({ name: "Ada", email: "ada@example.com" });
  await sqlMembers.create({ name: "Sam", email: "sam@example.com" });
  console.log(await sqlMembers.findByEmail("ada@example.com"));
  console.log("count", await sqlMembers.count());
})();
