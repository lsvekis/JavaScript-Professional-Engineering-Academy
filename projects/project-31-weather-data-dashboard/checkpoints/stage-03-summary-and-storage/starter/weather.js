// weather.js · weather requests. Builds URLs, fetches readings and summarizes them. fetchFn is passed in, so tests can swap it.

// The request URL for one city.
function weatherUrl(city, units) {
  const url = new URL(API_BASE + "/weather");
  url.searchParams.set("city", city.trim());
  url.searchParams.set("units", units);
  return url.href;
}

// One reading as text, e.g. "Lisbon: 19 °C, Sunny".
function formatReading(r) {
  return r.city + ": " + r.temp + " °" + r.units + ", " + r.condition;
}

// Fetches one reading. Throws an Error with a readable message when the request fails.
async function getWeather(city, units, fetchFn = apiFetch) {
  if (city.trim() === "") throw new Error("Enter a city.");
  const res = await fetchFn(weatherUrl(city, units));
  const data = await res.json();
  if (!res.ok) throw new Error(data.error || "Request failed with status " + res.status);
  return data;
}

// Fetches many cities at once. One failure does not stop the others.
async function getMany(cities, units, fetchFn = apiFetch) {
  const outcomes = await Promise.allSettled(cities.map((c) => getWeather(c, units, fetchFn)));
  return outcomes.map((o, i) => (o.status === "fulfilled" ? { city: cities[i], ok: true, reading: o.value } : { city: cities[i], ok: false, error: o.reason.message }));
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
  const city = name.trim();
  if (city === "") return { ok: false, error: "Enter a city." };
  if (cities.some((c) => c.toLowerCase() === city.toLowerCase())) return { ok: false, error: "That city is already on the dashboard." };
  return { ok: true, cities: [...cities, city] };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { weatherUrl, formatReading, getWeather, getMany, comfortLabel, summarize, addCity };
}
