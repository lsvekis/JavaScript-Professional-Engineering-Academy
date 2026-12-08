const users = [];
const server = academy.createServer(async (req, res) => {
  const body = await req.json();
  const user = { id: users.length + 1, name: body.name };
  users.push(user);
  res.statusCode = 201;
  res.setHeader("Location", "/users/" + user.id);
  res.setHeader("Content-Type", "application/json");
  res.end(JSON.stringify(user));
});
server.request("POST", "/users", { body: { name: "Ada" } }).then((r) => console.log(r.status, r.headers.location, r.body));
