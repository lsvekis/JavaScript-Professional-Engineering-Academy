const { assert } = academy;
function buildApp(seed) {
  const products = [...seed];
  return academy.createServer(async (req, res) => {
    if (req.method === "POST") products.push(await req.json());
    res.end(JSON.stringify(products));
  });
}
const t = academy.tests();
let app;
t.beforeEach(() => { app = buildApp([{ name: "lamp" }]); });
t.test("creates a product", async () => assert.equal((await app.request("POST", "/products", { body: { name: "desk" } })).json().length, 2));
t.test("lists one product", async () => assert.equal((await app.request("GET", "/products")).json().length, 1));
t.run();
