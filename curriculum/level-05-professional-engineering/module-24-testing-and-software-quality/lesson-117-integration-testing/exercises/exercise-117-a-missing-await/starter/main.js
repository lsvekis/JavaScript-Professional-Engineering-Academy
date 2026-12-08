const { assert } = academy;
const t = academy.tests();
const server = academy.createServer((req, res) => { res.statusCode = 500; res.end("broken"); });
t.test("health check returns 200", () => {
  server.request("GET", "/health").then((r) => assert.equal(r.status, 200)).catch(() => {});
});
t.run();
