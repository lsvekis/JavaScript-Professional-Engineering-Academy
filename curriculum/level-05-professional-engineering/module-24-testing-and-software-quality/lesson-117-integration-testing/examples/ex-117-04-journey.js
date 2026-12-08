const { assert } = academy;
function buildApp() {
  const users = new Map(), sessions = new Map();
  let n = 0;
  return academy.createServer(async (req, res) => {
    const send = (s, d, h = {}) => { res.writeHead(s, h); res.end(JSON.stringify(d)); };
    const body = req.method === "POST" ? await req.json() : {};
    if (req.url === "/signup") { users.set(body.email, body.password); return send(201, { ok: true }); }
    if (req.url === "/signin") {
      if (users.get(body.email) !== body.password) return send(401, { error: "Invalid email or password" });
      const sid = "s" + ++n; sessions.set(sid, body.email);
      return send(200, { ok: true }, { "Set-Cookie": "sid=" + sid + "; HttpOnly" });
    }
    if (req.url === "/me") {
      const email = sessions.get((req.headers.cookie || "").replace("sid=", ""));
      return email ? send(200, { email }) : send(401, { error: "Sign in required" });
    }
    send(404, {});
  });
}
const t = academy.tests();
t.test("sign up, sign in, then see my account", async () => {
  const app = buildApp();
  assert.equal((await app.request("POST", "/signup", { body: { email: "ada@example.com", password: "pw-1234567890" } })).status, 201);
  assert.equal((await app.request("GET", "/me")).status, 401);
  const signin = await app.request("POST", "/signin", { body: { email: "ada@example.com", password: "pw-1234567890" } });
  const cookie = signin.headers["set-cookie"].split(";")[0];
  assert.deepEqual((await app.request("GET", "/me", { headers: { cookie } })).json(), { email: "ada@example.com" });
});
t.run();
