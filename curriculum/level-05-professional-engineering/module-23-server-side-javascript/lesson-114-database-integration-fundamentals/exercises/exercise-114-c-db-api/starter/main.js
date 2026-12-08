// createApi(db) resolves (it is async) to a server with:
//   POST /contacts  body { name, email }: name required; email must contain "@"
//                   201 { id, name, email } | 400 { error: "name and a valid email are required" } | 409 { error: "Email already exists" }
//   GET  /contacts?q=text  -> 200 list of contacts whose name contains text (any case), ordered by name; all when q is missing
//   GET  /contacts/:id     -> 200 contact | 404 { error: "Not found" }
(async () => {
  const server = await createApi(academy.db());
  const send = async (m, u, body) => { const r = await server.request(m, u, body ? { body } : {}); console.log(m, u, r.status, r.body); };
  await send("POST", "/contacts", { name: "Ada Lovelace", email: "ada@example.com" });
  await send("POST", "/contacts", { name: "Alan Turing", email: "alan@example.com" });
  await send("POST", "/contacts", { name: "Ada Clone", email: "ada@example.com" });
  await send("POST", "/contacts", { name: "", email: "x" });
  await send("GET", "/contacts?q=ADA");
  await send("GET", "/contacts/5");
})().catch((e) => console.log(e.message));
