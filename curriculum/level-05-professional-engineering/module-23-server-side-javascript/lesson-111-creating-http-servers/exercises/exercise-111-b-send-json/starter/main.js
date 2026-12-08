// sendJson(res, status, data) sets the status, sets Content-Type to "application/json; charset=utf-8",
// sets Content-Length to the BYTE length of the JSON text, and ends the response with the JSON.
const server = academy.createServer((req, res) => sendJson(res, 200, { city: "Zürich", temp: 4 }));
server.request("GET", "/").then((r) => console.log(r.status, r.headers["content-type"], r.headers["content-length"], r.body));
