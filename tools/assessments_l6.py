"""Level 6 mastery assessments (Modules 26–30). Imported by assessments.py."""
from assessments_l4 import Q, practical_task, A

m26 = [
 Q("m26-01", "m", "Requirements", "Which requirement is testable?", ["The app is fast", "Search returns results within 1 second for 95% of queries", "The UI is modern", "Users like it"], 1, ["Vague.", "Correct.", "Vague.", "Not measurable as written."]),
 Q("m26-02", "m", "Requirements", "What does the W in MoSCoW mean?", ["Wanted", "Won't have this time", "Weekly", "Would"], 1, ["No.", "Correct.", "No.", "That is Could."]),
 Q("m26-03", "m", "User stories", "Which part of 'As a member, I want to cancel, so that my place goes to someone else' states the value?", ["As a member", "I want to cancel", "so that my place goes to someone else", "None"], 2, ["The role.", "The want.", "Correct.", "There is one."]),
 Q("m26-04", "m", "Acceptance criteria", "Given/When/Then scenarios are useful because…", ["They are short", "They define done in a form that becomes tests", "Managers like them", "They replace code"], 1, ["Not the reason.", "Correct.", "No.", "No."]),
 Q("m26-05", "m", "Architecture", "Which dependency breaks a ui → application → domain → data layering?", ["ui uses application", "domain uses ui", "application uses data", "ui uses domain types"], 1, ["Allowed.", "Correct.", "Allowed.", "Usually allowed."]),
 Q("m26-06", "m", "Architecture", "Where must the rule 'two bookings per day' be enforced?", ["Only in the page", "On the server (service layer)", "In CSS", "In the README"], 1, ["Bypassable.", "Correct.", "No.", "No."]),
 Q("m26-07", "m", "Data modeling", "How should money be stored?", ["As floating-point dollars", "As integer cents (or a decimal type)", "As strings with $", "It does not matter"], 1, ["Rounding errors.", "Correct.", "Hard to calculate.", "It does."]),
 Q("m26-08", "m", "Planning", "Why give estimates as a range?", ["To look careful", "Work is uncertain; a range communicates risk", "Ranges are required", "To work less"], 1, ["No.", "Correct.", "No.", "No."]),
]
p26 = practical_task("A requirements traceability check",
 ["Write `trace(requirements, tests)` where requirements is an array of { id, priority } and tests is an array of { name, covers: [ids] }.", "Return an array of lines: for each requirement in order, `\"<id> <priority>: <n> test(s)\"`; then `\"untested musts: <ids joined ', ' or 'none'>\"`.", "Press **Run Code and Tests**."],
 '// write trace here\n\nconsole.log(trace([{ id: "R1", priority: "must" }, { id: "R2", priority: "should" }, { id: "R3", priority: "must" }], [{ name: "books", covers: ["R1"] }, { name: "limits", covers: ["R1", "R2"] }]).join("\\n"));\n',
 [{"name": "Traces requirements", "kind": "output", "expect": ["R1 must: 2 test(s)\nR2 should: 1 test(s)\nR3 must: 0 test(s)\nuntested musts: R3"]},
  {"name": "All covered", "kind": "value", "expr": "trace([{ id: \"A\", priority: \"must\" }], [{ name: \"t\", covers: [\"A\"] }]).at(-1)", "expect": "untested musts: none"}],
 '''function trace(requirements, tests) {
  const count = (id) => tests.filter((t) => t.covers.includes(id)).length;
  const lines = requirements.map((r) => r.id + " " + r.priority + ": " + count(r.id) + " test(s)");
  const untested = requirements.filter((r) => r.priority === "must" && count(r.id) === 0).map((r) => r.id);
  lines.push("untested musts: " + (untested.join(", ") || "none"));
  return lines;
}

console.log(trace([{ id: "R1", priority: "must" }, { id: "R2", priority: "should" }, { id: "R3", priority: "must" }], [{ name: "books", covers: ["R1"] }, { name: "limits", covers: ["R1", "R2"] }]).join("\\n"));
''')

m27 = [
 Q("m27-01", "m", "Observer", "Why should subscribe return an unsubscribe function?", ["Style", "So listeners can be removed and do not leak", "It is faster", "Required by JavaScript"], 1, ["No.", "Correct.", "No.", "No."]),
 Q("m27-02", "m", "Publish-subscribe", "What does an event bus decouple?", ["CSS from HTML", "Publishers from subscribers", "Tests from code", "Client from server"], 1, ["No.", "Correct.", "No.", "No."]),
 Q("m27-03", "m", "Strategy", "What do interchangeable strategies share?", ["A name", "An interface", "A file", "A class"], 1, ["No.", "Correct.", "No.", "Not necessarily."]),
 Q("m27-04", "m", "Factory", "createNotifier({ type: \"sms\" }) is an example of…", ["Observer", "A factory", "A repository", "Dependency injection"], 1, ["No.", "Correct.", "No.", "Related, but no."]),
 Q("m27-05", "m", "Repository", "What should a repository's findById return so callers cannot change stored data by accident?", ["The stored object", "A copy (or null)", "A SQL string", "A promise of undefined"], 1, ["Leaks state.", "Correct.", "No.", "No."]),
 Q("m27-06", "m", "Dependency injection", "Which makes a function easy to test with a fixed date?", ["Calling new Date() inside", "Receiving a clock function as a parameter", "A global variable", "Reading the system time twice"], 1, ["Hidden dependency.", "Correct.", "Hidden.", "No."]),
 Q("m27-07", "m", "Failure recovery", "Which error should be retried?", ["400 Bad Request", "503 Service Unavailable on a GET", "401 Unauthorized", "422 validation error"], 1, ["Will fail again.", "Correct.", "Needs credentials.", "Will fail again."]),
 Q("m27-08", "m", "Error boundaries", "One widget throws while rendering a dashboard. What should happen?", ["The whole page goes blank", "That widget shows a fallback; the rest keep working", "The browser reloads", "The error is ignored silently"], 1, ["Poor design.", "Correct.", "No.", "Report it."]),
]
p27 = practical_task("A service with injected dependencies",
 ["Write `createCheckout({ prices, clock })` returning `{ total(items) }`.", "items is an array of { sku, qty }; prices.get(sku) returns a price in cents or undefined. Unknown skus throw `Error(\"Unknown SKU <sku>\")`.", "Between 17:00 and 18:59 (hour from clock().getHours()), apply a 10% happy-hour discount, rounded to whole cents. Return the total in cents.", "Press **Run Code and Tests**."],
 '// write createCheckout here\n\nconst prices = new Map([["tea", 250], ["cake", 400]]);\nconst at = (h) => () => new Date(2026, 0, 5, h, 0);\nconsole.log(createCheckout({ prices, clock: at(10) }).total([{ sku: "tea", qty: 2 }, { sku: "cake", qty: 1 }]));\nconsole.log(createCheckout({ prices, clock: at(17) }).total([{ sku: "tea", qty: 2 }, { sku: "cake", qty: 1 }]));\n',
 [{"name": "Totals with injected clock", "kind": "output", "expect": ["900", "810"]},
  {"name": "Unknown SKU", "kind": "value", "expr": "(() => { try { createCheckout({ prices: new Map(), clock: () => new Date() }).total([{ sku: \"x\", qty: 1 }]); } catch (e) { return e.message; } })()", "expect": "Unknown SKU x"},
  {"name": "19:00 is full price", "kind": "value", "expr": "createCheckout({ prices: new Map([[\"a\", 100]]), clock: () => new Date(2026, 0, 5, 19, 0) }).total([{ sku: \"a\", qty: 1 }])", "expect": 100}],
 '''function createCheckout({ prices, clock }) {
  return {
    total(items) {
      let cents = 0;
      for (const { sku, qty } of items) {
        const price = prices.get(sku);
        if (price === undefined) throw new Error("Unknown SKU " + sku);
        cents += price * qty;
      }
      const hour = clock().getHours();
      return hour >= 17 && hour < 19 ? Math.round(cents * 0.9) : cents;
    }
  };
}

const prices = new Map([["tea", 250], ["cake", 400]]);
const at = (h) => () => new Date(2026, 0, 5, h, 0);
console.log(createCheckout({ prices, clock: at(10) }).total([{ sku: "tea", qty: 2 }, { sku: "cake", qty: 1 }]));
console.log(createCheckout({ prices, clock: at(17) }).total([{ sku: "tea", qty: 2 }, { sku: "cake", qty: 1 }]));
''')

m28 = [
 Q("m28-01", "m", "AI workflow", "Which task suits an AI assistant best?", ["Approving a security design", "Drafting test cases you will review", "Choosing your architecture alone", "Merging pull requests"], 1, ["Human decision.", "Correct.", "Human decision.", "Human responsibility."]),
 Q("m28-02", "m", "AI workflow", "What should never be pasted into an unapproved AI tool?", ["A public error message", "Production API keys and customer data", "A small snippet you wrote", "A question about syntax"], 1, ["Usually fine.", "Correct.", "Check policy, usually fine.", "Fine."]),
 Q("m28-03", "m", "Prompts", "Which addition most improves a coding prompt?", ["Capital letters", "Input/output examples including edge cases", "A longer title", "Saying it is urgent"], 1, ["No.", "Correct.", "No.", "No."]),
 Q("m28-04", "m", "Verification", "Where should tests for generated code come from?", ["The code's current output", "The requirement", "The AI's explanation", "Nowhere"], 1, ["Agrees with bugs.", "Correct.", "Not by itself.", "No."]),
 Q("m28-05", "m", "Verification", "Generated code calls array.last(). What is the likely problem?", ["None", "The method does not exist (hallucination)", "It is slow", "It needs await"], 1, ["It throws.", "Correct.", "No.", "No."]),
 Q("m28-06", "m", "Refactoring", "A refactor changed qty || 1 to a default parameter qty = 1. What changed?", ["Nothing", "0 and null are no longer replaced", "It became async", "It throws for 0"], 1, ["Something did.", "Correct.", "No.", "No."]),
 Q("m28-07", "m", "Integration", "Where must an AI API key live?", ["In browser JavaScript", "On your server, from configuration", "In localStorage", "In the HTML"], 1, ["Public.", "Correct.", "Readable.", "Public."]),
 Q("m28-08", "m", "Integration", "A model returns 'I think it is positive.' Your app expects one label. What should it do?", ["Store it", "Validate against allowed labels and fall back (e.g. needs-review)", "Crash", "Retry forever"], 1, ["Bad data.", "Correct.", "No.", "No."]),
]
p28 = practical_task("Validate a model's structured reply",
 ["Write `parseTags(reply, allowed)` for a reply string expected to look like `\"Tags: a, b, c\"`.", "Return `{ ok: true, tags }` with the tags lower-cased, trimmed, de-duplicated and limited to the `allowed` list (in reply order).", "Return `{ ok: false, error: \"wrong format\" }` when the reply does not start with `Tags:`, and `{ ok: false, error: \"no allowed tags\" }` when none remain.", "Press **Run Code and Tests**."],
 '// write parseTags here\n\nconst allowed = ["yoga", "pilates", "spin", "beginner"];\nconsole.log(parseTags("Tags: Yoga, beginner, yoga, outdoor", allowed));\nconsole.log(parseTags("Sure! Here are some tags", allowed));\nconsole.log(parseTags("Tags: running", allowed));\n',
 [{"name": "Parses and validates", "kind": "output", "expect": ["{ok: true, tags: [\"yoga\", \"beginner\"]}", "{ok: false, error: \"wrong format\"}", "{ok: false, error: \"no allowed tags\"}"]}],
 '''function parseTags(reply, allowed) {
  if (typeof reply !== "string" || !reply.startsWith("Tags:")) return { ok: false, error: "wrong format" };
  const tags = [...new Set(reply.slice(5).split(",").map((t) => t.trim().toLowerCase()).filter((t) => allowed.includes(t)))];
  return tags.length ? { ok: true, tags } : { ok: false, error: "no allowed tags" };
}

const allowed = ["yoga", "pilates", "spin", "beginner"];
console.log(parseTags("Tags: Yoga, beginner, yoga, outdoor", allowed));
console.log(parseTags("Sure! Here are some tags", allowed));
console.log(parseTags("Tags: running", allowed));
''')

m29 = [
 Q("m29-01", "m", "Accessibility", "Why prefer <button> to <div onclick>?", ["Styling", "Focus, keyboard support and the button role come built in", "Speed", "SEO only"], 1, ["No.", "Correct.", "No.", "No."]),
 Q("m29-02", "m", "Accessibility", "Minimum WCAG AA contrast for normal text?", ["3:1", "4.5:1", "7:1", "10:1"], 1, ["Large text.", "Correct.", "AAA.", "No."]),
 Q("m29-03", "m", "Responsive design", "What does a container query respond to?", ["The viewport", "The component's container size", "The device", "The user agent"], 1, ["Media query.", "Correct.", "No.", "No."]),
 Q("m29-04", "m", "Responsive design", "What does srcset let the browser do?", ["Animate images", "Choose an image file that fits the slot and pixel density", "Lazy-load scripts", "Add alt text"], 1, ["No.", "Correct.", "No.", "No."]),
 Q("m29-05", "m", "Build tools", "Why add content hashes to file names?", ["Security", "Long caching with new names when content changes", "Smaller files", "SEO"], 1, ["No.", "Correct.", "No.", "No."]),
 Q("m29-06", "m", "Deployment", "What does a feature flag separate?", ["CSS from JS", "Deploying code from releasing a feature", "Tests from builds", "Staging from production data"], 1, ["No.", "Correct.", "No.", "No."]),
 Q("m29-07", "m", "Deployment", "Users flip between old and new checkout during a 20% rollout. Likely cause?", ["Caching", "Math.random() decides each time instead of a stable user bucket", "Slow servers", "Feature flags cannot do percentages"], 1, ["No.", "Correct.", "No.", "They can."]),
 Q("m29-08", "m", "Monitoring", "Why report p95 latency rather than the mean?", ["It is smaller", "It shows what slow requests are like", "Tools only show p95", "It is cheaper"], 1, ["No.", "Correct.", "No.", "No."]),
]
p29 = practical_task("A release readiness check",
 ["Write `ready(app)` where app is `{ contrastRatios: [numbers], bundleKB, p95ms, tests: { passed, failed }, envVars: { name: value } , requiredEnv: [names] }`.", "Return an array of problems in this order: `\"contrast <r> below 4.5\"` for each ratio under 4.5 (r with 2 decimals); `\"bundle <kb> KB over 200 KB\"`; `\"p95 <ms> ms over 500 ms\"`; `\"<n> failing tests\"`; `\"missing env <name>\"` for each required variable that is missing or empty.", "Press **Run Code and Tests**."],
 '// write ready here\n\nconsole.log(ready({ contrastRatios: [7.1, 3.2], bundleKB: 240, p95ms: 320, tests: { passed: 80, failed: 2 }, envVars: { API_URL: "https://api.example.com", DB_URL: "" }, requiredEnv: ["API_URL", "DB_URL", "LOG_LEVEL"] }));\n',
 [{"name": "Lists problems", "kind": "output", "expect": ["[\"contrast 3.20 below 4.5\", \"bundle 240 KB over 200 KB\", \"2 failing tests\", \"missing env DB_URL\", \"missing env LOG_LEVEL\"]"]},
  {"name": "Ready app", "kind": "value", "expr": "ready({ contrastRatios: [5], bundleKB: 100, p95ms: 200, tests: { passed: 1, failed: 0 }, envVars: { A: \"x\" }, requiredEnv: [\"A\"] }).length", "expect": 0}],
 '''function ready(app) {
  const problems = [];
  for (const r of app.contrastRatios) if (r < 4.5) problems.push("contrast " + r.toFixed(2) + " below 4.5");
  if (app.bundleKB > 200) problems.push("bundle " + app.bundleKB + " KB over 200 KB");
  if (app.p95ms > 500) problems.push("p95 " + app.p95ms + " ms over 500 ms");
  if (app.tests.failed > 0) problems.push(app.tests.failed + " failing tests");
  for (const name of app.requiredEnv) if (!app.envVars[name]) problems.push("missing env " + name);
  return problems;
}

console.log(ready({ contrastRatios: [7.1, 3.2], bundleKB: 240, p95ms: 320, tests: { passed: 80, failed: 2 }, envVars: { API_URL: "https://api.example.com", DB_URL: "" }, requiredEnv: ["API_URL", "DB_URL", "LOG_LEVEL"] }));
''')

m30 = [
 Q("m30-01", "m", "Project selection", "What makes a strong portfolio project?", ["A tutorial clone", "A complete app solving a real problem, showing several skills", "The most features", "The newest framework"], 1, ["Shows little.", "Correct.", "Not if unfinished.", "Not by itself."]),
 Q("m30-02", "m", "Project selection", "What is an MVP?", ["Most valuable player", "The smallest version that solves the core problem end to end", "A mock-up", "Version 2"], 1, ["No.", "Correct.", "No.", "No."]),
 Q("m30-03", "m", "Building", "What is a vertical slice?", ["One layer for all features", "One feature through every layer, working end to end", "A CSS grid", "A test level"], 1, ["Horizontal.", "Correct.", "No.", "No."]),
 Q("m30-04", "m", "Building", "Which three states should an async action show?", ["Start, middle, end", "Loading, success, error", "On, off, unknown", "New, old, stale"], 1, ["No.", "Correct.", "No.", "No."]),
 Q("m30-05", "m", "Testing", "What does 100% line coverage prove?", ["No bugs", "Every line ran; not that results were checked", "Fast code", "Accessibility"], 1, ["No.", "Correct.", "No.", "No."]),
 Q("m30-06", "m", "Publishing", "Publishing with no licence means…", ["Public domain", "All rights reserved", "MIT", "GPL"], 1, ["No.", "Correct.", "No.", "No."]),
 Q("m30-07", "m", "Publishing", "Scripts load locally but 404 on GitHub Pages under /app/. Likely?", ["Slow host", "Absolute /paths that ignore the base path", "Missing README", "Too many files"], 1, ["No.", "Correct.", "No.", "No."]),
 Q("m30-08", "m", "Presenting", "What should a five-minute demo be built around?", ["Every screen", "A user's journey solving their problem", "The code", "The database"], 1, ["Too much.", "Correct.", "Not first.", "Not first."]),
]
p30 = practical_task("A roadmap planner",
 ["Write `roadmap(ideas, weeks)` where ideas are `{ name, reach, impact, confidence, effort }`.", "Throw `Error(\"<name>: effort must be greater than 0\")` for any idea with effort <= 0.", "Rank by RICE = reach × impact × confidence ÷ effort (highest first) and take ideas while their total effort fits in `weeks`, skipping ones that do not fit.", "Return lines `\"<score rounded> <name>\"` for scheduled ideas, then `\"later: <names joined ', ' or 'none'>\"`.", "Press **Run Code and Tests**."],
 '// write roadmap here\n\nconsole.log(roadmap([\n  { name: "Waiting list", reach: 300, impact: 2, confidence: 0.8, effort: 3 },\n  { name: "Payments", reach: 500, impact: 3, confidence: 0.5, effort: 8 },\n  { name: "Dark mode", reach: 400, impact: 0.5, confidence: 1, effort: 1 }\n], 5).join("\\n"));\n',
 [{"name": "Plans the roadmap", "kind": "output", "expect": ["200 Dark mode\n160 Waiting list\nlater: Payments"]},
  {"name": "Zero effort", "kind": "value", "expr": "(() => { try { roadmap([{ name: \"Typo\", reach: 1, impact: 1, confidence: 1, effort: 0 }], 1); } catch (e) { return e.message; } })()", "expect": "Typo: effort must be greater than 0"}],
 '''function roadmap(ideas, weeks) {
  for (const i of ideas) if (!(i.effort > 0)) throw new Error(i.name + ": effort must be greater than 0");
  const rice = (i) => (i.reach * i.impact * i.confidence) / i.effort;
  const lines = [], later = [];
  let used = 0;
  for (const i of [...ideas].sort((a, b) => rice(b) - rice(a))) {
    if (used + i.effort <= weeks) { used += i.effort; lines.push(Math.round(rice(i)) + " " + i.name); }
    else later.push(i.name);
  }
  lines.push("later: " + (later.join(", ") || "none"));
  return lines;
}

console.log(roadmap([
  { name: "Waiting list", reach: 300, impact: 2, confidence: 0.8, effort: 3 },
  { name: "Payments", reach: 500, impact: 3, confidence: 0.5, effort: 8 },
  { name: "Dark mode", reach: 400, impact: 0.5, confidence: 1, effort: 1 }
], 5).join("\\n"));
''')

ASSESS6 = [
 A(26, 126, "requirements, user stories and acceptance criteria, application architecture, data modeling, and planning and estimation", m26, p26),
 A(27, 131, "observer and publish-subscribe, strategy and factory, repository and service layers, dependency injection, and error boundaries and failure recovery", m27, p27),
 A(28, 136, "working with an AI coding partner, precise prompts, verifying generated code, debugging and refactoring with AI, and integrating AI into applications", m28, p28),
 A(29, 141, "accessibility engineering, responsive interfaces, build tools and bundles, deployment and CI, and monitoring, maintenance and documentation", m29, p29),
 A(30, 146, "selecting, building, testing, documenting, publishing and presenting a portfolio application", m30, p30),
]
