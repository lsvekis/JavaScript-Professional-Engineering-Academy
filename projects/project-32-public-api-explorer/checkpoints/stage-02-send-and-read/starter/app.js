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
  // TODO (stage 2): #status gets describeStatus with class ok or bad; #headers shows 'x-total-count: n' when total is not null; #body shows JSON.stringify(body, null, 2) for objects, else the text
}

// Sends the current request.
async function send() {
  // TODO (stage 2): await sendRequest(url), renderResponse, then history = addToHistory(history, { url, path, query, status }) and renderHistory()
}

// Connects the Send button.
function bindForm() {
  // TODO (stage 2): submit (prevent the default) sets ready = send()
}

// Draws the history; each entry loads its request back into the form.
function renderHistory() {
  // TODO (stage 3): one <li><button> per entry with text '<status> <path>?<query>' (no ? when the query is empty); clicking puts path and query back into the form and shows the URL
}

bindPreview();
bindForm();
showUrl();
