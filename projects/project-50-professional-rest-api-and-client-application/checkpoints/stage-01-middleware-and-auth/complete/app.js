// app.js · the client application: it signs in with a practice token, lists, creates and deletes projects, and shows the API's errors where they belong. You write this file.

const $ = (id) => document.querySelector("#" + id);
const server = createApp({ store: createProjectStore(SEED) });
let ready = Promise.resolve();
// The transport (provided). In the academy, or opened as a file, the API runs in this page;
// served by node server.js, the client talks to it over HTTP with fetch().
const inPage = typeof academy === "object" || location.protocol === "file:";
async function api(method, path, body) {
  const token = $("user").value;
  const headers = token ? { authorization: "Bearer " + token } : {};
  if (inPage) return server.handle({ method, url: path, headers, body: body === undefined ? null : JSON.stringify(body) });
  const res = await fetch(path, { method, headers: { ...headers, "Content-Type": "application/json" }, body: body === undefined ? undefined : JSON.stringify(body) });
  return { status: res.status, headers: {}, body: res.status === 204 ? undefined : await res.json() };
}

// Draws the project list.
function renderProjects(list) {
  // TODO (stage 3): one <li> per project: a <span> '<name> · <status> · <owner>' and a Delete button with data-id; 'No projects.' when empty
}

// Loads who is signed in and the projects.
async function refresh() {
  // TODO (stage 3): GET /api/me: 401 → 'Not signed in.', the error in #error and an empty list; otherwise 'Signed in as <name> (<role>)' and GET /api/projects with ?status= from #filter; then renderLog()
}

// Shows an API response's errors in the right place. Returns true on success.
function handleResult(res) {
  // TODO (stage 3): turn a response into messages: 422 → field errors under the form (aria-invalid on #name); 401/403/404/500 → #error; success clears both and returns true
}

// Connects the form, the delete buttons and the menus.
function bindEvents() {
  // TODO (stage 3): submit → POST /api/projects { name, status }; on success clear the name and refresh. Delete clicks → DELETE /api/projects/<id>; on success refresh. #user and #filter changes refresh
}

// Shows the server's request log (in-page mode only; node server.js keeps it on the server).
function renderLog() {
  // TODO (stage 3): one <li> per server.log entry: 'METHOD path → status (user)'
}

bindEvents();
ready = refresh();
