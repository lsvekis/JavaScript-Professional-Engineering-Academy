// app.js · builds the widgets from small reusable component functions and handles the settings. You write this file.

const STORAGE_KEY = "jspa-dashboard";
const $ = (id) => document.querySelector("#" + id);
let cardCount = 0;

function defaultState() {
  return { settings: { ...DEFAULT_SETTINGS }, order: [...DEFAULT_ORDER], water: 0, tasks: SAMPLE_TASKS };
}

// Reusable component: a titled, labelled widget.
function card(title, body) {
  // TODO (stage 1): create <section class="widget">, an <h2> with a unique id, aria-labelledby pointing at it, then append body
}

// Widget: today's tasks.
function tasksWidget() {
  // TODO (stage 1): a <p class="summary"> with taskSummary and a list of checkboxes (data-index) wrapped in labels; return card(WIDGETS.tasks, body)
}

// Widget: water counter.
function waterWidget() {
  // TODO (stage 1): <p id="water-count"> ('1 glass' / 'n glasses') and two buttons with data-action water-remove / water-add and aria-labels
}

// Widget: quote of the day.
function quoteWidget() {
  // TODO (stage 1): a <blockquote> with quoteFor(DAY_NUMBER, QUOTES)
}

// Widget: focus hours as a bar chart.
function hoursWidget() {
  // TODO (stage 1): a list with one row per hoursBars entry: the day, a .track holding a .bar with style.width = percent + '%', and the hours
}

// Draws the visible widgets in order.
function renderDashboard() {
  // TODO (stage 1): clear #widgets and append BUILDERS[name]() for each visible widget, setting data-widget on each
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
