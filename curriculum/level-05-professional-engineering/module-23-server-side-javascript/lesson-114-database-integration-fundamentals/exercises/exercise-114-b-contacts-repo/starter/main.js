// createContactRepo(db) returns { init, add, findByEmail, list } :
//   init()                -> creates contacts (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT UNIQUE NOT NULL)
//   add({ name, email })  -> inserts (email lower-cased and trimmed) and resolves to the new id
//   findByEmail(email)    -> the contact object { id, name, email } or null (case-insensitive)
//   list()                -> all contacts ordered by name
const repo = createContactRepo(academy.db());
(async () => {
  await repo.init();
  await repo.add({ name: "Sam", email: " Sam@Example.com " });
  await repo.add({ name: "Ada", email: "ada@example.com" });
  console.log(await repo.findByEmail("SAM@example.com"));
  console.log((await repo.list()).map((c) => c.name).join(", "));
  console.log(await repo.findByEmail("nobody@example.com"));
})().catch((e) => console.log(e.message));
