"""Level 6 learning objects (098–100): application mastery laboratories. Each program runs in the sandboxed preview.
Imported by resources.py."""
from objects_l2 import O
from objects_l3 import lab

P = "<p id=\"out\">Open the console below the preview.</p>"

OBJ6 = [
 O(98, "Application architecture designer", ["lesson-126", "lesson-127", "lesson-128", "lesson-129", "lesson-131", "lesson-146", "lesson-147"],
   "Describe an application as components in layers, check the dependency rules, trace a feature through the layers and see which requirements each part satisfies.",
   "Architecture is the set of decisions that are expensive to change: which parts exist, what each is responsible for and how they depend on each other. A common shape is ui → application (services) → domain → data, with dependencies pointing one way only. Each requirement should be traceable to the components that implement it and the tests that check it.",
   ["Run Layer rules and add an import from domain to ui. What is reported?", "In Trace a feature, add a step that sends an email. Which layer should own it?", "In Requirements map, remove the repository component. Which requirements lose their implementation?"],
   ("Which dependency breaks a layered architecture?", ["ui imports application", "application imports domain", "domain imports ui", "data is used by application"], 2, "Inner layers must not depend on outer ones."),
   projects=("project-51", "project-55", "project-56", "project-60"),
   programs=[
    lab("Layer rules", P, """
const layers = ["ui", "application", "domain", "data"];
const components = {
  BookingPage: "ui", TimetableView: "ui",
  BookingService: "application", ReminderService: "application",
  Booking: "domain", Schedule: "domain",
  BookingRepo: "data", ClassRepo: "data"
};
const imports = [
  ["BookingPage", "BookingService"], ["TimetableView", "Schedule"], ["BookingService", "Booking"],
  ["BookingService", "BookingRepo"], ["ReminderService", "BookingRepo"], ["Booking", "TimetableView"]
];
for (const [from, to] of imports) {
  const ok = layers.indexOf(components[to]) > layers.indexOf(components[from]);
  console.log(ok ? "✓" : "✗", from, "(" + components[from] + ") ->", to, "(" + components[to] + ")");
}
""", "Each layer may only depend on layers below it."),
    lab("Trace a feature", P, """
const flow = [
  { step: "Book button clicked", layer: "ui", does: "collect class id, disable button" },
  { step: "POST /bookings", layer: "api", does: "authenticate, validate body" },
  { step: "bookingService.book()", layer: "application", does: "7-day limit, capacity, one per member" },
  { step: "bookingRepo.save()", layer: "data", does: "INSERT with UNIQUE(member, class)" },
  { step: "201 Created", layer: "api", does: "return the booking" },
  { step: "Confirmation shown", layer: "ui", does: "announce in a live region, re-enable" }
];
flow.forEach((f, i) => console.log(String(i + 1) + ".", f.layer.padEnd(12), f.step.padEnd(24), f.does));
const trusted = flow.filter((f) => f.layer !== "ui").length;
console.log(trusted + " of " + flow.length + " steps run on the server, where rules cannot be bypassed");
""", "Rules belong in layers the user cannot bypass."),
    lab("Requirements map", P, """
const requirements = { R1: "Members book a class", R2: "No overbooking", R3: "Reminder 24 h before", R4: "Page usable by keyboard" };
const components = {
  BookingPage: ["R1", "R4"], BookingService: ["R1", "R2"], BookingRepo: ["R2"], ReminderService: ["R3"]
};
const tests = { R1: 4, R2: 3, R3: 0, R4: 1 };
for (const [id, text] of Object.entries(requirements)) {
  const by = Object.keys(components).filter((c) => components[c].includes(id));
  console.log(id, text.padEnd(26), "built by:", (by.join(", ") || "nothing").padEnd(28), "tests:", tests[id] || "none");
}
""", "Every requirement should be built somewhere and tested somewhere.")]),
 O(99, "AI-generated code verification laboratory", ["lesson-136", "lesson-137", "lesson-138", "lesson-139", "lesson-140"],
   "Take code an assistant might suggest and verify it: run requirement tests, compare it with a reference on many inputs, scan for risky patterns and check that a refactor keeps behaviour.",
   "AI-generated code is a draft. It can call functions that do not exist, miss edge cases, change behaviour during a refactor or introduce security risks, while still looking tidy. Verification means tests written from the requirement, differential checks against a simple reference, property checks on many generated inputs and a scan for patterns such as eval or innerHTML.",
   ["Run Requirement tests. Which case reveals the bug in the suggested sum?", "In Differential check, fix uniqueFast so every input matches.", "In Risk scan, add a line using setTimeout with a string and extend the rules to catch it."],
   ("A generated function passes the one test you wrote. What should you do next?", ["Merge it", "Add edge cases and compare with a reference", "Ask the AI if it is correct", "Delete the test"], 1, "One passing test proves little; probe edge cases and compare."),
   projects=("project-53", "project-54", "project-59"),
   programs=[
    lab("Requirement tests", P, """
// Suggested by an assistant: "returns the total of the numbers"
function sum(list) {
  let total = 0;
  for (let i = 1; i < list.length; i++) total += list[i];
  return total;
}
const cases = [[[], 0], [[5], 5], [[2, 3, 4], 9], [[-1, 1], 0]];
for (const [input, want] of cases) {
  const got = sum(input);
  console.log(got === want ? "✓" : "✗", JSON.stringify(input), "->", got, "expected", want);
}
""", "Tests come from the requirement, not from the code."),
    lab("Differential check", P, """
const uniqueFast = (a) => a.filter((x, i) => a.indexOf(x) === i);
const uniqueReference = (a) => [...new Set(a)];
let seed = 7;
const rand = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const pool = [0, 1, 2, "2", NaN, null, undefined];
const show = (a) => "[" + a.map((x) => (typeof x === "string" ? JSON.stringify(x) : String(x))).join(", ") + "]";
const same = (a, b) => a.length === b.length && a.every((x, i) => Object.is(x, b[i]));
let differences = 0;
for (let n = 0; n < 300; n++) {
  const input = Array.from({ length: Math.floor(rand() * 6) }, () => pool[Math.floor(rand() * pool.length)]);
  const a = uniqueFast(input), b = uniqueReference(input);
  if (!same(a, b) && differences++ < 3) console.log("differs:", show(input), show(a), "vs", show(b));
}
console.log(differences + " of 300 random inputs differ");
""", "indexOf never finds NaN, so NaN values disappear."),
    lab("Risk scan", P, """
const suggestion = [
  "const html = '<li>' + comment.text + '</li>';",
  "list.innerHTML += html;",
  "const total = eval(expression);",
  "db.run(\\"SELECT * FROM users WHERE id = \\" + id);",
  "const key = \\"sk_live_12345678\\";",
  "items.forEach((i) => console.log(i.name));"
];
const rules = [
  [/innerHTML\\s*\\+?=/, "innerHTML with data (XSS)"],
  [/\\beval\\(/, "eval"],
  [/(SELECT|INSERT|UPDATE|DELETE)[^"]*"\\s*\\+/, "SQL built with +"],
  [/(sk|pk)_(live|test)_\\w{6,}/, "secret in code"]
];
suggestion.forEach((line, i) => {
  const found = rules.filter(([re]) => re.test(line)).map(([, label]) => label);
  console.log(String(i + 1).padStart(2), found.length ? "⚠ " + found.join(", ") : "ok");
});
""", "A scan shows where to look; it does not prove safety."),
    lab("Refactor check", P, """
const before = (qty, unit) => { const q = qty || 1; return q + " " + unit + (q === 1 ? "" : "s"); };
const after = (qty = 1, unit) => qty + " " + unit + (qty === 1 ? "" : "s");   // suggested refactor
const inputs = [[3, "box"], [1, "box"], [undefined, "box"], [0, "box"], [null, "box"]];
for (const args of inputs) {
  const a = before(...args), b = after(...args);
  console.log(a === b ? "same   " : "CHANGED", "qty " + String(args[0]).padEnd(9), JSON.stringify(a), JSON.stringify(b));
}
""", "Default parameters only replace undefined; || also replaces 0, null and empty strings.")]),
 O(100, "Production readiness assessment", ["lesson-141", "lesson-143", "lesson-144", "lesson-145", "lesson-148", "lesson-149", "lesson-150"],
   "Score an application against a production checklist (accessibility, performance, security, testing, deployment, monitoring and documentation) and walk a release through its gates.",
   "An application is production-ready when people can use it (accessible, responsive, fast), trust it (tested, secure, configured correctly), operate it (deployable, monitored, recoverable) and understand it (documented). Readiness is not a feeling: each item can be checked, scored and tracked.",
   ["Run Readiness score and fix the two lowest areas. How does the grade change?", "In Release gates, make the canary's error rate rise. Where does the release stop?", "In Service levels, change the latency target and see whether the error budget is breached."],
   ("Which is a symptom-based alert?", ["CPU above 50%", "Checkout error rate above 2% for 5 minutes", "Any exception logged", "Disk 10% used"], 1, "Alert on what users feel, over a time window."),
   projects=("project-57", "project-58", "project-60"),
   programs=[
    lab("Readiness score", P, """
const checklist = {
  accessibility: { "controls have names": true, "contrast AA": true, "keyboard only works": false },
  performance: { "bundle under budget": true, "images use srcset": false, "p95 under 500 ms": true },
  security: { "no secrets in repo": true, "inputs validated": true, "output encoded": true },
  testing: { "unit tests": true, "integration tests": true, "end-to-end journey": false },
  operations: { "health check": true, "structured logs": true, "alerts": false, "rollback plan": false },
  documentation: { "README": true, "setup works": true, "licence": false }
};
let total = 0, passed = 0;
for (const [area, items] of Object.entries(checklist)) {
  const values = Object.values(items), ok = values.filter(Boolean).length;
  total += values.length; passed += ok;
  const missing = Object.keys(items).filter((k) => !items[k]);
  console.log(area.padEnd(14), "█".repeat(ok) + "░".repeat(values.length - ok), missing.length ? "missing: " + missing.join(", ") : "");
}
const pct = Math.round((passed / total) * 100);
console.log("score", pct + "%", pct >= 90 ? "ready" : pct >= 75 ? "nearly ready" : "not ready");
""", "Each missing item is a concrete task."),
    lab("Release gates", P, """
const gates = [
  ["lint", () => true], ["unit tests", () => true], ["build", () => true],
  ["bundle budget", () => 182 <= 200], ["deploy to staging", () => true], ["staging smoke test", () => true],
  ["canary 5% for 30 min", () => 0.004 <= 0.01], ["full rollout", () => true]
];
for (const [name, check] of gates) {
  const ok = check();
  console.log(ok ? "✓" : "✗", name);
  if (!ok) { console.log("release stopped; production unchanged"); break; }
}
""", "A failing gate stops the release before users are affected."),
    lab("Service levels", P, """
const minutes = Array.from({ length: 60 }, (_, i) => ({ requests: 1000, errors: i >= 40 && i < 46 ? 60 : 2, p95: i >= 40 && i < 46 ? 900 : 180 }));
const total = minutes.reduce((s, m) => s + m.requests, 0);
const errors = minutes.reduce((s, m) => s + m.errors, 0);
const availability = (1 - errors / total) * 100;
const budget = total * 0.005;
console.log("availability", availability.toFixed(2) + "%", "(target 99.5%)");
console.log("error budget used", errors, "of", budget, "=", Math.round((errors / budget) * 100) + "%");
const slow = minutes.filter((m) => m.p95 > 500).length;
console.log("minutes with p95 over 500 ms:", slow, slow >= 5 ? "→ alert would have fired" : "");
""", "Error budgets turn reliability targets into numbers you can spend.")]),
]
