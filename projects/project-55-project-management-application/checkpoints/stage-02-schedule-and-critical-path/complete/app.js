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
  const rows = schedule(tasks, START);
  const a = analyzeSchedule(tasks);
  $("schedule").replaceChildren(...rows.map((r) => {
    const t = tasks.find((x) => x.id === r.id);
    const tr = document.createElement("tr");
    tr.dataset.id = r.id;
    const box = Object.assign(document.createElement("input"), { type: "checkbox", checked: t.done });
    box.dataset.done = r.id;
    box.setAttribute("aria-label", "Done: " + t.title);
    const slack = a.slack[r.id] === 0 ? "0 days (critical)" : a.slack[r.id] + " days";
    const cells = [box, t.title, t.owner, day(r.startDate) + " – " + day(r.endDate), slack, statusOf(tasks, r.id)];
    for (const c of cells) {
      const td = document.createElement("td");
      td.append(c);
      tr.append(td);
    }
    return tr;
  }));
  const last = rows.reduce((m, r) => (r.end > m.end ? r : m), rows[0]);
  $("summary").textContent = "Critical path: " + a.critical.map(titleOf).join(" → ") + " · " + a.finish + " days · ends " + new Date(last.endDate + "T00:00:00Z").toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" });
}

// The timeline chart.
function renderGantt() {
  const a = analyzeSchedule(tasks);
  $("gantt").replaceChildren(...schedule(tasks, START).map((r) => {
    const row = Object.assign(document.createElement("div"), { className: "gantt-row" });
    const bar = Object.assign(document.createElement("div"), { className: "gantt-bar", textContent: r.title });
    if (a.critical.includes(r.id)) bar.classList.add("crit");
    if (tasks.find((t) => t.id === r.id).done) bar.classList.add("done");
    bar.style.left = (r.start / a.finish) * 100 + "%";
    bar.style.width = ((r.end - r.start) / a.finish) * 100 + "%";
    bar.setAttribute("role", "img");
    bar.setAttribute("aria-label", r.title + ": day " + (r.start + 1) + " to " + r.end);
    row.append(bar);
    return row;
  }));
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
