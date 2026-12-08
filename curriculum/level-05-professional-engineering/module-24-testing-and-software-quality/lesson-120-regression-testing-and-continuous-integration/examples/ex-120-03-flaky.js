function isWeekend(date = new Date()) { const d = date.getUTCDay(); return d === 0 || d === 6; }
function deliveryMessage(now) { return isWeekend(now) ? "Ships Monday" : "Ships today"; }
// A test that assumed "today" is a weekday would pass Monday to Friday and fail on weekends.
const days = Array.from({ length: 7 }, (_, i) => new Date(Date.UTC(2026, 11, 7 + i)));
const results = days.map((d) => deliveryMessage(d) === "Ships today");
console.log(results.map((ok) => (ok ? "pass" : "FAIL")).join(" "));
console.log("flaky on", results.filter((ok) => !ok).length, "days of 7; fix: pass the date in");
