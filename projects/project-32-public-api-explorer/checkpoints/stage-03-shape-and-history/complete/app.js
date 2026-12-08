// app.js · draws the request preview, the response panel and the history, and handles the form. You write this file.

const $ = (id) => document.querySelector("#" + id);
let history = [];
let ready = Promise.resolve();

// Shows the URL that Send will request.
function showUrl() {
  $("url").textContent = buildUrl($("path").value, $("query").value);
}

// Keeps the preview in step with the form.
function bindPreview() {
  $("query").addEventListener("input", showUrl);
  $("path").addEventListener("change", showUrl);
}

// Draws a response.
function renderResponse(r) {
  $("status").textContent = describeStatus(r.status);
  $("status").className = r.ok ? "ok" : "bad";
  $("headers").textContent = r.total === null ? "" : "x-total-count: " + r.total;
  $("body").textContent = typeof r.body === "string" ? r.body : JSON.stringify(r.body, null, 2);
  $("shape").textContent = bodyShape(r.body);
}

// Sends the current request.
async function send() {
  const url = buildUrl($("path").value, $("query").value);
  $("status").textContent = "Sending…";
  const r = await sendRequest(url);
  renderResponse(r);
  history = addToHistory(history, { url, path: $("path").value, query: $("query").value, status: r.status });
  renderHistory();
}

// Connects the Send button.
function bindForm() {
  $("request-form").addEventListener("submit", (event) => {
    event.preventDefault();
    ready = send();
  });
}

// Draws the history; each entry loads its request back into the form.
function renderHistory() {
  $("history").replaceChildren(...history.map((h) => {
    const li = document.createElement("li");
    const b = document.createElement("button");
    b.type = "button";
    b.textContent = h.status + " " + h.path + (h.query.trim() ? "?" + h.query.trim() : "");
    b.addEventListener("click", () => {
      $("path").value = h.path;
      $("query").value = h.query;
      showUrl();
    });
    li.append(b);
    return li;
  }));
}

bindPreview();
bindForm();
showUrl();
