"""Level 4 projects 31–35. Asynchronous code, networking, classes and modules. API projects call the
practice API through apiFetch: on the website fetch() reaches the academy's practice API, and a downloaded
copy falls back to offlineFetch (same fictional data, no network). Built with project_kit."""
from project_kit import sec, prompts

SCOPE4 = "Level 4 adds asynchronous code, networking, classes and modules, so you write both files. Network calls go to the academy's practice API at https://api.example.com (fictional data, no key). A downloaded copy uses `practice-api.js`, an offline copy of the same data, so it works with no network."

PRACTICE_API = r'''
// practice-api.js · an offline copy of the practice API (provided; fictional data).
// On the academy website fetch() to https://api.example.com is answered by the academy's practice API.
// A downloaded copy has no practice API, so apiFetch falls back to offlineFetch: same data, no network.
// To call a real service, change API_BASE and use fetch directly.
const API_BASE = "https://api.example.com";
const PRACTICE_DATA = {
  weather: {
    toronto: { city: "Toronto", tempC: 4, condition: "Cloudy" },
    lisbon: { city: "Lisbon", tempC: 19, condition: "Sunny" },
    oslo: { city: "Oslo", tempC: -3, condition: "Snow" },
  },
  products: [
    { id: 1, name: "Desk lamp", price: 24.99, category: "home", stock: 12 },
    { id: 2, name: "Notebook", price: 4.5, category: "office", stock: 40 },
    { id: 3, name: "Water bottle", price: 12, category: "outdoor", stock: 0 },
    { id: 4, name: "Gel pens", price: 3.25, category: "office", stock: 25 },
    { id: 5, name: "Camping mug", price: 9.75, category: "outdoor", stock: 7 },
    { id: 6, name: "Plant pot", price: 15, category: "home", stock: 3 },
  ],
  users: [
    { id: 1, name: "Ada Park", email: "ada@example.com", role: "admin" },
    { id: 2, name: "Ben Ito", email: "ben@example.com", role: "editor" },
    { id: 3, name: "Cy Moreau", email: "cy@example.com", role: "viewer" },
  ],
  todos: [
    { id: 1, title: "Read the fetch chapter", done: true },
    { id: 2, title: "Build the weather widget", done: false },
    { id: 3, title: "Write retry tests", done: false },
  ],
  flaky: {},
};
const offlineFetch = async (input, options = {}) => {
  const url = new URL(String(input));
  const q = url.searchParams;
  const parts = url.pathname.split("/").filter(Boolean);
  const signal = options.signal;
  const aborted = () => (signal && signal.reason !== undefined ? signal.reason : new DOMException("This operation was aborted", "AbortError"));
  const send = (status, body, headers = {}) => new Response(body === undefined ? null : JSON.stringify(body), { status, headers: { "Content-Type": "application/json", ...headers } });
  if (parts[0] === "slow") {
    const ms = Math.min(Number(q.get("ms")) || 1000, 4000);
    await new Promise((resolve, reject) => {
      if (signal && signal.aborted) return reject(aborted());
      const id = setTimeout(resolve, ms);
      if (signal) signal.addEventListener("abort", () => { clearTimeout(id); reject(aborted()); }, { once: true });
    });
    return send(200, { ok: true, waited: ms });
  }
  if (signal && signal.aborted) throw aborted();
  await Promise.resolve();
  if (parts[0] === "weather") {
    const city = (q.get("city") || "").trim();
    if (!city) return send(400, { error: "The city parameter is required." });
    const w = PRACTICE_DATA.weather[city.toLowerCase()];
    if (!w) return send(404, { error: "No weather for " + city });
    const f = q.get("units") === "f";
    return send(200, { ...w, units: f ? "F" : "C", temp: f ? Math.round(w.tempC * 9 / 5 + 32) : w.tempC });
  }
  if (parts[0] === "products") {
    if (parts[1]) {
      const item = PRACTICE_DATA.products.find((p) => String(p.id) === parts[1]);
      return item ? send(200, item) : send(404, { error: "Product " + parts[1] + " not found" });
    }
    let list = PRACTICE_DATA.products.slice();
    if (q.get("category")) list = list.filter((p) => p.category === q.get("category"));
    if (q.get("q")) list = list.filter((p) => p.name.toLowerCase().includes(q.get("q").toLowerCase()));
    if (q.get("maxPrice")) list = list.filter((p) => p.price <= Number(q.get("maxPrice")));
    if (q.get("inStock") === "true") list = list.filter((p) => p.stock > 0);
    if (q.get("sort") === "price") list.sort((a, b) => a.price - b.price);
    const total = list.length;
    if (q.get("limit")) {
      const limit = Math.max(1, Number(q.get("limit")) || 1);
      const page = Math.max(1, Number(q.get("page")) || 1);
      list = list.slice((page - 1) * limit, page * limit);
    }
    return send(200, list, { "X-Total-Count": String(total) });
  }
  if (parts[0] === "users") {
    if (!parts[1]) return send(200, PRACTICE_DATA.users);
    const u = PRACTICE_DATA.users.find((x) => String(x.id) === parts[1]);
    return u ? send(200, u) : send(404, { error: "User " + parts[1] + " not found" });
  }
  if (parts[0] === "todos" && (options.method || "GET") === "GET") return send(200, PRACTICE_DATA.todos);
  if (parts[0] === "status" && Number(parts[1]) >= 200) {
    const code = Number(parts[1]);
    return code === 204 ? new Response(null, { status: 204 }) : send(code, { status: code, message: "Status " + code });
  }
  if (parts[0] === "flaky") {
    const key = q.get("key") || "default";
    const fails = Number(q.get("fails") ?? 2);
    PRACTICE_DATA.flaky[key] = (PRACTICE_DATA.flaky[key] || 0) + 1;
    const n = PRACTICE_DATA.flaky[key];
    return n <= fails ? send(503, { error: "Temporarily unavailable, try again", attempt: n }, { "Retry-After": "1" }) : send(200, { ok: true, attempt: n });
  }
  return send(404, { error: "No such endpoint: " + url.pathname });
};
// The website defines `academy`; a downloaded copy does not.
const apiFetch = typeof academy === "object" ? (url, options) => fetch(url, options) : offlineFetch;
'''

# ---------------------------------------------------------------- Project 31
P31 = dict(
 number=31, level=4, appTitle="Weather Data Dashboard", logicFile="weather.js", dataFile="practice-api.js", data=PRACTICE_API, dataGlobal=True,
 logicIntro="weather requests. Builds URLs, fetches readings and summarizes them. fetchFn is passed in, so tests can swap it.",
 appIntro="draws the city cards, the request preview and the summary, and handles the form. You write this file.",
 summary="A weather dashboard that requests several cities at once, shows a card per city, survives a city that fails, switches units and remembers your cities.",
 problem="A dashboard that calls a weather service has to build correct request URLs, wait for several requests at once, show the cities that worked even when one fails, and explain errors in words. The practice API answers for Toronto, Lisbon and Oslo and returns 404 for other cities, which is exactly the failure the dashboard must handle.",
 scope=SCOPE4,
 requirements=["Build request URLs with URL and URLSearchParams: /weather?city=<name>&units=c|f.", "Show the request URL as you type.", "Load all saved cities in parallel with Promise.allSettled; one failure must not hide the others.", "Turn a non-OK response into an Error that carries the API's message.", "Label each reading Freezing, Cold, Mild, Warm or Hot (from °C).", "Show a summary: how many loaded, how many failed and the warmest city.", "Add a city from the form, refuse empty or duplicate names, switch °C/°F and save the city list."],
 userStories=["As a traveller, I want to compare several cities on one screen.", "As a user, I want a clear message when a city cannot be found.", "As a user, I want my cities back when I return."],
 acceptance=["The dashboard opens with Toronto, Lisbon and Oslo and 'Loaded 3 of 3 cities. Warmest: Lisbon (19 °C).'", "Adding Paris shows 'No weather for Paris' and keeps the other cards.", "Switching to °F shows 'Oslo: 27 °F, Snow'.", "An empty city shows 'Enter a city.'"],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Form, request preview, cards, summary."}, {"name": "Data", "file": "practice-api.js", "role": "API_BASE and apiFetch (an offline copy of the practice API for downloads). Provided."}, {"name": "Requests", "file": "weather.js", "role": "URLs, fetching, error handling, summaries. Your work."}, {"name": "View and events", "file": "app.js", "role": "Cards, summary, form, units, storage. Your work."}],
 flow="Load → getMany(cities, units) → Promise.allSettled(getWeather…) → renderCards(results) + summary · Add → getWeather(city) → ok? add card + save : show error",
 html='''
<main class="app">
  <h1>Weather Dashboard</h1>
  <form id="city-form" class="row" novalidate>
    <div class="field" style="flex:1"><label for="city">City</label><input id="city" autocomplete="off" aria-describedby="city-error"></div>
    <div class="field"><label for="units">Units</label><select id="units"><option value="c">°C</option><option value="f">°F</option></select></div>
    <button type="submit">Add city</button>
  </form>
  <p id="city-error" class="error" role="alert"></p>
  <p class="small muted">Request: <code id="request-url"></code></p>
  <p id="summary" role="status"></p>
  <ul id="cards" class="list"></ul>
</main>
''',
 css="#cards li { flex-wrap: wrap; }\n#cards .reading { font-weight: 700; }\n#cards li.failed { border-color: #b3261e; }\ncode { word-break: break-all; }",
 logic=[
  sec(1, "new URL(API_BASE + \"/weather\"), set the city (trimmed) and units with url.searchParams.set, return url.href", '''
// The request URL for one city.
function weatherUrl(city, units) {
  const url = new URL(API_BASE + "/weather");
  url.searchParams.set("city", city.trim());
  url.searchParams.set("units", units);
  return url.href;
}
''', ret='""'),
  sec(1, 'return "<city>: <temp> °<units>, <condition>"', '''
// One reading as text, e.g. "Lisbon: 19 °C, Sunny".
function formatReading(r) {
  return r.city + ": " + r.temp + " °" + r.units + ", " + r.condition;
}
''', ret='""'),
  sec(2, 'reject an empty city with Error("Enter a city."); await fetchFn(weatherUrl(...)); parse the JSON; if !res.ok throw Error(data.error); return the data', '''
// Fetches one reading. Throws an Error with a readable message when the request fails.
async function getWeather(city, units, fetchFn = apiFetch) {
  if (city.trim() === "") throw new Error("Enter a city.");
  const res = await fetchFn(weatherUrl(city, units));
  const data = await res.json();
  if (!res.ok) throw new Error(data.error || "Request failed with status " + res.status);
  return data;
}
''', ret='{ city, temp: 0, units: "C", condition: "Not written yet" }'),
  sec(2, "Promise.allSettled over getWeather for every city; map each outcome to { city, ok: true, reading } or { city, ok: false, error: message }", '''
// Fetches many cities at once. One failure does not stop the others.
async function getMany(cities, units, fetchFn = apiFetch) {
  const outcomes = await Promise.allSettled(cities.map((c) => getWeather(c, units, fetchFn)));
  return outcomes.map((o, i) => (o.status === "fulfilled" ? { city: cities[i], ok: true, reading: o.value } : { city: cities[i], ok: false, error: o.reason.message }));
}
''', ret="[]"),
  sec(3, "below 0 Freezing, below 10 Cold, below 20 Mild, below 28 Warm, otherwise Hot", '''
// How a temperature (°C) feels.
function comfortLabel(tempC) {
  if (tempC < 0) return "Freezing";
  if (tempC < 10) return "Cold";
  if (tempC < 20) return "Mild";
  if (tempC < 28) return "Warm";
  return "Hot";
}
''', ret='""'),
  sec(3, "count the ok and failed results; warmest is the ok reading with the highest tempC (null when none)", '''
// Summary of a load: { loaded, failed, warmest } where warmest is a reading or null.
function summarize(results) {
  const ok = results.filter((r) => r.ok).map((r) => r.reading);
  const warmest = ok.reduce((best, r) => (best === null || r.tempC > best.tempC ? r : best), null);
  return { loaded: ok.length, failed: results.length - ok.length, warmest };
}
''', ret="{ loaded: 0, failed: 0, warmest: null }"),
  sec(2, "trim; refuse empty ('Enter a city.') and duplicates ignoring capitals ('That city is already on the dashboard.'); return { ok, cities } or { ok: false, error }", '''
// Adds a city name to the list.
function addCity(cities, name) {
  const city = name.trim();
  if (city === "") return { ok: false, error: "Enter a city." };
  if (cities.some((c) => c.toLowerCase() === city.toLowerCase())) return { ok: false, error: "That city is already on the dashboard." };
  return { ok: true, cities: [...cities, city] };
}
''', ret='{ ok: false, error: "Not written yet." }'),
 ],
 app=[
  sec(0, "", '''
const STORAGE_KEY = "jspa-weather-cities";
const DEFAULT_CITIES = ["Toronto", "Lisbon", "Oslo"];
const $ = (id) => document.querySelector("#" + id);
let results = [];
'''),
  sec(1, "show weatherUrl(#city value or 'Toronto', #units value) in #request-url", '''
// Shows the URL the next request will use.
function showRequest() {
  $("request-url").textContent = weatherUrl($("city").value || "Toronto", $("units").value);
}
'''),
  sec(1, "an input listener on #city calls showRequest()", '''
// Keeps the request preview up to date while you type.
function bindPreview() {
  $("city").addEventListener("input", showRequest);
}
'''),
  sec(2, "one <li> per result: ok → formatReading in .reading plus a badge with comfortLabel(reading.tempC); failed → class failed and '<city>: <error>'. Then the summary", '''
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
'''),
  sec(2, "await getMany(cities, units), store the results, renderCards()", '''
// Loads every city.
async function loadDashboard() {
  $("summary").textContent = "Loading…";
  results = await getMany(cities, $("units").value);
  renderCards();
}
'''),
  sec(3, "#summary: 'Loaded n of m cities.' plus ' Warmest: <city> (<tempC> °C).' when there is one", '''
// Draws the summary line.
function renderSummary() {
  const s = summarize(results);
  $("summary").textContent = "Loaded " + s.loaded + " of " + results.length + " cities." + (s.warmest ? " Warmest: " + s.warmest.city + " (" + s.warmest.tempC + " °C)." : "");
}
'''),
  sec(2, "submit: addCity; on error show it; otherwise fetch the new city with getMany([city]), append the result, save and renderCards(). a units change updates the preview and reloads", '''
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
'''),
  sec(3, "localStorage.setItem(STORAGE_KEY, JSON.stringify(list))", '''
// Saves the city names.
function saveCities(list) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(list));
}
'''),
  sec(3, "parse in try/catch; accept a non-empty array of strings, otherwise DEFAULT_CITIES", '''
// Loads the saved cities, or the defaults.
function loadCities() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY));
    return Array.isArray(saved) && saved.length && saved.every((c) => typeof c === "string") ? saved : DEFAULT_CITIES;
  } catch (e) {
    return DEFAULT_CITIES;
  }
}
''', ret="DEFAULT_CITIES"),
  sec(0, "", '''
let cities = loadCities();
bindPreview();
bindForm();
showRequest();
let ready = loadDashboard();
'''),
 ],
 tests=[
  dict(stage=1, name="Request URLs", kind="value", expr="[weatherUrl('Lisbon', 'c'), weatherUrl(' New York ', 'f')]", expect=["https://api.example.com/weather?city=Lisbon&units=c", "https://api.example.com/weather?city=New+York&units=f"]),
  dict(stage=1, name="Formatting a reading", kind="value", expr="formatReading({ city: 'Lisbon', temp: 19, units: 'C', condition: 'Sunny' })", expect="Lisbon: 19 °C, Sunny"),
  dict(stage=2, name="Fetching one city", kind="value", expr="await getWeather('oslo', 'f')", expect={"city": "Oslo", "tempC": -3, "condition": "Snow", "units": "F", "temp": 27}),
  dict(stage=2, name="Errors carry the API's message", kind="value", expr="[await getWeather('Paris', 'c').catch((e) => e.message), await getWeather('  ', 'c').catch((e) => e.message)]", expect=["No weather for Paris", "Enter a city."]),
  dict(stage=2, name="One failure does not hide the others", kind="value", expr="(await getMany(['Toronto', 'Paris'], 'c')).map((r) => r.ok ? formatReading(r.reading) : r.city + ' failed: ' + r.error)", expect=["Toronto: 4 °C, Cloudy", "Paris failed: No weather for Paris"]),
  dict(stage=3, name="Comfort labels", kind="value", expr="[-3, 4, 19, 25, 31].map(comfortLabel)", expect=["Freezing", "Cold", "Mild", "Warm", "Hot"]),
  dict(stage=3, name="Summary", kind="value", expr="(() => { const s = summarize([{ ok: true, reading: { city: 'Oslo', tempC: -3 } }, { ok: false }, { ok: true, reading: { city: 'Lisbon', tempC: 19 } }]); return [s.loaded, s.failed, s.warmest.city, summarize([]).warmest]; })()", expect=[2, 1, "Lisbon", None]),
  dict(stage=2, name="Adding cities", kind="value", expr="[addCity(['Oslo'], ' Lisbon ').cities, addCity(['Oslo'], 'oslo').error, addCity([], ' ').error]", expect=[["Oslo", "Lisbon"], "That city is already on the dashboard.", "Enter a city."]),
 ],
 ui=[
  dict(stage=1, name="The request preview follows the form", kind="check", code="const c = document.querySelector('#city'); c.value = 'Oslo'; c.dispatchEvent(new Event('input', { bubbles: true })); const ok = document.querySelector('#request-url').textContent === 'https://api.example.com/weather?city=Oslo&units=c'; c.value = ''; c.dispatchEvent(new Event('input', { bubbles: true })); return ok", expectText="…/weather?city=Oslo&units=c"),
  dict(stage=2, name="Three cards load in parallel", kind="check", code="await ready; const cards = [...document.querySelectorAll('#cards li')]; return cards.length === 3 && cards[1].querySelector('.reading').textContent === 'Lisbon: 19 °C, Sunny'", expectText="3 cards, 'Lisbon: 19 °C, Sunny'"),
  dict(stage=2, name="A city that fails gets its own card", kind="check", code="await ready; document.querySelector('#city').value = 'Paris'; document.querySelector('#city-form').requestSubmit(); await ready; const last = document.querySelector('#cards li:last-child'); return document.querySelectorAll('#cards li').length === 4 && last.classList.contains('failed') && last.textContent === 'Paris: No weather for Paris'", expectText="4 cards, the last says 'Paris: No weather for Paris'"),
  dict(stage=3, name="Summary and comfort badges", kind="check", code="await ready; return document.querySelector('#summary').textContent === 'Loaded 3 of 4 cities. Warmest: Lisbon (19 °C).' && document.querySelector('#cards li .badge').textContent === 'Cold'", expectText="'Loaded 3 of 4 cities. Warmest: Lisbon (19 °C).'"),
  dict(stage=3, name="Switching units reloads every city", kind="check", code="await ready; const u = document.querySelector('#units'); u.value = 'f'; u.dispatchEvent(new Event('change', { bubbles: true })); await ready; return document.querySelector('[data-city=\"Oslo\"] .reading').textContent === 'Oslo: 27 °F, Snow' && document.querySelector('#request-url').textContent.endsWith('units=f')", expectText="'Oslo: 27 °F, Snow'"),
  dict(stage=3, name="Duplicates are refused and cities are saved", kind="check", code="await ready; document.querySelector('#city').value = 'toronto'; document.querySelector('#city-form').requestSubmit(); return document.querySelector('#city-error').textContent === 'That city is already on the dashboard.' && JSON.parse(localStorage.getItem('jspa-weather-cities')).join() === 'Toronto,Lisbon,Oslo,Paris'", expectText="duplicate refused; 4 cities saved"),
 ],
 stages=[
  dict(n=1, slug="request-urls", title="Build the requests", lessons=["lesson-081", "lesson-083"], goal="Build correct request URLs and show them as you type.", concepts=["URL and URLSearchParams", "query parameters", "encoding"],
       steps=["Read the practice API's /weather endpoint in practice-api.js.", "Implement weatherUrl and formatReading in weather.js.", "Implement showRequest in app.js.", "Run the tests and type a city to watch the URL change."]),
  dict(n=2, slug="parallel-requests", title="Fetch cities in parallel", lessons=["lesson-082", "lesson-079", "lesson-085"], goal="Fetch every city at once and keep going when one fails.", concepts=["fetch and response.ok", "async/await", "Promise.allSettled", "errors with readable messages"],
       steps=["Implement getWeather and getMany.", "Implement renderCards, loadDashboard and bindForm.", "Add Paris and confirm the other cards stay.", "Run the tests."]),
  dict(n=3, slug="summary-and-storage", title="Summary, units and storage", lessons=["lesson-085", "lesson-095"], goal="Summarize the load, switch units and remember the cities.", concepts=["reduce to the maximum", "reloading on change", "localStorage with validation"],
       steps=["Implement comfortLabel, summarize and addCity.", "Implement renderSummary, saveCities and loadCities.", "Switch to °F and reload the page preview.", "Run all the tests."]),
 ],
 troubleshooting=[("Every card says 'Failed to fetch'.", "On the website only https://api.example.com is reachable. Check API_BASE and the path /weather."), ("One bad city hides all the others.", "Promise.all rejects on the first failure. Use Promise.allSettled and map each outcome."), ("The error message is 'Request failed with status 404'.", "Read the body first: the API puts its explanation in data.error.")],
 extensions=["Cache each reading for 60 seconds so switching units back is instant.", "Add a Remove button to each card.", "Show a five-day forecast from a second endpoint you design."],
 prompts=prompts("Weather Data Dashboard", "explain the difference between Promise.all and Promise.allSettled for my getMany.", "check how my getWeather handles non-OK responses and bad JSON.", "add a cache with a time limit for each city."),
 sampleData={"cities.json": ["Toronto", "Lisbon", "Oslo"]},
 demo="document.querySelector('#city').value = 'Paris'; document.querySelector('#city-form').requestSubmit();",
)

# ---------------------------------------------------------------- Project 32
P32 = dict(
 number=32, level=4, appTitle="Public API Explorer", logicFile="explorer.js", dataFile="practice-api.js", data=PRACTICE_API, dataGlobal=True,
 logicIntro="request building and response handling. Pure helpers plus one async function that takes fetchFn.",
 appIntro="draws the request preview, the response panel and the history, and handles the form. You write this file.",
 summary="A small API client in the browser: pick an endpoint, add query parameters, send the request and read the status, headers and JSON body, with a history of recent requests.",
 problem="Before using an API in an application you explore it: which parameters does it accept, what does a 404 look like, which headers come back? This explorer makes those answers visible for the practice API, the way tools such as the Network panel or an API client do.",
 scope=SCOPE4,
 requirements=["Build the URL from a path and a query string with URL and URLSearchParams, ignoring empty keys.", "Explain a status code: '200 OK · success', '404 · client error', '503 · server error'.", "Send the request, then show status, the X-Total-Count header when present, and the body as formatted JSON.", "A network failure shows status 0 and the error message instead of crashing.", "Describe the body's shape: 'Array of 2 items', 'Object with 4 keys' ('1 key') or 'Text (27 characters)'.", "Keep the five most recent requests (no duplicates, newest first); clicking one loads it back into the form."],
 userStories=["As a developer, I want to see exactly what an endpoint returns before I write code for it.", "As a learner, I want error responses explained in words.", "As a developer, I want to repeat a recent request with one click."],
 acceptance=["/products with category=office&sort=price shows '200 OK · success', 'x-total-count: 2' and 'Array of 2 items'.", "/users/9 shows '404 · client error' and the API's error message.", "Sending the same URL twice keeps one history entry."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Request form, preview, response panel, history."}, {"name": "Data", "file": "practice-api.js", "role": "API_BASE and apiFetch (offline copy for downloads). Provided."}, {"name": "Logic", "file": "explorer.js", "role": "URLs, status text, sending, body shape, history. Your work."}, {"name": "View and events", "file": "app.js", "role": "Preview, response panel, history buttons. Your work."}],
 flow="Edit → buildUrl(path, query) → preview · Send → sendRequest(url) → { status, headers, body } → renderResponse + addToHistory → renderHistory",
 html='''
<main class="app wide">
  <h1>Public API Explorer</h1>
  <form id="request-form" novalidate>
    <div class="row">
      <div class="field"><label for="path">Endpoint</label><select id="path"><option>/products</option><option>/products/2</option><option>/users</option><option>/users/9</option><option>/weather</option><option>/status/503</option></select></div>
      <div class="field" style="flex:1"><label for="query">Query string</label><input id="query" autocomplete="off" placeholder="category=office&amp;sort=price"></div>
      <button type="submit">Send</button>
    </div>
  </form>
  <p class="small">GET <code id="url"></code></p>
  <section aria-labelledby="response-title">
    <h2 id="response-title">Response</h2>
    <p id="status" role="status" class="muted">No request yet.</p>
    <p id="shape" class="muted"></p>
    <pre id="headers"></pre>
    <pre id="body" tabindex="0" aria-label="Response body"></pre>
  </section>
  <h2>History</h2>
  <ul id="history" class="list"></ul>
</main>
''',
 css=".app.wide { max-width: 860px; }\npre { background: #f4f6fa; padding: 10px; border-radius: 8px; overflow: auto; max-height: 320px; }\ncode { word-break: break-all; }\n#history button { width: 100%; text-align: left; background: #e7ebf3; color: #1b1f2a; }",
 logic=[
  sec(1, "new URL(API_BASE + path); copy each pair from new URLSearchParams(query.trim()) whose key is not empty; return url.href", '''
// The full request URL from a path and a query string.
function buildUrl(path, query) {
  const url = new URL(API_BASE + path);
  for (const [key, value] of new URLSearchParams(query.trim())) {
    if (key.trim() !== "") url.searchParams.set(key.trim(), value);
  }
  return url.href;
}
''', ret='""'),
  sec(1, "200 → '200 OK · success'; other 2xx '<code> · success', 3xx 'redirect', 4xx 'client error', 5xx 'server error', 0 'network error'", '''
// A status code explained in words.
function describeStatus(status) {
  if (status === 200) return "200 OK · success";
  const kind = status === 0 ? "network error" : status < 300 ? "success" : status < 400 ? "redirect" : status < 500 ? "client error" : "server error";
  return status + " · " + kind;
}
''', ret='""'),
  sec(2, "await fetchFn(url); read the text; parse JSON when the content-type says json; return { status, ok, total, body } (total = X-Total-Count or null). A thrown error returns { status: 0, ok: false, total: null, body: message }", '''
// Sends a GET request and returns what came back. Never throws.
async function sendRequest(url, fetchFn = apiFetch) {
  try {
    const res = await fetchFn(url);
    const text = await res.text();
    const isJson = (res.headers.get("content-type") || "").includes("json");
    return { status: res.status, ok: res.ok, total: res.headers.get("x-total-count"), body: isJson && text ? JSON.parse(text) : text };
  } catch (e) {
    return { status: 0, ok: false, total: null, body: e.message };
  }
}
''', ret='{ status: 0, ok: false, total: null, body: "Not written yet." }'),
  sec(3, "arrays → 'Array of n items' ('1 item'), objects → 'Object with n keys', strings → 'Text (n characters)'", '''
// Describes the shape of a response body.
function bodyShape(body) {
  if (Array.isArray(body)) return "Array of " + body.length + (body.length === 1 ? " item" : " items");
  if (body !== null && typeof body === "object") {
    const n = Object.keys(body).length;
    return "Object with " + n + (n === 1 ? " key" : " keys");
  }
  return "Text (" + String(body).length + " characters)";
}
''', ret='""'),
  sec(3, "a new array: the entry first, then the old entries with a different url, at most max", '''
// Adds a request to the history: newest first, no duplicate URLs, at most max entries.
function addToHistory(history, entry, max = 5) {
  return [entry, ...history.filter((h) => h.url !== entry.url)].slice(0, max);
}
''', ret="history"),
 ],
 app=[
  sec(0, "", '''
const $ = (id) => document.querySelector("#" + id);
let history = [];
let ready = Promise.resolve();
'''),
  sec(1, "show buildUrl(#path value, #query value) in #url", '''
// Shows the URL that Send will request.
function showUrl() {
  $("url").textContent = buildUrl($("path").value, $("query").value);
}
'''),
  sec(1, "input on #query and change on #path call showUrl()", '''
// Keeps the preview in step with the form.
function bindPreview() {
  $("query").addEventListener("input", showUrl);
  $("path").addEventListener("change", showUrl);
}
'''),
  sec(2, "#status gets describeStatus with class ok or bad; #headers shows 'x-total-count: n' when total is not null; #body shows JSON.stringify(body, null, 2) for objects, else the text", '''
// Draws a response.
function renderResponse(r) {
  $("status").textContent = describeStatus(r.status);
  $("status").className = r.ok ? "ok" : "bad";
  $("headers").textContent = r.total === null ? "" : "x-total-count: " + r.total;
  $("body").textContent = typeof r.body === "string" ? r.body : JSON.stringify(r.body, null, 2);
  $("shape").textContent = bodyShape(r.body);
}
'''),
  sec(2, "await sendRequest(url), renderResponse, then history = addToHistory(history, { url, path, query, status }) and renderHistory()", '''
// Sends the current request.
async function send() {
  const url = buildUrl($("path").value, $("query").value);
  $("status").textContent = "Sending…";
  const r = await sendRequest(url);
  renderResponse(r);
  history = addToHistory(history, { url, path: $("path").value, query: $("query").value, status: r.status });
  renderHistory();
}
'''),
  sec(2, "submit (prevent the default) sets ready = send()", '''
// Connects the Send button.
function bindForm() {
  $("request-form").addEventListener("submit", (event) => {
    event.preventDefault();
    ready = send();
  });
}
'''),
  sec(3, "one <li><button> per entry with text '<status> <path>?<query>' (no ? when the query is empty); clicking puts path and query back into the form and shows the URL", '''
// Draws the history; each entry loads its request back into the form.
function renderHistory() {
  $("history").replaceChildren(...history.map((h) => {
    const li = document.createElement("li");
    const b = document.createElement("button");
    b.type = "button";
    b.textContent = h.status + " " + h.path + (h.query.trim() ? "?" + h.query.trim() : "");
    b.addEventListener("click", () => {
      $("path").value = h.path;
      $("query").value = h.query;
      showUrl();
    });
    li.append(b);
    return li;
  }));
}
'''),
  sec(0, "", '''
bindPreview();
bindForm();
showUrl();
'''),
 ],
 tests=[
  dict(stage=1, name="Building URLs", kind="value", expr="[buildUrl('/products', 'category=office&sort=price'), buildUrl('/users', '  '), buildUrl('/products', '=x&q=lamp')]", expect=["https://api.example.com/products?category=office&sort=price", "https://api.example.com/users", "https://api.example.com/products?q=lamp"]),
  dict(stage=1, name="Status codes in words", kind="value", expr="[200, 201, 301, 404, 503, 0].map(describeStatus)", expect=["200 OK · success", "201 · success", "301 · redirect", "404 · client error", "503 · server error", "0 · network error"]),
  dict(stage=2, name="A successful request", kind="value", expr="(async () => { const r = await sendRequest(API_BASE + '/products?category=office&sort=price'); return [r.status, r.ok, r.total, r.body.map((p) => p.name)]; })()", expect=[200, True, "2", ["Gel pens", "Notebook"]]),
  dict(stage=2, name="An error response is returned, not thrown", kind="value", expr="(async () => { const r = await sendRequest(API_BASE + '/users/9'); return [r.status, r.ok, r.body.error]; })()", expect=[404, False, "User 9 not found"]),
  dict(stage=2, name="A network failure becomes status 0", kind="value", expr="(async () => { const r = await sendRequest('https://api.example.com/x', async () => { throw new TypeError('Failed to fetch'); }); return [r.status, r.body]; })()", expect=[0, "Failed to fetch"]),
  dict(stage=3, name="Body shapes", kind="value", expr="[bodyShape([1, 2]), bodyShape([1]), bodyShape({ a: 1, b: 2 }), bodyShape({ a: 1 }), bodyShape('Hello')]", expect=["Array of 2 items", "Array of 1 item", "Object with 2 keys", "Object with 1 key", "Text (5 characters)"]),
  dict(stage=3, name="History: newest first, no duplicates, at most 5", kind="value", expr="(() => { let h = []; for (const u of ['a', 'b', 'c', 'a', 'd', 'e', 'f']) h = addToHistory(h, { url: u }); return h.map((x) => x.url); })()", expect=["f", "e", "d", "a", "c"]),
 ],
 ui=[
  dict(stage=1, name="The preview follows the form", kind="check", code="const q = document.querySelector('#query'); q.value = 'category=office&sort=price'; q.dispatchEvent(new Event('input', { bubbles: true })); return document.querySelector('#url').textContent === 'https://api.example.com/products?category=office&sort=price'", expectText="…/products?category=office&sort=price"),
  dict(stage=2, name="Sending shows status, header and body", kind="check", code="document.querySelector('#request-form').requestSubmit(); await ready; return document.querySelector('#status').textContent === '200 OK · success' && document.querySelector('#headers').textContent === 'x-total-count: 2' && JSON.parse(document.querySelector('#body').textContent).length === 2", expectText="'200 OK · success', 'x-total-count: 2', 2 products"),
  dict(stage=2, name="A 404 is explained", kind="check", code="document.querySelector('#path').value = '/users/9'; document.querySelector('#query').value = ''; document.querySelector('#request-form').requestSubmit(); await ready; return document.querySelector('#status').textContent === '404 · client error' && document.querySelector('#status').className === 'bad' && document.querySelector('#body').textContent.includes('User 9 not found')", expectText="'404 · client error' and the error body"),
  dict(stage=3, name="Shape and history", kind="check", code="const items = [...document.querySelectorAll('#history button')].map((b) => b.textContent); return document.querySelector('#shape').textContent === 'Object with 1 key' && items.join('|') === '404 /users/9|200 /products?category=office&sort=price'", expectText="2 history entries, newest first"),
  dict(stage=3, name="A history entry loads back into the form", kind="check", code="document.querySelectorAll('#history button')[1].click(); document.querySelector('#request-form').requestSubmit(); await ready; return document.querySelector('#path').value === '/products' && document.querySelector('#shape').textContent === 'Array of 2 items' && document.querySelectorAll('#history li').length === 2", expectText="request repeated, still 2 entries"),
 ],
 stages=[
  dict(n=1, slug="build-requests", title="Build requests", lessons=["lesson-081", "lesson-083"], goal="Turn a path and a query string into a URL and explain status codes.", concepts=["URL and URLSearchParams", "status code classes"],
       steps=["Implement buildUrl and describeStatus.", "Implement showUrl and bindPreview.", "Run the tests and type a query to watch the URL."]),
  dict(n=2, slug="send-and-read", title="Send and read responses", lessons=["lesson-082", "lesson-085"], goal="Send the request and show status, header and body without crashing on errors.", concepts=["response.status and ok", "headers.get", "text then JSON.parse", "catching network failures"],
       steps=["Implement sendRequest.", "Implement renderResponse, send and bindForm.", "Try /users/9 and /status/503.", "Run the tests."]),
  dict(n=3, slug="shape-and-history", title="Body shape and history", lessons=["lesson-090", "lesson-095"], goal="Describe the body and keep recent requests.", concepts=["type checks", "immutable history updates", "buttons created from data"],
       steps=["Implement bodyShape and addToHistory.", "Implement renderHistory.", "Repeat a request from the history.", "Run all the tests."]),
 ],
 troubleshooting=[("The body shows [object Object].", "Use JSON.stringify(body, null, 2) for objects."), ("A 404 crashes the app.", "fetch only rejects on network failure. Check res.ok and show the body either way."), ("The header is null.", "Only list endpoints send X-Total-Count; show it only when it is not null.")],
 extensions=["Add POST support with a JSON body editor (the practice API accepts POST /todos).", "Measure and show how long each request took.", "Export the history as a JSON file."],
 prompts=prompts("Public API Explorer", "explain why fetch does not reject on a 404 and what my sendRequest should do instead.", "review my sendRequest for responses that are not JSON.", "add POST requests with a JSON body."),
 sampleData={"requests.json": [{"path": "/products", "query": "category=office&sort=price"}, {"path": "/users/9", "query": ""}]},
 demo="document.querySelector('#request-form').requestSubmit();",
)

# ---------------------------------------------------------------- Project 33
P33 = dict(
 number=33, level=4, appTitle="Data Visualization Studio", logicFile="chart.js",
 logicIntro="chart maths. Parses the data, computes a nice scale and the position of every bar and point. No page code.",
 appIntro="draws the SVG chart from the layout and handles the editor. You write this file.",
 summary="Type or paste label,value rows and get a bar or line chart drawn as accessible SVG, with a nice axis, error messages per line and a summary.",
 problem="Charts are maths plus drawing. Separating them makes both easier: the logic file turns rows into numbers (positions, heights, a rounded axis maximum) and the page turns those numbers into SVG elements. Bad input lines must be reported by line number without breaking the chart.",
 scope=SCOPE4,
 requirements=["Parse lines of 'label,value'; skip blank lines; report 'Line n: value must be a number' or 'Line n: label is missing'.", "Round the axis maximum up to 1, 2 or 5 × a power of ten.", "Lay out bars with a 20% gap, scaled to the nice maximum.", "Draw a line chart through the centre of each slot.", "The SVG has role='img' and an aria-label describing the data; each bar has a <title>.", "Show total, average (one decimal) and the highest label."],
 userStories=["As an analyst, I want to paste numbers and see a chart at once.", "As a screen-reader user, I want the chart described in words.", "As a user, I want to know which line of my data is wrong."],
 acceptance=["The sample week draws 5 bars; the axis top is 20.", "Tue's bar is 180 high in a 200-high chart.", "'Sat,lots' shows 'Line 6: value must be a number' and still draws 5 bars.", "Switching to Line draws one polyline with 5 points."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Data editor, chart type, SVG, summary."}, {"name": "Chart maths", "file": "chart.js", "role": "Parsing, scales, layout, summary. Your work."}, {"name": "Drawing", "file": "app.js", "role": "SVG elements from the layout. Your work."}],
 flow="Input → parseData(text) → rows + errors → niceMax → barLayout / linePoints → SVG elements + summary",
 html='''
<main class="app wide">
  <h1>Data Visualization Studio</h1>
  <div class="cols">
    <div>
      <div class="field"><label for="data">Data (label,value per line)</label><textarea id="data" rows="8" spellcheck="false"></textarea></div>
      <div class="field"><label for="type">Chart type</label><select id="type"><option value="bar">Bar</option><option value="line">Line</option></select></div>
      <ul id="errors" class="error" aria-live="polite"></ul>
    </div>
    <div>
      <svg id="chart" width="300" height="220" viewBox="0 0 300 220" role="img" aria-label="Chart"></svg>
      <p id="summary" role="status"></p>
    </div>
  </div>
</main>
''',
 css=".app.wide { max-width: 860px; }\n.cols { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px; }\n#chart { background: #fff; border: 1px solid #dde2ea; border-radius: 8px; max-width: 100%; height: auto; }\n#chart rect { fill: #2f5bd3; }\n#chart polyline { fill: none; stroke: #2f5bd3; stroke-width: 3; }\n#chart text { font: 11px system-ui, sans-serif; fill: #5b6475; }\n#errors { padding-left: 1.2em; }",
 logic=[
  sec(0, "", '''
// Fictional data: visitors per day (hundreds).
const SAMPLE_TEXT = "Mon,12\\nTue,18\\nWed,9\\nThu,20\\nFri,15";
// Rounds to one decimal place so positions are easy to read and test.
const r1 = (n) => Math.round(n * 10) / 10;
'''),
  sec(1, "split into lines; skip blank ones; split on the first comma; collect { label, value } rows and 'Line n: …' errors", '''
// Parses "label,value" lines. Returns { rows, errors }.
function parseData(text) {
  const rows = [];
  const errors = [];
  text.split("\\n").forEach((line, i) => {
    if (line.trim() === "") return;
    const comma = line.indexOf(",");
    const label = (comma < 0 ? line : line.slice(0, comma)).trim();
    const raw = comma < 0 ? "" : line.slice(comma + 1).trim();
    const value = Number(raw);
    if (label === "") errors.push("Line " + (i + 1) + ": label is missing");
    else if (raw === "" || !Number.isFinite(value)) errors.push("Line " + (i + 1) + ": value must be a number");
    else rows.push({ label, value });
  });
  return { rows, errors };
}
''', ret="{ rows: [], errors: [] }"),
  sec(1, "the smallest of 1, 2, 5 × 10^k that is >= max (1 when max <= 0)", '''
// A "nice" axis maximum: 37 → 50, 20 → 20, 120 → 200.
function niceMax(max) {
  if (max <= 0) return 1;
  const power = 10 ** Math.floor(Math.log10(max));
  for (const step of [1, 2, 5, 10]) {
    if (step * power >= max) return step * power;
  }
  return 10 * power;
}
''', ret="1"),
  sec(2, "slot = width / rows.length, gap = 20% of the slot; for each row x = i*slot + gap/2, w = slot - gap, h = value / top * height, y = height - h (all rounded with r1)", '''
// Bar positions inside a width × height area, scaled to niceMax of the largest value.
function barLayout(rows, width, height) {
  const top = niceMax(Math.max(0, ...rows.map((r) => r.value)));
  const slot = width / rows.length;
  const gap = slot * 0.2;
  return rows.map((r, i) => {
    const h = (Math.max(0, r.value) / top) * height;
    return { label: r.label, value: r.value, x: r1(i * slot + gap / 2), y: r1(height - h), w: r1(slot - gap), h: r1(h) };
  });
}
''', ret="[]"),
  sec(3, "points at the centre of each slot: x = i*slot + slot/2, y = height - value/top*height; return 'x,y x,y …'", '''
// The polyline points for a line chart.
function linePoints(rows, width, height) {
  const top = niceMax(Math.max(0, ...rows.map((r) => r.value)));
  const slot = width / rows.length;
  return rows.map((r, i) => r1(i * slot + slot / 2) + "," + r1(height - (Math.max(0, r.value) / top) * height)).join(" ");
}
''', ret='""'),
  sec(3, "{ total, average (r1), highest: label of the largest value } or null when there are no rows", '''
// Totals for the summary line.
function summarize(rows) {
  if (rows.length === 0) return null;
  const total = rows.reduce((s, r) => s + r.value, 0);
  const highest = rows.reduce((a, b) => (b.value > a.value ? b : a));
  return { total, average: r1(total / rows.length), highest: highest.label };
}
''', ret="null"),
 ],
 app=[
  sec(0, "", '''
const SVG = "http://www.w3.org/2000/svg";
const $ = (id) => document.querySelector("#" + id);
const PLOT = { width: 300, height: 200 };
// Creates an SVG element with attributes.
function svgEl(name, attrs) {
  const el = document.createElementNS(SVG, name);
  for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, v);
  return el;
}
'''),
  sec(1, "parse #data, list the errors in #errors (one <li> each), then call drawChart(rows)", '''
// Reads the editor and redraws.
function update() {
  const { rows, errors } = parseData($("data").value);
  $("errors").replaceChildren(...errors.map((e) => Object.assign(document.createElement("li"), { textContent: e })));
  drawChart(rows);
}
'''),
  sec(2, "clear the SVG; set its aria-label; draw a <rect> with a <title> per bar (or one <polyline> for line charts); add an axis label text 'max <top>' and each row's label under its slot", '''
// Draws the chart for these rows.
function drawChart(rows) {
  const chart = $("chart");
  chart.replaceChildren();
  chart.setAttribute("aria-label", rows.length ? ($("type").value === "line" ? "Line" : "Bar") + " chart: " + rows.map((r) => r.label + " " + r.value).join(", ") : "Empty chart");
  if (rows.length === 0) return renderSummary(rows);
  const bars = barLayout(rows, PLOT.width, PLOT.height);
  if ($("type").value === "line") {
    chart.append(svgEl("polyline", { points: linePoints(rows, PLOT.width, PLOT.height) }));
  } else {
    for (const b of bars) {
      const rect = svgEl("rect", { x: b.x, y: b.y, width: b.w, height: b.h });
      const title = svgEl("title", {});
      title.textContent = b.label + ": " + b.value;
      rect.append(title);
      chart.append(rect);
    }
  }
  for (const b of bars) {
    const t = svgEl("text", { x: b.x + b.w / 2, y: PLOT.height + 15, "text-anchor": "middle" });
    t.textContent = b.label;
    chart.append(t);
  }
  const axis = svgEl("text", { x: 4, y: 12, class: "axis" });
  axis.textContent = "max " + niceMax(Math.max(0, ...rows.map((r) => r.value)));
  chart.append(axis);
  renderSummary(rows);
}
'''),
  sec(3, "#summary: 'Total 74 · average 14.8 · highest Thu' or 'No data yet.'", '''
// Draws the summary line.
function renderSummary(rows) {
  const s = summarize(rows);
  $("summary").textContent = s ? "Total " + s.total + " · average " + s.average + " · highest " + s.highest : "No data yet.";
}
'''),
  sec(0, "", '''
$("data").value = SAMPLE_TEXT;
$("data").addEventListener("input", update);
$("type").addEventListener("change", update);
update();
'''),
 ],
 tests=[
  dict(stage=1, name="Parsing rows", kind="value", expr="parseData(SAMPLE_TEXT).rows.map((r) => r.label + '=' + r.value)", expect=["Mon=12", "Tue=18", "Wed=9", "Thu=20", "Fri=15"]),
  dict(stage=1, name="Errors name the line", kind="value", expr="parseData('A,1\\n\\nB,two\\n,4\\nC').errors", expect=["Line 3: value must be a number", "Line 4: label is missing", "Line 5: value must be a number"]),
  dict(stage=1, name="Nice axis maximum", kind="value", expr="[37, 20, 120, 4, 0.3, 0].map(niceMax)", expect=[50, 20, 200, 5, 0.5, 1]),
  dict(stage=2, name="Bar layout", kind="value", expr="barLayout(parseData(SAMPLE_TEXT).rows, 300, 200).slice(0, 2)", expect=[{"label": "Mon", "value": 12, "x": 6, "y": 80, "w": 48, "h": 120}, {"label": "Tue", "value": 18, "x": 66, "y": 20, "w": 48, "h": 180}]),
  dict(stage=3, name="Line points", kind="value", expr="linePoints(parseData(SAMPLE_TEXT).rows, 300, 200)", expect="30,80 90,20 150,110 210,0 270,50"),
  dict(stage=3, name="Summary", kind="value", expr="[summarize(parseData(SAMPLE_TEXT).rows), summarize([])]", expect=[{"total": 74, "average": 14.8, "highest": "Thu"}, None]),
 ],
 ui=[
  dict(stage=1, name="Bad lines are listed", kind="check", code="const d = document.querySelector('#data'); d.value = SAMPLE_TEXT + '\\nSat,lots'; d.dispatchEvent(new Event('input', { bubbles: true })); return document.querySelector('#errors').textContent === 'Line 6: value must be a number'", expectText="'Line 6: value must be a number'"),
  dict(stage=2, name="Five bars with titles", kind="check", code="const rects = document.querySelectorAll('#chart rect'); return rects.length === 5 && rects[1].getAttribute('height') === '180' && rects[1].querySelector('title').textContent === 'Tue: 18' && document.querySelector('#chart .axis').textContent === 'max 20'", expectText="5 bars, Tue 180 high, axis 'max 20'"),
  dict(stage=2, name="The chart is described for screen readers", kind="check", code="return document.querySelector('#chart').getAttribute('aria-label') === 'Bar chart: Mon 12, Tue 18, Wed 9, Thu 20, Fri 15'", expectText="aria-label lists the data"),
  dict(stage=3, name="Line chart and summary", kind="check", code="const t = document.querySelector('#type'); t.value = 'line'; t.dispatchEvent(new Event('change', { bubbles: true })); return document.querySelectorAll('#chart polyline').length === 1 && document.querySelectorAll('#chart rect').length === 0 && document.querySelector('#summary').textContent === 'Total 74 · average 14.8 · highest Thu'", expectText="one polyline; 'Total 74 · average 14.8 · highest Thu'"),
  dict(stage=3, name="Empty data", kind="check", code="const d = document.querySelector('#data'); d.value = ''; d.dispatchEvent(new Event('input', { bubbles: true })); return document.querySelector('#summary').textContent === 'No data yet.' && document.querySelector('#chart').children.length === 0", expectText="'No data yet.', empty SVG"),
 ],
 stages=[
  dict(n=1, slug="parse-data", title="Parse the data", lessons=["lesson-095", "lesson-062"], goal="Turn text into rows, report bad lines and pick a nice axis maximum.", concepts=["parsing line by line", "Number.isFinite", "powers of ten"],
       steps=["Implement parseData and niceMax.", "Implement update in app.js.", "Type a bad line and read the error.", "Run the tests."]),
  dict(n=2, slug="bar-chart", title="Draw the bar chart", lessons=["lesson-096", "lesson-141"], goal="Compute bar positions and draw them as accessible SVG.", concepts=["scales", "createElementNS", "role='img' and aria-label", "<title> tooltips"],
       steps=["Implement barLayout.", "Implement drawChart.", "Hover a bar to read its title.", "Run the tests."]),
  dict(n=3, slug="line-and-summary", title="Line chart and summary", lessons=["lesson-094", "lesson-089"], goal="Add a second chart type and a summary.", concepts=["one layout, two renderers", "reduce for totals"],
       steps=["Implement linePoints and summarize.", "Implement renderSummary.", "Switch between Bar and Line.", "Run all the tests."]),
 ],
 troubleshooting=[("Nothing appears in the SVG.", "SVG elements need document.createElementNS with the SVG namespace, not createElement."), ("Bars hang from the top.", "SVG y grows downwards: y = height − h."), ("The axis says max 0.30000000000000004.", "Round with the r1 helper or pick from the 1, 2, 5 steps.")],
 extensions=["Add horizontal grid lines at quarters of the axis maximum.", "Support negative values with a zero line.", "Download the chart as an .svg file with a Blob."],
 prompts=prompts("Data Visualization Studio", "explain how barLayout turns values into SVG coordinates.", "check my parseData for lines with extra commas or spaces.", "add a pie chart that reuses parseData and summarize."),
 sampleData={"visitors.csv.json": {"text": "Mon,12\nTue,18\nWed,9\nThu,20\nFri,15"}},
 demo="document.querySelector('#type').value = 'line'; document.querySelector('#type').dispatchEvent(new Event('change'));",
)

# ---------------------------------------------------------------- Project 34
P34 = dict(
 number=34, level=4, appTitle="Multi-Source Information Dashboard", logicFile="sources.js", dataFile="practice-api.js", data=PRACTICE_API, dataGlobal=True,
 logicIntro="dashboard sources. Turns API data into widgets, fetches with a timeout and reports which sources are up.",
 appIntro="draws the widget cards and the health line, and handles refresh and the outage switch. You write this file.",
 summary="One screen, four services: weather, stock, team and tasks load in parallel with a timeout each, show loading and error states per widget, and report overall health. An outage switch lets you watch one source fail on its own.",
 problem="Dashboards depend on several services. Each one can be slow or down, and the page must not freeze or go blank when that happens. Every widget needs its own loading state, its own error message and a timeout, and the page should say plainly which sources are up.",
 scope=SCOPE4,
 requirements=["Four sources: /weather?city=Toronto, /products?inStock=true&sort=price, /users and /todos.", "Turn each source's JSON into a widget with a headline and a detail line.", "Fetch with an AbortController timeout; report 'Timed out after n ms' or 'HTTP <status>'.", "Load all sources with Promise.allSettled; each widget shows Loading…, its data or its own error.", "Show '4 of 4 sources up' or '3 of 4 sources up · down: Tasks', and the time of the last refresh (UTC).", "An outage menu points one source at /status/503 so you can see a failure; Refresh reloads everything."],
 userStories=["As a team lead, I want one screen with the numbers I check every morning.", "As a user, I want the rest of the dashboard to work when one service is down.", "As a developer, I want to simulate an outage without breaking the real services."],
 acceptance=["The weather widget shows '4 °C' and 'Toronto, Cloudy'.", "The stock widget shows '5 in stock' and 'Cheapest: Gel pens ($3.25)'.", "Choosing the Tasks outage and refreshing shows 'HTTP 503' on Tasks only and '3 of 4 sources up · down: Tasks'."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Toolbar, health line, widget grid."}, {"name": "Data", "file": "practice-api.js", "role": "API_BASE and apiFetch. Provided."}, {"name": "Sources", "file": "sources.js", "role": "SOURCES, toWidget, fetchJson with timeout, loadAll, health. Your work."}, {"name": "View and events", "file": "app.js", "role": "Skeleton, widgets, health, refresh. Your work."}],
 flow="Refresh → renderSkeleton() → loadAll(withOutage(SOURCES, choice)) → allSettled(fetchJson + toWidget) → renderWidgets + renderHealth",
 html='''
<main class="app wide">
  <h1>Morning Dashboard</h1>
  <div class="row">
    <div class="field"><label for="outage">Simulate an outage</label><select id="outage"><option value="">None</option><option value="weather">Weather</option><option value="stock">Stock</option><option value="team">Team</option><option value="tasks">Tasks</option></select></div>
    <button type="button" id="refresh">Refresh</button>
  </div>
  <p id="health" role="status"></p>
  <p id="updated" class="small muted"></p>
  <div id="widgets" class="widgets"></div>
</main>
''',
 css=".app.wide { max-width: 860px; }\n.widgets { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 12px; }\n.widget { border: 1px solid #dde2ea; border-radius: 12px; padding: 12px; background: #fff; }\n.widget h2 { margin: 0 0 4px; font-size: 1rem; }\n.widget .headline { font-size: 1.5rem; font-weight: 700; margin: 0; }\n.widget.error { border-color: #b3261e; }\n.widget[aria-busy=\"true\"] { opacity: .6; }",
 logic=[
  sec(0, "", '''
const SOURCES = [
  { id: "weather", title: "Weather", path: "/weather?city=Toronto" },
  { id: "stock", title: "Stock", path: "/products?inStock=true&sort=price" },
  { id: "team", title: "Team", path: "/users" },
  { id: "tasks", title: "Tasks", path: "/todos" },
];
'''),
  sec(1, "weather → '<temp> °<units>' / '<city>, <condition>'; stock → '<n> in stock' / 'Cheapest: <name> ($<price 2dp>)'; team → '<n> people' / '1 admin, 1 editor, 1 viewer'; tasks → '<open> open' / '<done> of <n> done'; unknown id → throw", '''
// Turns one source's JSON into { headline, detail }.
function toWidget(id, data) {
  if (id === "weather") return { headline: data.temp + " °" + data.units, detail: data.city + ", " + data.condition };
  if (id === "stock") {
    const cheapest = data[0];
    return { headline: data.length + " in stock", detail: cheapest ? "Cheapest: " + cheapest.name + " ($" + cheapest.price.toFixed(2) + ")" : "Nothing in stock" };
  }
  if (id === "team") {
    const counts = new Map();
    for (const u of data) counts.set(u.role, (counts.get(u.role) || 0) + 1);
    return { headline: data.length + " people", detail: [...counts].map(([role, n]) => n + " " + role).join(", ") };
  }
  if (id === "tasks") {
    const done = data.filter((t) => t.done).length;
    return { headline: data.length - done + " open", detail: done + " of " + data.length + " done" };
  }
  throw new Error("Unknown source " + id);
}
''', ret='{ headline: "?", detail: "Not written yet." }'),
  sec(2, "AbortController + setTimeout(abort, timeoutMs); await fetchFn(url, { signal }); !res.ok → Error('HTTP <status>'); AbortError → Error('Timed out after <ms> ms'); always clearTimeout", '''
// Fetches JSON with a time limit.
async function fetchJson(url, { fetchFn = apiFetch, timeoutMs = 2000 } = {}) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  try {
    const res = await fetchFn(url, { signal: controller.signal });
    if (!res.ok) throw new Error("HTTP " + res.status);
    return await res.json();
  } catch (e) {
    if (e.name === "AbortError") throw new Error("Timed out after " + timeoutMs + " ms");
    throw e;
  } finally {
    clearTimeout(timer);
  }
}
''', ret="null"),
  sec(2, "Promise.allSettled over the sources (fetchJson then toWidget); map to { id, title, state: 'ok', headline, detail } or { id, title, state: 'error', message }", '''
// Loads every source; each result is ok or error on its own.
async function loadAll(sources, options = {}) {
  const outcomes = await Promise.allSettled(sources.map((s) => fetchJson(API_BASE + s.path, options).then((data) => toWidget(s.id, data))));
  return outcomes.map((o, i) => {
    const { id, title } = sources[i];
    return o.status === "fulfilled" ? { id, title, state: "ok", ...o.value } : { id, title, state: "error", message: o.reason.message };
  });
}
''', ret="[]"),
  sec(3, "a copy where the source with this id has path '/status/503' (no id → unchanged copy)", '''
// Points one source at a failing endpoint.
function withOutage(sources, id) {
  return sources.map((s) => (s.id === id ? { ...s, path: "/status/503" } : s));
}
''', ret="sources"),
  sec(3, "'<up> of <n> sources up' plus ' · down: <titles joined by ', '>' when any failed", '''
// One line about the dashboard's health.
function healthLine(results) {
  const down = results.filter((r) => r.state !== "ok").map((r) => r.title);
  return results.length - down.length + " of " + results.length + " sources up" + (down.length ? " · down: " + down.join(", ") : "");
}
''', ret='""'),
  sec(3, "'Updated hh:mm:ss UTC' using date.toISOString()", '''
// The refresh time, in UTC so it reads the same everywhere.
function updatedLabel(date) {
  return "Updated " + date.toISOString().slice(11, 19) + " UTC";
}
''', ret='""'),
 ],
 app=[
  sec(0, "", '''
const $ = (id) => document.querySelector("#" + id);
// Creates an element with text.
const el = (tag, cls, text) => Object.assign(document.createElement(tag), { className: cls, textContent: text });
'''),
  sec(1, "one <article class='widget' data-id aria-busy='true'> per source with an <h2> title and a 'Loading…' line", '''
// Shows a loading card for every source.
function renderSkeleton() {
  $("widgets").replaceChildren(...SOURCES.map((s) => {
    const card = el("article", "widget", "");
    card.dataset.id = s.id;
    card.setAttribute("aria-busy", "true");
    card.append(el("h2", "", s.title), el("p", "muted", "Loading…"));
    return card;
  }));
}
'''),
  sec(2, "replace each card: ok → .headline and .detail; error → class 'widget error' and the message; aria-busy false", '''
// Draws the loaded widgets.
function renderWidgets(results) {
  $("widgets").replaceChildren(...results.map((r) => {
    const card = el("article", r.state === "ok" ? "widget" : "widget error", "");
    card.dataset.id = r.id;
    card.setAttribute("aria-busy", "false");
    card.append(el("h2", "", r.title));
    if (r.state === "ok") card.append(el("p", "headline", r.headline), el("p", "detail muted", r.detail));
    else card.append(el("p", "bad", r.message));
    return card;
  }));
}
'''),
  sec(2, "renderSkeleton(); results = await loadAll(withOutage(SOURCES, #outage value)); renderWidgets; renderHealth", '''
// Reloads every source.
async function refresh() {
  renderSkeleton();
  const results = await loadAll(withOutage(SOURCES, $("outage").value));
  renderWidgets(results);
  renderHealth(results);
}
'''),
  sec(3, "#health gets healthLine(results) with class ok or warn; #updated gets updatedLabel(new Date())", '''
// Draws the health line and the refresh time.
function renderHealth(results) {
  $("health").textContent = healthLine(results);
  $("health").className = results.every((r) => r.state === "ok") ? "ok" : "warn";
  $("updated").textContent = updatedLabel(new Date());
}
'''),
  sec(0, "", '''
renderSkeleton();
let ready = refresh();
$("refresh").addEventListener("click", () => {
  ready = refresh();
});
'''),
 ],
 tests=[
  dict(stage=1, name="Weather and stock widgets", kind="value", expr="[toWidget('weather', { city: 'Toronto', temp: 4, units: 'C', condition: 'Cloudy' }), toWidget('stock', [{ name: 'Gel pens', price: 3.25 }, { name: 'Notebook', price: 4.5 }])]", expect=[{"headline": "4 °C", "detail": "Toronto, Cloudy"}, {"headline": "2 in stock", "detail": "Cheapest: Gel pens ($3.25)"}]),
  dict(stage=1, name="Team and tasks widgets", kind="value", expr="[toWidget('team', [{ role: 'admin' }, { role: 'viewer' }, { role: 'viewer' }]).detail, toWidget('tasks', [{ done: true }, { done: false }, { done: false }])]", expect=["1 admin, 2 viewer", {"headline": "2 open", "detail": "1 of 3 done"}]),
  dict(stage=2, name="fetchJson reads JSON and reports HTTP errors", kind="value", expr="[(await fetchJson(API_BASE + '/users')).length, await fetchJson(API_BASE + '/status/503').catch((e) => e.message)]", expect=[3, "HTTP 503"]),
  dict(stage=2, name="fetchJson gives up after the timeout", kind="value", expr="await fetchJson(API_BASE + '/slow?ms=1500', { timeoutMs: 50 }).catch((e) => e.message)", expect="Timed out after 50 ms"),
  dict(stage=2, name="loadAll keeps going when one source fails", kind="value", expr="(await loadAll([SOURCES[0], { id: 'tasks', title: 'Tasks', path: '/status/503' }])).map((r) => r.state + ':' + (r.headline || r.message))", expect=["ok:4 °C", "error:HTTP 503"]),
  dict(stage=3, name="Outage switch", kind="value", expr="[withOutage(SOURCES, 'team')[2].path, withOutage(SOURCES, 'team')[0].path, SOURCES[2].path, withOutage(SOURCES, '').every((s, i) => s.path === SOURCES[i].path)]", expect=["/status/503", "/weather?city=Toronto", "/users", True]),
  dict(stage=3, name="Health line and time", kind="value", expr="[healthLine([{ state: 'ok' }, { state: 'ok' }]), healthLine([{ state: 'ok' }, { state: 'error', title: 'Tasks' }]), updatedLabel(new Date(Date.UTC(2026, 2, 10, 9, 5, 3)))]", expect=["2 of 2 sources up", "1 of 2 sources up · down: Tasks", "Updated 09:05:03 UTC"]),
 ],
 ui=[
  dict(stage=1, name="Every widget starts in a loading state", kind="check", code="const cards = [...document.querySelectorAll('#widgets .widget')]; return cards.length === 4 && cards.every((c) => c.getAttribute('aria-busy') === 'true') && cards[0].textContent === 'WeatherLoading…'", expectText="4 cards, aria-busy true, 'Loading…'"),
  dict(stage=2, name="Widgets show their data", kind="check", code="await ready; const w = (id) => document.querySelector('[data-id=\"' + id + '\"]'); return w('weather').querySelector('.headline').textContent === '4 °C' && w('stock').querySelector('.detail').textContent === 'Cheapest: Gel pens ($3.25)' && w('team').querySelector('.detail').textContent === '1 admin, 1 editor, 1 viewer' && w('tasks').querySelector('.headline').textContent === '2 open' && w('tasks').getAttribute('aria-busy') === 'false'", expectText="weather 4 °C, Gel pens, 3 roles, 2 open"),
  dict(stage=3, name="Health line", kind="check", code="await ready; return document.querySelector('#health').textContent === '4 of 4 sources up' && /^Updated \\d\\d:\\d\\d:\\d\\d UTC$/.test(document.querySelector('#updated').textContent)", expectText="'4 of 4 sources up', 'Updated hh:mm:ss UTC'"),
  dict(stage=3, name="One outage stays contained", kind="check", code="await ready; document.querySelector('#outage').value = 'tasks'; document.querySelector('#refresh').click(); await ready; const t = document.querySelector('[data-id=\"tasks\"]'); return t.classList.contains('error') && t.textContent.includes('HTTP 503') && document.querySelector('[data-id=\"weather\"] .headline').textContent === '4 °C' && document.querySelector('#health').textContent === '3 of 4 sources up · down: Tasks'", expectText="Tasks shows HTTP 503; the others still load"),
 ],
 stages=[
  dict(n=1, slug="widgets", title="Shape the widgets", lessons=["lesson-082", "lesson-094"], goal="Turn each source's JSON into a headline and a detail, and show loading cards.", concepts=["adapters for different data shapes", "Map for counting", "aria-busy"],
       steps=["Read SOURCES and the endpoints in practice-api.js.", "Implement toWidget.", "Implement renderSkeleton.", "Run the tests."]),
  dict(n=2, slug="parallel-with-timeouts", title="Parallel loading with timeouts", lessons=["lesson-085", "lesson-079", "lesson-080"], goal="Load every source at once, each with its own timeout and error.", concepts=["AbortController", "finally for clean-up", "Promise.allSettled"],
       steps=["Implement fetchJson and loadAll.", "Implement renderWidgets and refresh.", "Run the tests, including the timeout test."]),
  dict(n=3, slug="health-and-outages", title="Health and outages", lessons=["lesson-085", "lesson-095"], goal="Report health and simulate an outage.", concepts=["deriving status from results", "UTC times", "configuration over code changes"],
       steps=["Implement withOutage, healthLine and updatedLabel.", "Implement renderHealth.", "Choose an outage and press Refresh.", "Run all the tests."]),
 ],
 troubleshooting=[("One failed source blanks the whole dashboard.", "Use Promise.allSettled and render each result on its own."), ("The timeout never fires.", "Pass { signal: controller.signal } to fetch, and call controller.abort() from setTimeout."), ("A timer keeps running after a fast response.", "Clear it in finally so it runs on success and failure.")],
 extensions=["Retry a failed source once before showing the error.", "Refresh automatically every 60 seconds and pause when the tab is hidden.", "Let the user choose the weather city."],
 prompts=prompts("Multi-Source Information Dashboard", "explain how AbortController gives my fetchJson a timeout.", "check that a slow or failing source cannot block the other widgets.", "add one automatic retry per source."),
 sampleData={"sources.json": [{"id": "weather", "path": "/weather?city=Toronto"}, {"id": "stock", "path": "/products?inStock=true&sort=price"}, {"id": "team", "path": "/users"}, {"id": "tasks", "path": "/todos"}]},
 demo="document.querySelector('#outage').value = 'tasks'; document.querySelector('#refresh').click();",
)

# ---------------------------------------------------------------- Project 35
P35 = dict(
 number=35, level=4, appTitle="Real-Time Search Interface", logicFile="search.js",
 logicIntro="search. Matching and ranking, a debounce helper, an asynchronous search service that can be cancelled, and highlighting.",
 appIntro="draws the results, waits for typing to pause, cancels stale searches and handles the keyboard. You write this file.",
 summary="Search-as-you-type over a fictional book catalogue: results are ranked, typing is debounced, stale requests are cancelled, matches are highlighted safely and the list works from the keyboard.",
 problem="Searching on every keystroke floods a service and lets slow answers overwrite newer ones. A good search box waits for a pause (debounce), cancels the request it no longer needs (AbortController), ranks results, highlights the match without innerHTML and lets keyboard users move through the results.",
 scope=SCOPE4,
 requirements=["Match when every word of the query appears in the title or author, ignoring case and extra spaces.", "Rank: title starts with the query, then title contains it, then author matches; ties by title.", "Wait 150 ms after typing stops before searching.", "The search service takes 200 ms and accepts an AbortSignal; a newer search aborts the older one.", "Highlight matches with <mark> elements built from text parts (no innerHTML).", "Results are a listbox: ArrowUp/ArrowDown/Home/End move the active option (with aria-activedescendant) and Enter selects it.", "Announce '2 results for “java”' or 'No results for “…”'."],
 userStories=["As a reader, I want results while I type without the page stuttering.", "As a keyboard user, I want to pick a result without the mouse.", "As an operator, I want fewer wasted requests."],
 acceptance=["Typing 'pat' then 'patterns' quickly runs one search and lists 'Patterns for the Web' first.", "Typing 'ja', pausing, then 'rina' aborts the 'ja' search.", "ArrowDown, ArrowUp, Enter selects 'Practical Testing'."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Search box, status, results listbox, selection."}, {"name": "Search", "file": "search.js", "role": "Catalogue, matching, ranking, debounce, service, highlighting. Your work."}, {"name": "View and events", "file": "app.js", "role": "Results, debounced input, cancellation, keyboard. Your work."}],
 flow="Input → debounce 150 ms → abort previous → service(query, signal) 200 ms → renderResults(list, query) · Keys → moveSelection → aria-activedescendant",
 html='''
<main class="app">
  <h1>Book Search</h1>
  <div class="field">
    <label for="q">Search titles and authors</label>
    <input id="q" type="search" autocomplete="off" role="combobox" aria-expanded="false" aria-controls="results" aria-autocomplete="list">
  </div>
  <p id="status" role="status" class="muted"></p>
  <ul id="results" class="list" role="listbox" aria-label="Results"></ul>
  <p id="chosen"></p>
</main>
''',
 css="#results li[aria-selected=\"true\"] { border-color: #2f5bd3; background: #eef2fd; }\nmark { background: #ffe08a; color: inherit; }\n#results .by { color: #5b6475; }",
 logic=[
  sec(0, "", '''
// Fictional catalogue.
const CATALOG = [
  { id: 1, title: "JavaScript Patterns in Practice", author: "Rina Solano" },
  { id: 2, title: "Async Adventures", author: "Tomas Berg" },
  { id: 3, title: "The Java Coffee Guide", author: "Mei Ota" },
  { id: 4, title: "Practical Testing", author: "Rina Solano" },
  { id: 5, title: "Event Loops Explained", author: "Dev Kumar" },
  { id: 6, title: "Patterns for the Web", author: "Ana Lima" },
  { id: 7, title: "Learning Canvas", author: "Tomas Berg" },
  { id: 8, title: "Script and Story", author: "Ola Jansen" },
];
// Lower case, trimmed, single spaces.
const normalize = (text) => text.toLowerCase().trim().replace(/\\s+/g, " ");
'''),
  sec(1, "words = normalize(query) split on spaces; no words → []; keep items whose normalized title + author contains every word; sort by rank (title starts 0, title contains 1, otherwise 2) then title", '''
// Matching items, best first.
function searchCatalog(query, catalog) {
  const q = normalize(query);
  if (q === "") return [];
  const words = q.split(" ");
  const rank = (item) => (normalize(item.title).startsWith(q) ? 0 : normalize(item.title).includes(q) ? 1 : 2);
  return catalog
    .filter((item) => words.every((w) => normalize(item.title + " " + item.author).includes(w)))
    .sort((a, b) => rank(a) - rank(b) || a.title.localeCompare(b.title));
}
''', ret="[]"),
  sec(2, "return a function that clears the previous timer and starts a new one; add a cancel() method", '''
// Calls fn only after the calls stop for ms milliseconds.
function debounce(fn, ms) {
  let timer = null;
  const debounced = (...args) => {
    clearTimeout(timer);
    timer = setTimeout(() => fn(...args), ms);
  };
  debounced.cancel = () => clearTimeout(timer);
  return debounced;
}
''', ret="fn"),
  sec(2, "return async (query, signal) => { wait delayMs, rejecting with an AbortError DOMException if the signal aborts; then return searchCatalog(query, catalog) }", '''
// A pretend remote search: answers after delayMs and can be cancelled.
function createSearchService(catalog, delayMs) {
  return async (query, signal) => {
    await new Promise((resolve, reject) => {
      const abort = () => reject(new DOMException("Search cancelled", "AbortError"));
      if (signal && signal.aborted) return abort();
      const timer = setTimeout(resolve, delayMs);
      if (signal) signal.addEventListener("abort", () => { clearTimeout(timer); abort(); }, { once: true });
    });
    return searchCatalog(query, catalog);
  };
}
''', ret="async () => []"),
 ] + [
  dict(stage=3, todo="escape each query word for a RegExp, split text on /(w1|w2)/i (a capture group keeps the matches) and return non-empty parts as { text, mark }", ret="[{ text, mark: false }]", code=r'''
// Splits text into parts, marking the ones that match a query word.
function highlightParts(text, query) {
  const words = normalize(query).split(" ").filter(Boolean).map((w) => w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
  if (words.length === 0) return [{ text, mark: false }];
  const re = new RegExp("(" + words.join("|") + ")", "i");
  return text.split(re).filter((part) => part !== "").map((part) => ({ text: part, mark: re.test(part) }));
}
'''.strip("\n") + "\n"),
  sec(3, "count 0 → -1; ArrowDown next (wrap to 0), ArrowUp previous (wrap to the end; from -1 too), Home 0, End last, other keys keep the index", '''
// The next active index for a key press.
function moveSelection(index, key, count) {
  if (count === 0) return -1;
  if (key === "ArrowDown") return (index + 1) % count;
  if (key === "ArrowUp") return index <= 0 ? count - 1 : index - 1;
  if (key === "Home") return 0;
  if (key === "End") return count - 1;
  return index;
}
''', ret="index"),
 ],
 app=[
  sec(0, "", '''
const $ = (id) => document.querySelector("#" + id);
let results = [];
let active = -1;
let controller = null;
let searchService = null;
let searches = 0;   // searches started (to see the debounce working)
let cancelled = 0;  // searches aborted because a newer one started
let ready = Promise.resolve();
'''),
  sec(1, "one <li role='option' id='opt-<id>' aria-selected='false'> per item with the title and ' · author', each built from highlightParts (text nodes and <mark>s); #status '<n> result(s) for “q”' / 'No results for “q”' / '' for an empty query", '''
// Draws the results for a query.
function renderResults(list, query) {
  results = list;
  active = -1;
  const parts = (text) => highlightParts(text, query).map((p) => (p.mark ? Object.assign(document.createElement("mark"), { textContent: p.text }) : document.createTextNode(p.text)));
  $("results").replaceChildren(...list.map((item) => {
    const li = document.createElement("li");
    li.id = "opt-" + item.id;
    li.setAttribute("role", "option");
    li.setAttribute("aria-selected", "false");
    const by = document.createElement("span");
    by.className = "by";
    by.append(" · ", ...parts(item.author));
    li.append(...parts(item.title), by);
    return li;
  }));
  $("q").setAttribute("aria-expanded", String(list.length > 0));
  $("q").removeAttribute("aria-activedescendant");
  const q = query.trim();
  $("status").textContent = q === "" ? "" : list.length ? list.length + (list.length === 1 ? " result" : " results") + " for “" + q + "”" : "No results for “" + q + "”";
}
'''),
  sec(2, "abort the previous controller (count it in cancelled), make a new one, searches++, await the service, renderResults; ignore AbortError", '''
// Runs one search, cancelling the one before it.
async function search(query) {
  if (controller) {
    controller.abort();
  }
  const mine = new AbortController();
  controller = mine;
  searchService = searchService || createSearchService(CATALOG, 200);
  searches++;
  try {
    const list = await searchService(query, mine.signal);
    renderResults(list, query);
  } catch (e) {
    if (e.name === "AbortError") cancelled++;
    else $("status").textContent = "Search failed: " + e.message;
  } finally {
    if (controller === mine) controller = null;
  }
}
'''),
  sec(2, "input: an empty box cancels and clears; otherwise a debounced (150 ms) call sets ready = search(value)", '''
// Searches when typing pauses.
function bindInput() {
  const later = debounce((value) => {
    ready = search(value);
  }, 150);
  $("q").addEventListener("input", () => {
    const value = $("q").value;
    if (value.trim() === "") {
      later.cancel();
      renderResults([], "");
    } else {
      later(value);
    }
  });
}
'''),
  sec(3, "keydown on #q: arrows/Home/End move active with moveSelection, update aria-selected and aria-activedescendant (preventDefault); Enter shows 'Selected: <title>' in #chosen", '''
// Keyboard support for the listbox.
function bindKeys() {
  $("q").addEventListener("keydown", (event) => {
    if (["ArrowDown", "ArrowUp", "Home", "End"].includes(event.key) && results.length) {
      event.preventDefault();
      active = moveSelection(active, event.key, results.length);
      [...$("results").children].forEach((li, i) => li.setAttribute("aria-selected", String(i === active)));
      $("q").setAttribute("aria-activedescendant", "opt-" + results[active].id);
    } else if (event.key === "Enter" && active >= 0) {
      event.preventDefault();
      $("chosen").textContent = "Selected: " + results[active].title;
    }
  });
}
'''),
  sec(0, "", '''
bindInput();
bindKeys();
'''),
 ],
 tests=[
  dict(stage=1, name="Ranking", kind="value", expr="['java', 'patterns', 'rina', '  Tomas   CANVAS '].map((q) => searchCatalog(q, CATALOG).map((b) => b.id))", expect=[[1, 3], [6, 1], [1, 4], [7]]),
  dict(stage=1, name="Empty and unmatched queries", kind="value", expr="[searchCatalog('   ', CATALOG).length, searchCatalog('zzz', CATALOG).length]", expect=[0, 0]),
  dict(stage=2, name="Debounce keeps only the last call", kind="value", expr="await new Promise((resolve) => { const calls = []; const d = debounce((x) => calls.push(x), 20); d(1); d(2); d(3); setTimeout(() => resolve(calls), 80); })", expect=[3]),
  dict(stage=2, name="The service answers and can be cancelled", kind="value", expr="(async () => { const svc = createSearchService(CATALOG, 30); const ok = (await svc('canvas')).map((b) => b.title); const c = new AbortController(); const p = svc('java', c.signal); c.abort(); return [ok, await p.catch((e) => e.name)]; })()", expect=[["Learning Canvas"], "AbortError"]),
  dict(stage=3, name="Highlight parts", kind="value", expr="[highlightParts('The Java Coffee Guide', 'java'), highlightParts('a+b', '+').length, highlightParts('Async', '')]", expect=[[{"text": "The ", "mark": False}, {"text": "Java", "mark": True}, {"text": " Coffee Guide", "mark": False}], 3, [{"text": "Async", "mark": False}]]),
  dict(stage=3, name="Moving the selection", kind="value", expr="[moveSelection(-1, 'ArrowDown', 3), moveSelection(2, 'ArrowDown', 3), moveSelection(0, 'ArrowUp', 3), moveSelection(-1, 'ArrowUp', 3), moveSelection(1, 'End', 3), moveSelection(1, 'x', 3), moveSelection(0, 'ArrowDown', 0)]", expect=[0, 0, 2, 2, 2, 1, -1]),
 ],
 ui=[
  dict(stage=1, name="Results and the status line", kind="check", code="renderResults(searchCatalog('java', CATALOG), 'java'); const items = document.querySelectorAll('#results [role=option]'); return items.length === 2 && items[0].id === 'opt-1' && document.querySelector('#status').textContent === '2 results for “java”' && document.querySelector('#q').getAttribute('aria-expanded') === 'true'", expectText="2 options, '2 results for “java”'"),
  dict(stage=2, name="Typing quickly runs one search", kind="check", code="const q = document.querySelector('#q'); const type = (v) => { q.value = v; q.dispatchEvent(new Event('input', { bubbles: true })); }; const before = searches; type('pat'); type('patterns'); await new Promise((r) => setTimeout(r, 220)); await ready; return searches - before === 1 && document.querySelector('#results li').id === 'opt-6' && document.querySelector('#status').textContent === '2 results for “patterns”'", expectText="1 search; 'Patterns for the Web' first"),
  dict(stage=2, name="A newer search cancels the older one", kind="check", code="const q = document.querySelector('#q'); const type = (v) => { q.value = v; q.dispatchEvent(new Event('input', { bubbles: true })); }; type('ja'); await new Promise((r) => setTimeout(r, 190)); type('rina'); await new Promise((r) => setTimeout(r, 220)); await ready; return cancelled === 1 && document.querySelector('#status').textContent === '2 results for “rina”'", expectText="1 cancelled; results for rina"),
  dict(stage=3, name="Matches are highlighted with <mark>", kind="check", code="const marks = [...document.querySelectorAll('#results mark')].map((m) => m.textContent); return marks.join() === 'Rina,Rina' && !document.querySelector('#results').innerHTML.includes('&lt;')", expectText="two <mark>Rina</mark>"),
  dict(stage=3, name="Keyboard selection", kind="check", code="const q = document.querySelector('#q'); const key = (k) => q.dispatchEvent(new KeyboardEvent('keydown', { key: k, bubbles: true, cancelable: true })); key('ArrowDown'); const first = q.getAttribute('aria-activedescendant'); key('ArrowDown'); key('ArrowDown'); key('Enter'); return first === 'opt-1' && q.getAttribute('aria-activedescendant') === 'opt-1' && document.querySelector('#opt-1').getAttribute('aria-selected') === 'true' && document.querySelector('#chosen').textContent === 'Selected: JavaScript Patterns in Practice'", expectText="wraps to opt-1; 'Selected: JavaScript Patterns in Practice'"),
  dict(stage=3, name="Clearing the box clears the results", kind="check", code="const q = document.querySelector('#q'); q.value = ''; q.dispatchEvent(new Event('input', { bubbles: true })); return document.querySelectorAll('#results li').length === 0 && document.querySelector('#status').textContent === '' && q.getAttribute('aria-expanded') === 'false'", expectText="no results, empty status"),
 ],
 stages=[
  dict(n=1, slug="match-and-rank", title="Match and rank", lessons=["lesson-062", "lesson-066"], goal="Find and rank matches and draw them as a listbox.", concepts=["normalizing text", "every() for all words", "sorting by rank then title"],
       steps=["Implement searchCatalog.", "Implement renderResults.", "Run the tests."]),
  dict(n=2, slug="debounce-and-cancel", title="Debounce and cancel", lessons=["lesson-077", "lesson-085", "lesson-080"], goal="Search when typing pauses and cancel searches that are no longer needed.", concepts=["closures that keep a timer", "AbortController and AbortError", "races between async answers"],
       steps=["Implement debounce and createSearchService.", "Implement search and bindInput.", "Type quickly and watch the searches counter.", "Run the tests."]),
  dict(n=3, slug="highlight-and-keyboard", title="Highlight and keyboard", lessons=["lesson-122", "lesson-073", "lesson-141"], goal="Highlight matches safely and make the results keyboard friendly.", concepts=["RegExp escaping", "split with a capture group", "aria-activedescendant", "wrapping indexes"],
       steps=["Implement highlightParts and moveSelection.", "Implement bindKeys.", "Search, then use the arrow keys and Enter.", "Run all the tests."]),
 ],
 troubleshooting=[("Old results replace new ones.", "Abort the previous controller before starting a search and ignore AbortError."), ("A query like 'c++' throws 'Invalid regular expression'.", "Escape special characters before building the RegExp."), ("Arrow keys scroll the page.", "Call event.preventDefault() when you handle the key.")],
 extensions=["Cache results per query so going back is instant.", "Show 'Searching…' while a search is in flight.", "Remember the last five searches."],
 prompts=prompts("Real-Time Search Interface", "explain how debounce and AbortController work together in my search box.", "check my highlightParts for queries with special characters.", "add a cache of recent queries."),
 sampleData={"catalog.json": [{"id": 1, "title": "JavaScript Patterns in Practice", "author": "Rina Solano"}]},
 demo="const q = document.querySelector('#q'); q.value = 'rina'; q.dispatchEvent(new Event('input'));",
)
