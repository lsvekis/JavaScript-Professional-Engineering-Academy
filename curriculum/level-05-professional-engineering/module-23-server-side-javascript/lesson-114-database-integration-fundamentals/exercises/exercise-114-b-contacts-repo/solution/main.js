function createContactRepo(db) {
  const norm = (e) => String(e).trim().toLowerCase();
  return {
    init: () => db.exec("CREATE TABLE contacts (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT UNIQUE NOT NULL)"),
    add: async ({ name, email }) => (await db.run("INSERT INTO contacts (name, email) VALUES (?, ?)", [name, norm(email)])).lastID,
    findByEmail: async (email) => (await db.get("SELECT id, name, email FROM contacts WHERE email = ?", [norm(email)])) ?? null,
    list: () => db.all("SELECT id, name, email FROM contacts ORDER BY name")
  };
}
const repo = createContactRepo(academy.db());
(async () => {
  await repo.init();
  await repo.add({ name: "Sam", email: " Sam@Example.com " });
  await repo.add({ name: "Ada", email: "ada@example.com" });
  console.log(await repo.findByEmail("SAM@example.com"));
  console.log((await repo.list()).map((c) => c.name).join(", "));
  console.log(await repo.findByEmail("nobody@example.com"));
})().catch((e) => console.log(e.message));
