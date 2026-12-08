// app.js · draws the task order, the schedule table, the timeline chart, progress and the add-task form, and handles completing tasks. You write this file.

const KEY = "jspa-plan";
const $ = (id) => document.querySelector("#" + id);
let tasks = loadTasks();
const day = (iso) => new Date(iso + "T00:00:00Z").toLocaleDateString("en-GB", { day: "numeric", month: "short", timeZone: "UTC" });
const titleOf = (id) => tasks.find((t) => t.id === id).title;

// The order of work.
function renderOrder() {
  try {
    $("order").replaceChildren(...topoSort(tasks).map((id) => {
      const t = tasks.find((x) => x.id === id);
      const after = t.deps.length ? " · after " + t.deps.map(titleOf).join(", ") : "";
      return Object.assign(document.createElement("li"), { textContent: t.title + " · " + t.days + " days · " + t.owner + after });
    }));
    return true;
  } catch (error) {
    $("plan-error").textContent = error.message;
    return false;
  }
}

// The schedule table and the summary.
function renderSchedule() {
  // TODO (stage 2): a row per scheduled task: done checkbox (data-done, aria-label), title, owner, '2 Mar – 3 Mar', slack ('0 days (critical)' or 'n days'), statusOf; #summary 'Critical path: … · 14 days · ends 15 Mar 2026'
}

// The timeline chart.
function renderGantt() {
  // TODO (stage 2): a .gantt-row per task with a .gantt-bar at left = start/finish %, width = days/finish %; class crit for critical tasks, done for done ones; role=img with an aria-label like 'Build the site: day 7 to 11'
}

// Progress.
function renderProgress() {
  // TODO (stage 3): the progress bar (aria-valuenow, width) and '#progress-text' '1 of 6 tasks done · 12%'
}

// Completing and reopening tasks.
function bindToggle() {
  // TODO (stage 3): checkbox change → toggleDone in try/catch; on error show it in #plan-error and undo the tick; on success clear the error, save and render
}

// The add-task form.
function bindForm() {
  // TODO (stage 3): on submit validateNewTask with { title, owner, days: Number, deps }; show errors or add { id: slug of the title, …, done: false }, save, reset and render
}

// The 'Starts after' choices.
function renderDepChoices() {
  // TODO (stage 3): a legend plus one checkbox per task (value = id)
}

// Saves the plan.
function save() {
  // TODO (stage 3): save writes tasks to KEY
}

// Loads the plan.
function loadTasks() {
  // TODO (stage 3): parse KEY in try/catch; use it only when it is an array that topoSort accepts; otherwise a copy of PLAN
  return structuredClone(PLAN);
}

function render() {
  if (!renderOrder()) return;
  renderSchedule();
  renderGantt();
  renderProgress();
  renderDepChoices();
}
bindToggle();
bindForm();
render();
