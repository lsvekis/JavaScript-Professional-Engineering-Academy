// app.js · builds the widgets from small reusable component functions and handles the settings. You write this file.

const STORAGE_KEY = "jspa-dashboard";
const $ = (id) => document.querySelector("#" + id);
let cardCount = 0;

function defaultState() {
  return { settings: { ...DEFAULT_SETTINGS }, order: [...DEFAULT_ORDER], water: 0, tasks: SAMPLE_TASKS };
}

// Reusable component: a titled, labelled widget.
function card(title, body) {
  const section = document.createElement("section");
  section.className = "widget";
  const h2 = document.createElement("h2");
  h2.id = "widget-title-" + ++cardCount;
  h2.textContent = title;
  section.setAttribute("aria-labelledby", h2.id);
  section.append(h2, body);
  return section;
}

// Widget: today's tasks.
function tasksWidget() {
  const body = document.createElement("div");
  const summary = document.createElement("p");
  summary.className = "summary";
  summary.textContent = taskSummary(state.tasks);
  const list = document.createElement("ul");
  list.className = "list";
  state.tasks.forEach((task, i) => {
    const li = document.createElement("li");
    const label = document.createElement("label");
    const box = document.createElement("input");
    box.type = "checkbox";
    box.checked = task.done;
    box.dataset.index = i;
    label.append(box, " " + task.text);
    li.append(label);
    list.append(li);
  });
  body.append(summary, list);
  return card(WIDGETS.tasks, body);
}

// Widget: water counter.
function waterWidget() {
  const body = document.createElement("div");
  const count = document.createElement("p");
  count.id = "water-count";
  count.setAttribute("aria-live", "polite");
  count.textContent = state.water + (state.water === 1 ? " glass" : " glasses");
  const row = document.createElement("div");
  row.className = "row";
  for (const [action, text, label] of [["water-remove", "−", "Remove a glass of water"], ["water-add", "+", "Add a glass of water"]]) {
    const b = document.createElement("button");
    b.type = "button";
    b.dataset.action = action;
    b.textContent = text;
    b.setAttribute("aria-label", label);
    row.append(b);
  }
  body.append(count, row);
  return card(WIDGETS.water, body);
}

// Widget: quote of the day.
function quoteWidget() {
  const q = document.createElement("blockquote");
  q.textContent = quoteFor(DAY_NUMBER, QUOTES);
  return card(WIDGETS.quote, q);
}

// Widget: focus hours as a bar chart.
function hoursWidget() {
  const list = document.createElement("ul");
  list.className = "list hours";
  for (const b of hoursBars(HOURS)) {
    const li = document.createElement("li");
    const day = document.createElement("span");
    day.textContent = b.day;
    const track = document.createElement("div");
    track.className = "track";
    const bar = document.createElement("div");
    bar.className = "bar";
    bar.style.width = b.percent + "%";
    track.append(bar);
    const value = document.createElement("span");
    value.textContent = b.hours + " h";
    li.append(day, track, value);
    list.append(li);
  }
  return card(WIDGETS.hours, list);
}

// Draws the visible widgets in order.
function renderDashboard() {
  const els = visibleWidgets(state.settings, state.order).map((name) => {
    const el = BUILDERS[name]();
    el.dataset.widget = name;
    return el;
  });
  $("widgets").replaceChildren(...els);
}

// Draws the settings list.
function renderSettings() {
  // TODO (stage 2): one <li> per widget in order: a labelled checkbox (id show-name, data-widget) and Up/Down buttons (data-move, data-dir, aria-label 'Move Title up/down')
}

// Connects the settings and the widgets.
function bindEvents() {
  // TODO (stage 2): delegated listeners: #settings change (toggleWidget) and click (moveWidget); #widgets click (water buttons) and change (task checkboxes). Each builds a new state and calls update()
}

// Saves the whole dashboard state.
function saveState(s) {
  // TODO (stage 3): localStorage.setItem(STORAGE_KEY, JSON.stringify(s))
}

// Loads the state, keeping only valid parts.
function loadState() {
  // TODO (stage 3): parse inside try/catch; run each part through mergeSettings, validOrder, changeWater(…, 0) and an array check; defaultState() when nothing usable is saved
  return defaultState();
}

const BUILDERS = { tasks: tasksWidget, water: waterWidget, quote: quoteWidget, hours: hoursWidget };

function update(next) {
  state = next;
  saveState(state);
  render();
}

function render() {
  renderSettings();
  renderDashboard();
}

let state = loadState();
render();
bindEvents();
