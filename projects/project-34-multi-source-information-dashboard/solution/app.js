// app.js · draws the widget cards and the health line, and handles refresh and the outage switch. You write this file.

const $ = (id) => document.querySelector("#" + id);
// Creates an element with text.
const el = (tag, cls, text) => Object.assign(document.createElement(tag), { className: cls, textContent: text });

// Shows a loading card for every source.
function renderSkeleton() {
  $("widgets").replaceChildren(...SOURCES.map((s) => {
    const card = el("article", "widget", "");
    card.dataset.id = s.id;
    card.setAttribute("aria-busy", "true");
    card.append(el("h2", "", s.title), el("p", "muted", "Loading…"));
    return card;
  }));
}

// Draws the loaded widgets.
function renderWidgets(results) {
  $("widgets").replaceChildren(...results.map((r) => {
    const card = el("article", r.state === "ok" ? "widget" : "widget error", "");
    card.dataset.id = r.id;
    card.setAttribute("aria-busy", "false");
    card.append(el("h2", "", r.title));
    if (r.state === "ok") card.append(el("p", "headline", r.headline), el("p", "detail muted", r.detail));
    else card.append(el("p", "bad", r.message));
    return card;
  }));
}

// Reloads every source.
async function refresh() {
  renderSkeleton();
  const results = await loadAll(withOutage(SOURCES, $("outage").value));
  renderWidgets(results);
  renderHealth(results);
}

// Draws the health line and the refresh time.
function renderHealth(results) {
  $("health").textContent = healthLine(results);
  $("health").className = results.every((r) => r.state === "ok") ? "ok" : "warn";
  $("updated").textContent = updatedLabel(new Date());
}

renderSkeleton();
let ready = refresh();
$("refresh").addEventListener("click", () => {
  ready = refresh();
});
