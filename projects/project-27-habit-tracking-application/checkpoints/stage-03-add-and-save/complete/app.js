// app.js · draws the 7-day grid and handles ticking, deleting and adding habits. You write this file.

const STORAGE_KEY = "jspa-habits";
const $ = (id) => document.querySelector("#" + id);
const plural = (n, word) => n + " " + word + (n === 1 ? "" : "s");

// Draws the grid from state.
function renderGrid() {
  const days = lastDays(TODAY, 7);
  const head = document.createElement("tr");
  for (const text of ["Habit", ...days.map((d) => d.slice(5)), "Streak", "Rate", "Remove"]) {
    const th = document.createElement("th");
    th.scope = "col";
    th.textContent = text;
    head.append(th);
  }
  $("grid").tHead.replaceChildren(head);
  const rows = habits.map((habit) => {
    const tr = document.createElement("tr");
    const name = document.createElement("th");
    name.scope = "row";
    name.textContent = habit.name;
    tr.append(name);
    for (const day of days) {
      const td = document.createElement("td");
      const b = document.createElement("button");
      b.type = "button";
      b.dataset.id = habit.id;
      b.dataset.day = day;
      b.setAttribute("aria-pressed", String(isDone(habit, day)));
      b.setAttribute("aria-label", habit.name + " on " + day);
      b.textContent = isDone(habit, day) ? "✓" : "–";
      td.append(b);
      tr.append(td);
    }
    const s = document.createElement("td");
    s.className = "streak";
    s.textContent = plural(streak(habit, TODAY), "day");
    const r = document.createElement("td");
    r.className = "rate";
    r.textContent = completionRate(habit, TODAY, 7) + "%";
    const del = document.createElement("td");
    const b = document.createElement("button");
    b.type = "button";
    b.className = "secondary";
    b.dataset.delete = habit.id;
    b.textContent = "Delete";
    b.setAttribute("aria-label", "Delete " + habit.name);
    del.append(b);
    tr.append(s, r, del);
    return tr;
  });
  $("grid").tBodies[0].replaceChildren(...rows);
}

// Draws the summary line.
function renderSummary() {
  $("summary").textContent = doneToday(habits, TODAY) + " of " + plural(habits.length, "habit") + " done today";
}

// Connects the grid buttons (event delegation).
function bindGrid() {
  $("grid").addEventListener("click", (event) => {
    const b = event.target.closest("button");
    if (!b) return;
    if (b.dataset.delete) {
      habits = habits.filter((h) => h.id !== Number(b.dataset.delete));
    } else {
      habits = toggleDay(habits, Number(b.dataset.id), b.dataset.day);
    }
    update();
  });
}

// Connects the add form.
function bindForm() {
  $("habit-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const r = addHabit(habits, $("habit-name").value);
    $("habit-error").textContent = r.ok ? "" : r.error;
    $("habit-name").setAttribute("aria-invalid", String(!r.ok));
    if (!r.ok) return;
    habits = r.habits;
    $("habit-name").value = "";
    update();
  });
}

// Saves the habits.
function saveHabits(list) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(list));
}

// Loads the habits, or the samples when nothing valid is saved.
function loadHabits() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
    const valid = Array.isArray(saved) && saved.every((h) => typeof h.name === "string" && Array.isArray(h.days));
    return valid ? saved : SAMPLE_HABITS;
  } catch (e) {
    return SAMPLE_HABITS;
  }
}

function update() {
  saveHabits(habits);
  renderGrid();
  renderSummary();
}

let habits = loadHabits();
$("today").textContent = TODAY;
renderGrid();
renderSummary();
bindGrid();
bindForm();
