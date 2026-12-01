// app.js · draws the 7-day grid and handles ticking, deleting and adding habits. You write this file.

const STORAGE_KEY = "jspa-habits";
const $ = (id) => document.querySelector("#" + id);
const plural = (n, word) => n + " " + word + (n === 1 ? "" : "s");

// Draws the grid from state.
function renderGrid() {
  // TODO (stage 1): header: Habit, the 7 dates (MM-DD), Streak, Rate, Remove. One row per habit: name, a toggle button per day (data-id, data-day, aria-pressed, aria-label 'Name on date'), td.streak, td.rate and a Delete button
}

// Draws the summary line.
function renderSummary() {
  // TODO (stage 2): #summary shows 'n of m habits done today'
}

// Connects the grid buttons (event delegation).
function bindGrid() {
  // TODO (stage 2): one click listener on #grid: a day button toggles that day, a [data-delete] button removes the habit; then update()
}

// Connects the add form.
function bindForm() {
  // TODO (stage 3): submit: addHabit; show the error and aria-invalid, or clear the input and update()
}

// Saves the habits.
function saveHabits(list) {
  // TODO (stage 3): localStorage.setItem(STORAGE_KEY, JSON.stringify(list))
}

// Loads the habits, or the samples when nothing valid is saved.
function loadHabits() {
  // TODO (stage 3): parse inside try/catch; accept an array of habits that each have a name and a days array; otherwise SAMPLE_HABITS
  return SAMPLE_HABITS;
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
