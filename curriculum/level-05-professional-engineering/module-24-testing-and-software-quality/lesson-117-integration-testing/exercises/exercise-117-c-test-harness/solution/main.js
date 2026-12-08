async function createHarness(buildApp, seed) {
  const db = academy.db();
  const server = await buildApp(db);
  for (const sql of seed) await db.exec(sql);
  const call = async (method, url, body) => {
    const r = await server.request(method, url, body === undefined ? {} : { body });
    return { status: r.status, body: r.json() };
  };
  return { db, get: (url) => call("GET", url), post: (url, body) => call("POST", url, body) };
}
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
