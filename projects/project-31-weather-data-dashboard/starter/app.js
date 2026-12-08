// app.js · draws the city cards, the request preview and the summary, and handles the form. You write this file.

const STORAGE_KEY = "jspa-weather-cities";
const DEFAULT_CITIES = ["Toronto", "Lisbon", "Oslo"];
const $ = (id) => document.querySelector("#" + id);
let results = [];

// Shows the URL the next request will use.
function showRequest() {
  // TODO (stage 1): show weatherUrl(#city value or 'Toronto', #units value) in #request-url
}

// Keeps the request preview up to date while you type.
function bindPreview() {
  // TODO (stage 1): an input listener on #city calls showRequest()
}

// Draws one card per result and the summary line.
function renderCards() {
  // TODO (stage 2): one <li> per result: ok → formatReading in .reading plus a badge with comfortLabel(reading.tempC); failed → class failed and '<city>: <error>'. Then the summary
}

// Loads every city.
async function loadDashboard() {
  // TODO (stage 2): await getMany(cities, units), store the results, renderCards()
}

// Draws the summary line.
function renderSummary() {
  // TODO (stage 3): #summary: 'Loaded n of m cities.' plus ' Warmest: <city> (<tempC> °C).' when there is one
}

// Connects the form and the units menu.
function bindForm() {
  // TODO (stage 2): submit: addCity; on error show it; otherwise fetch the new city with getMany([city]), append the result, save and renderCards(). a units change updates the preview and reloads
}

// Saves the city names.
function saveCities(list) {
  // TODO (stage 3): localStorage.setItem(STORAGE_KEY, JSON.stringify(list))
}

// Loads the saved cities, or the defaults.
function loadCities() {
  // TODO (stage 3): parse in try/catch; accept a non-empty array of strings, otherwise DEFAULT_CITIES
  return DEFAULT_CITIES;
}

let cities = loadCities();
bindPreview();
bindForm();
showRequest();
let ready = loadDashboard();
