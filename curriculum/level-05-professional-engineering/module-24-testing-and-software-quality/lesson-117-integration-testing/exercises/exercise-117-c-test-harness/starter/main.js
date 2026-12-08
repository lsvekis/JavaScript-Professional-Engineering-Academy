// createHarness(buildApp, seed) resolves to a client:
//   - creates a fresh academy.db(), awaits buildApp(db), then runs each seed SQL statement with db.exec
//   - client.get(url) and client.post(url, body) resolve to { status, body } where body is parsed JSON
//   - client.db gives tests direct access for checking stored rows
const { assert } = academy;
async function buildApp(db) {
  await db.exec("CREATE TABLE notes (id INTEGER PRIMARY KEY, text TEXT NOT NULL)");
  return academy.createServer(async (req, res) => {
    if (req.method === "GET") { res.end(JSON.stringify(await db.all("SELECT * FROM notes ORDER BY id"))); return; }
    const { text } = await req.json();
    const r = await db.run("INSERT INTO notes (text) VALUES (?)", [text]);
    res.statusCode = 201; res.end(JSON.stringify({ id: r.lastID, text }));
  });
}
const t = academy.tests();
t.test("seeded notes are listed", async () => {
  const client = await createHarness(buildApp, ["INSERT INTO notes (text) VALUES ('first')"]);
  assert.deepEqual((await client.get("/notes")).body, [{ id: 1, text: "first" }]);
});
t.test("posting stores a row", async () => {
  const client = await createHarness(buildApp, []);
  const r = await client.post("/notes", { text: "hello" });
  assert.equal(r.status, 201);
  assert.equal((await client.db.get("SELECT COUNT(*) AS n FROM notes")).n, 1);
});
t.run();
