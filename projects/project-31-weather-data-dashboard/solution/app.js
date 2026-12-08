// app.js · draws the city cards, the request preview and the summary, and handles the form. You write this file.

const STORAGE_KEY = "jspa-weather-cities";
const DEFAULT_CITIES = ["Toronto", "Lisbon", "Oslo"];
const $ = (id) => document.querySelector("#" + id);
let results = [];

// Shows the URL the next request will use.
function showRequest() {
  $("request-url").textContent = weatherUrl($("city").value || "Toronto", $("units").value);
}

// Keeps the request preview up to date while you type.
function bindPreview() {
  $("city").addEventListener("input", showRequest);
}

// Draws one card per result and the summary line.
function renderCards() {
  $("cards").replaceChildren(...results.map((r) => {
    const li = document.createElement("li");
    li.dataset.city = r.city;
    if (r.ok) {
      const text = document.createElement("span");
      text.className = "reading";
      text.textContent = formatReading(r.reading);
      const badge = document.createElement("span");
      badge.className = "badge";
      badge.textContent = comfortLabel(r.reading.tempC);
      li.append(text, badge);
    } else {
      li.className = "failed";
      li.textContent = r.city + ": " + r.error;
    }
    return li;
  }));
  renderSummary();
}

// Loads every city.
async function loadDashboard() {
  $("summary").textContent = "Loading…";
  results = await getMany(cities, $("units").value);
  renderCards();
}

// Draws the summary line.
function renderSummary() {
  const s = summarize(results);
  $("summary").textContent = "Loaded " + s.loaded + " of " + results.length + " cities." + (s.warmest ? " Warmest: " + s.warmest.city + " (" + s.warmest.tempC + " °C)." : "");
}

// Connects the form and the units menu.
function bindForm() {
  $("units").addEventListener("change", () => {
    showRequest();
    ready = loadDashboard();
  });
  $("city-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const r = addCity(cities, $("city").value);
    $("city-error").textContent = r.ok ? "" : r.error;
    $("city").setAttribute("aria-invalid", String(!r.ok));
    if (!r.ok) return;
    cities = r.cities;
    saveCities(cities);
    $("city").value = "";
    showRequest();
    ready = getMany([cities.at(-1)], $("units").value).then((more) => {
      results = [...results, ...more];
      renderCards();
    });
  });
}

// Saves the city names.
function saveCities(list) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(list));
}

// Loads the saved cities, or the defaults.
function loadCities() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
    return Array.isArray(saved) && saved.length && saved.every((c) => typeof c === "string") ? saved : DEFAULT_CITIES;
  } catch (e) {
    return DEFAULT_CITIES;
  }
}

let cities = loadCities();
bindPreview();
bindForm();
showRequest();
let ready = loadDashboard();
