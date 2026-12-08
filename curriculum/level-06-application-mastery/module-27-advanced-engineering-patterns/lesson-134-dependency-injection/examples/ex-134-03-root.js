async function createApp(env) {
  const db = academy.db();
  await db.exec("CREATE TABLE notes (id INTEGER PRIMARY KEY, text TEXT)");
  const notesRepo = {
    add: async (text) => (await db.run("INSERT INTO notes (text) VALUES (?)", [text])).lastID,
    all: async () => (await db.all("SELECT text FROM notes")).map((r) => r.text)
  };
  const logger = env.quiet ? { info() {} } : { info: (m) => console.log("[info]", m) };
  const notesService = {
    async add(text) { if (!text.trim()) throw new Error("Empty note"); const id = await notesRepo.add(text.trim()); logger.info("note " + id + " added"); return id; },
    list: () => notesRepo.all()
  };
  return { notesService };
}
(async () => {
  const app = await createApp({ quiet: false });
  await app.notesService.add("Buy chalk");
  await app.notesService.add("  Book room ");
  console.log(await app.notesService.list());
  const quietApp = await createApp({ quiet: true });
  await quietApp.notesService.add("silent");
  console.log(await quietApp.notesService.list());
})();
