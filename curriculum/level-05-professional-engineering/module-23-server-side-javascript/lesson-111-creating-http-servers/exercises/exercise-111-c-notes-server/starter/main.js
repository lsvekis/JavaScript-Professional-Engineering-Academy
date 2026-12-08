// createNotesServer() returns a server with:
//   GET  /notes        -> 200 [{ id, text }, ...]
//   POST /notes        -> body { text }; text must be a non-empty string (after trim) of at most 200 chars
//                         201 { id, text } (ids start at 1), or 400 { error: "text is required" } / { error: "text is too long" }
//                         invalid JSON -> 400 { error: "Invalid JSON" }
//   GET  /notes/:id    -> 200 { id, text } or 404 { error: "Not found" }
//   anything else      -> 404 { error: "Not found" }
const server = createNotesServer();
(async () => {
  const show = async (m, u, body) => { const r = await server.request(m, u, body === undefined ? {} : { body }); console.log(m, u, r.status, r.body); };
  await show("POST", "/notes", { text: "  Buy milk " });
  await show("POST", "/notes", { text: "" });
  await show("GET", "/notes");
  await show("GET", "/notes/1");
  await show("GET", "/notes/7");
})().catch((e) => console.log(e.message));
