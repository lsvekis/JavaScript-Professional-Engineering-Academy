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

if (typeof module !== "undefined" && module.exports) {
  module.exports = { API_BASE, PRACTICE_DATA, offlineFetch, apiFetch };
}
