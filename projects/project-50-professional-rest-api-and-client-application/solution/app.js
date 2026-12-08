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
  $("projects").replaceChildren(...(list.length ? list.map((p) => {
    const li = document.createElement("li");
    const text = Object.assign(document.createElement("span"), { textContent: p.name + " · " + p.status + " · " + p.owner });
    const del = Object.assign(document.createElement("button"), { type: "button", className: "secondary", textContent: "Delete" });
    del.dataset.id = p.id;
    li.append(text, del);
    return li;
  }) : [Object.assign(document.createElement("li"), { textContent: "No projects." })]));
}

// Loads who is signed in and the projects.
async function refresh() {
  const me = await api("GET", "/api/me");
  if (me.status === 401) {
    $("who").textContent = "Not signed in.";
    $("error").textContent = me.body.error;
    renderProjects([]);
  } else {
    $("who").textContent = "Signed in as " + me.body.name + " (" + me.body.role + ")";
    const filter = $("filter").value;
    const list = await api("GET", "/api/projects" + (filter ? "?status=" + encodeURIComponent(filter) : ""));
    renderProjects(list.body);
  }
  renderLog();
}

// Shows an API response's errors in the right place. Returns true on success.
function handleResult(res) {
  const fields = (res.status === 422 && res.body.fields) || {};
  $("name-error").textContent = fields.name || fields.status || "";
  $("name").setAttribute("aria-invalid", String(Boolean(fields.name)));
  $("error").textContent = res.status >= 400 && res.status !== 422 ? res.body.error : "";
  return res.status < 400;
}

// Connects the form, the delete buttons and the menus.
function bindEvents() {
  $("create").addEventListener("submit", (event) => {
    event.preventDefault();
    ready = api("POST", "/api/projects", { name: $("name").value, status: $("status").value }).then(async (res) => {
      if (handleResult(res)) {
        $("name").value = "";
        await refresh();
      } else renderLog();
    });
  });
  $("projects").addEventListener("click", (event) => {
    const b = event.target.closest("[data-id]");
    if (!b) return;
    ready = api("DELETE", "/api/projects/" + b.dataset.id).then(async (res) => {
      if (handleResult(res)) await refresh();
      else renderLog();
    });
  });
  for (const id of ["user", "filter"]) {
    $(id).addEventListener("change", () => {
      $("error").textContent = "";
      ready = refresh();
    });
  }
}

// Shows the server's request log (in-page mode only; node server.js keeps it on the server).
function renderLog() {
  $("log").replaceChildren(...server.log.map((e) => Object.assign(document.createElement("li"), { textContent: e.method + " " + e.path + " → " + e.status + (e.user ? " (" + e.user + ")" : "") })));
}

bindEvents();
ready = refresh();
