const users = { ada: { name: "Ada" } };
const server = academy.createServer((req, res) => {
  let ended = false;
  const end = (s, body) => { if (ended) throw new Error("write after end"); ended = true; res.statusCode = s; res.end(JSON.stringify(body)); };
  const user = users[req.url.slice(1)];
  if (!user) { end(404, { error: "No such user" }); console.log("handler finished cleanly"); return; }
  end(200, user);
  console.log("handler finished cleanly");
});
server.request("GET", "/grace").then((r) => console.log(r.status, r.body));
