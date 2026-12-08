// app.js · the API console (provided).

// app.js · the API console (provided). It calls the same handler that server.js serves over HTTP.
const $ = (id) => document.querySelector("#" + id);
const STATUS_TEXT = { 200: "OK", 201: "Created", 204: "No Content", 400: "Bad Request", 401: "Unauthorized", 403: "Forbidden", 404: "Not Found", 405: "Method Not Allowed", 422: "Unprocessable Content", 429: "Too Many Requests", 500: "Internal Server Error" };
let ready = Promise.resolve();
let last = null; // the last response, for tests
const store = createStore(SEED);
// Sends a request straight to the handler (server.js does the same over HTTP).
async function call(method, path, body) {
  return handle({ method, url: path, body }, store);
}
// Sends the request in the form and shows the response.
async function send() {
  const method = $("method").value;
  const body = method === "POST" || method === "PATCH" ? $("body").value : null;
  const r = await call(method, $("path").value.trim(), body);
  last = r;
  $("status").textContent = r.status + " " + (STATUS_TEXT[r.status] || "");
  $("status").className = r.status < 400 ? "ok" : "bad";
  $("headers").textContent = Object.entries(r.headers || {}).map(([k, v]) => k + ": " + v).join("\n");
  $("response").textContent = r.body === undefined ? "(no body)" : JSON.stringify(r.body, null, 2);
}
$("request").addEventListener("submit", (event) => {
  event.preventDefault();
  ready = send();
});
document.querySelector(".examples").addEventListener("click", (event) => {
  const b = event.target.closest("[data-req]");
  if (!b) return;
  const [method, path, body] = JSON.parse(b.dataset.req);
  $("method").value = method;
  $("path").value = path;
  $("body").value = body || "";
  ready = send();
});
