const reports = [];
function boundary(name, fn, fallback) {
  try { return fn(); }
  catch (e) { reports.push({ feature: name, type: e.name }); return fallback; }
}
const page = [
  boundary("profile", () => "Ada Park", "Guest"),
  boundary("bookings", () => { throw new Error("db timeout"); }, "Bookings are unavailable right now"),
  boundary("offers", () => JSON.parse("{bad json"), "")
];
console.log(page);
console.log(reports.map((r) => r.feature + ": " + r.type));
