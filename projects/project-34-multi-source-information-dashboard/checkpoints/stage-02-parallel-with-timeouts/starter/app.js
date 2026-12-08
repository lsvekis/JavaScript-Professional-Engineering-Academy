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
  // TODO (stage 2): replace each card: ok → .headline and .detail; error → class 'widget error' and the message; aria-busy false
}

// Reloads every source.
async function refresh() {
  // TODO (stage 2): renderSkeleton(); results = await loadAll(withOutage(SOURCES, #outage value)); renderWidgets; renderHealth
}

// Draws the health line and the refresh time.
function renderHealth(results) {
  // TODO (stage 3): #health gets healthLine(results) with class ok or warn; #updated gets updatedLabel(new Date())
}

renderSkeleton();
let ready = refresh();
$("refresh").addEventListener("click", () => {
  ready = refresh();
});
