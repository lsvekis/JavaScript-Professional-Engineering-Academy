// weather.js · weather requests. Builds URLs, fetches readings and summarizes them. fetchFn is passed in, so tests can swap it.

// The request URL for one city.
function weatherUrl(city, units) {
  // TODO (stage 1): new URL(API_BASE + "/weather"), set the city (trimmed) and units with url.searchParams.set, return url.href
  return "";
}

// One reading as text, e.g. "Lisbon: 19 °C, Sunny".
function formatReading(r) {
  // TODO (stage 1): return "<city>: <temp> °<units>, <condition>"
  return "";
}

// Fetches one reading. Throws an Error with a readable message when the request fails.
async function getWeather(city, units, fetchFn = apiFetch) {
  // TODO (stage 2): reject an empty city with Error("Enter a city."); await fetchFn(weatherUrl(...)); parse the JSON; if !res.ok throw Error(data.error); return the data
  return { city, temp: 0, units: "C", condition: "Not written yet" };
}

// Fetches many cities at once. One failure does not stop the others.
async function getMany(cities, units, fetchFn = apiFetch) {
  // TODO (stage 2): Promise.allSettled over getWeather for every city; map each outcome to { city, ok: true, reading } or { city, ok: false, error: message }
  return [];
}

// How a temperature (°C) feels.
function comfortLabel(tempC) {
  // TODO (stage 3): below 0 Freezing, below 10 Cold, below 20 Mild, below 28 Warm, otherwise Hot
  return "";
}

// Summary of a load: { loaded, failed, warmest } where warmest is a reading or null.
function summarize(results) {
  // TODO (stage 3): count the ok and failed results; warmest is the ok reading with the highest tempC (null when none)
  return { loaded: 0, failed: 0, warmest: null };
}

// Adds a city name to the list.
function addCity(cities, name) {
  // TODO (stage 2): trim; refuse empty ('Enter a city.') and duplicates ignoring capitals ('That city is already on the dashboard.'); return { ok, cities } or { ok: false, error }
  return { ok: false, error: "Not written yet." };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { weatherUrl, formatReading, getWeather, getMany, comfortLabel, summarize, addCity };
}
