"""Level 4 learning objects (056–080): browser laboratories. Each program runs in the sandboxed preview. Imported by resources.py."""
from objects_l2 import O
from objects_l3 import lab

P = "<p id=\"out\">Open the console below the preview.</p>"
CAN = "<canvas id=\"c\" width=\"240\" height=\"140\" style=\"border:1px solid #94a3b8\"></canvas>\n<p id=\"out\"></p>"

OBJ4 = [
 O(56, "Call stack visualizer", ["lesson-076", "lesson-080"],
   "Run nested function calls and see the call stack grow and shrink, including what happens when an error is thrown deep inside.",
   "JavaScript runs one function at a time. Each call pushes a frame onto the call stack, and returning pops it off. Synchronous code runs to completion before anything else; an error unwinds the stack until a try/catch handles it. console.trace and error.stack show the current stack.",
   ["Run Nested calls and match each enter/leave line to the stack depth.", "In Unwinding, move the try/catch into middle(). Which lines still run?", "In Stack trace, read the order of the function names."],
   ("a() calls b(), and b() calls c(). Which function finishes first?", ["a", "b", "c", "They finish together"], 2, "The last call pushed is the first popped."),
   projects=("project-35",),
   programs=[
    lab("Nested calls", P, """
const depth = [];
function enter(name) { depth.push(name); console.log("  ".repeat(depth.length - 1) + "enter " + name + "  stack: " + depth.join(" > ")); }
function leave() { const name = depth.pop(); console.log("  ".repeat(depth.length) + "leave " + name); }
function inner() { enter("inner"); leave(); }
function middle() { enter("middle"); inner(); leave(); }
function outer() { enter("outer"); middle(); leave(); }
outer();
""", "Each call adds a frame; each return removes the most recent one."),
    lab("Unwinding", P, """
function inner() { throw new Error("Disk full"); }
function middle() { inner(); console.log("middle: after inner (never printed)"); }
function outer() {
  try { middle(); }
  catch (e) { console.log("outer caught: " + e.message); }
  console.log("outer continues");
}
outer();
""", "The error skips the rest of middle and is caught in outer."),
    lab("Stack trace", P, """
function c() { return new Error("where am I?").stack.split("\\n").filter((l) => /\\b(a|b|c)\\b/.test(l)).length; }
function b() { return c(); }
function a() { return b(); }
console.log("frames named a, b or c in the stack:", a());
""", "error.stack lists the frames that were active when the error was created.")]),
 O(57, "Callback execution explorer", ["lesson-077"],
   "Compare synchronous callbacks, timer callbacks and event callbacks and see exactly when each one runs.",
   "A callback is a function you hand to other code to call later. Array methods call callbacks immediately (synchronously); setTimeout and event listeners call them later, after the current code finishes. Nesting callbacks for steps that depend on each other quickly becomes hard to read and to handle errors in, which is why promises were introduced.",
   ["Run Sync vs async and predict the order before reading the console.", "In Timers, change 0 ms to 50 ms. Does anything change in the order?", "In Callback chain, add a fourth step. How deep does the nesting get?"],
   ("`setTimeout(f, 0); console.log(\"x\");` Which runs first?", ["f", "console.log(\"x\")", "Random", "Both at once"], 1, "Timer callbacks wait for the current script to finish."),
   projects=("project-35",),
   programs=[
    lab("Sync vs async", P, """
console.log("1 start");
[10, 20].forEach((n) => console.log("2 forEach callback", n));
setTimeout(() => console.log("4 timer callback"), 0);
document.querySelector("#out").addEventListener("click", () => console.log("3 click callback"));
document.querySelector("#out").click();
console.log("3b end of script");
""", "forEach and dispatched clicks call back immediately; timers wait."),
    lab("Timers", P, """
setTimeout(() => console.log("B after 30 ms"), 30);
setTimeout(() => console.log("A after 0 ms"), 0);
setTimeout(() => console.log("C after 60 ms"), 60);
console.log("timers scheduled");
""", "Timers run in order of their delay, after the script finishes."),
    lab("Callback chain", P, """
function step(name, next) { setTimeout(() => { console.log("done: " + name); next(); }, 20); }
step("load user", () => {
  step("load orders", () => {
    step("render", () => console.log("all steps finished"));
  });
});
""", "Each step can only start inside the previous callback: the pyramid grows.")]),
 O(58, "Promise state visualizer", ["lesson-078"],
   "Create promises that fulfil, reject or stay pending and watch their state and value change over time.",
   "A promise is always in one of three states: pending, fulfilled with a value, or rejected with a reason. It settles once and never changes again. then runs when it fulfils, catch when it rejects, and finally either way. The handlers always run asynchronously, after the current code.",
   ["Run States and note the order of the printed lines.", "In Settles once, call resolve twice. Which value wins?", "In finally, make the promise reject and check what finally receives."],
   ("A promise calls resolve(1) and then reject(new Error()). What is its state?", ["Rejected", "Fulfilled with 1", "Pending", "Both"], 1, "The first settlement wins; later calls are ignored."),
   projects=("project-34",),
   programs=[
    lab("States", P, """
const track = (name, p) => p.then((v) => console.log(name + ": fulfilled with " + v), (e) => console.log(name + ": rejected with " + e.message));
track("fast", new Promise((resolve) => setTimeout(() => resolve("data"), 20)));
track("failing", new Promise((_, reject) => setTimeout(() => reject(new Error("timeout")), 40)));
track("instant", Promise.resolve(42));
console.log("all three are pending right now");
""", "Handlers run when each promise settles, in settlement order."),
    lab("Settles once", P, """
const p = new Promise((resolve, reject) => {
  resolve("first");
  resolve("second");
  reject(new Error("too late"));
});
p.then((v) => console.log("value:", v));
""", "Only the first resolve or reject counts."),
    lab("finally", P, """
Promise.resolve("ok")
  .finally(() => console.log("finally runs (no value given)"))
  .then((v) => console.log("then still receives:", v));
""", "finally is for cleanup; it passes the result through unchanged.")]),
 O(59, "Promise chaining laboratory", ["lesson-078"],
   "Build promise chains step by step and see how values, returned promises and errors flow from one then to the next.",
   "Each then returns a new promise. Whatever its callback returns becomes the next value; if it returns a promise, the chain waits for it. A thrown error or rejected promise skips the following then callbacks until a catch handles it, and after catch the chain continues normally.",
   ["Run Passing values and change one return value.", "In Skipping to catch, move the throw to the first step.", "In Forgotten return, add the missing return and compare."],
   ("`Promise.resolve(2).then((n) => n * 3).then((n) => n + 1)` resolves to?", ["6", "7", "9", "undefined"], 1, "2 × 3 = 6, then 6 + 1 = 7."),
   projects=("project-34",),
   programs=[
    lab("Passing values", P, """
Promise.resolve(2)
  .then((n) => { console.log("step 1 got", n); return n * 3; })
  .then((n) => { console.log("step 2 got", n); return new Promise((r) => setTimeout(() => r(n + 1), 30)); })
  .then((n) => console.log("step 3 got", n, "(waited for the returned promise)"));
""", "Returning a promise makes the next step wait for it."),
    lab("Skipping to catch", P, """
Promise.resolve("order")
  .then((v) => { console.log("validate", v); throw new Error("Out of stock"); })
  .then(() => console.log("charge card (skipped)"))
  .catch((e) => { console.log("caught:", e.message); return "fallback"; })
  .then((v) => console.log("continues with", v));
""", "Errors jump to the nearest catch; the chain then carries on."),
    lab("Forgotten return", P, """
const load = () => new Promise((r) => setTimeout(() => r("user data"), 30));
Promise.resolve()
  .then(() => { load(); })
  .then((v) => console.log("without return:", v));
Promise.resolve()
  .then(() => load())
  .then((v) => console.log("with return:", v));
""", "Without return, the next step gets undefined immediately.")]),
 O(60, "Async/await execution explorer", ["lesson-079"],
   "Step through async functions and see where each await pauses the function and what the caller does in the meantime.",
   "An async function always returns a promise. await pauses only that function until the promise settles, while the rest of the program continues. Use try/catch around await for errors. Awaiting in a loop runs steps one after another; Promise.all runs independent work at the same time.",
   ["Run Pausing and find where the caller continues.", "In Sequential vs parallel, compare the two timings.", "In try/catch, make the second request fail instead."],
   ("What does an async function return?", ["Its value directly", "A promise", "undefined", "A callback"], 1, "Even return 5 becomes a promise fulfilled with 5."),
   projects=("project-31",),
   programs=[
    lab("Pausing", P, """
async function brew() {
  console.log("2 brew: start");
  await new Promise((r) => setTimeout(r, 30));
  console.log("4 brew: after await");
  return "coffee";
}
console.log("1 before call");
const p = brew();
console.log("3 caller continues; p is a", p.constructor.name);
p.then((v) => console.log("5 result:", v));
""", "The caller keeps going while brew is paused."),
    lab("Sequential vs parallel", P, """
const wait = (ms, v) => new Promise((r) => setTimeout(() => r(v), ms));
let t = performance.now();
await wait(60, "a"); await wait(60, "b");
console.log("sequential about", Math.round((performance.now() - t) / 60) * 60, "ms");
t = performance.now();
await Promise.all([wait(60, "a"), wait(60, "b")]);
console.log("parallel about", Math.round((performance.now() - t) / 60) * 60, "ms");
""", "Independent work is faster with Promise.all."),
    lab("try/catch", P, """
async function load(id) {
  const res = await fetch("https://api.example.com/products/" + id);
  if (!res.ok) throw new Error("Product " + id + ": HTTP " + res.status);
  return (await res.json()).name;
}
for (const id of [1, 99]) {
  try { console.log(await load(id)); }
  catch (e) { console.log("caught:", e.message); }
}
""", "await plus try/catch reads like ordinary error handling.")]),
 O(61, "Event loop laboratory", ["lesson-080"],
   "Mix synchronous code, microtasks, timers and rendering, then compare your predicted order with the real one.",
   "The event loop runs one task at a time. After each task it empties the microtask queue (promise callbacks, queueMicrotask) before taking the next task (timers, events) and before rendering. Long synchronous work blocks everything, including clicks and drawing.",
   ["Predict the order in Classic order, then run it.", "In Blocking, increase the loop size and watch the timer delay grow.", "In Chunking, compare how often the page could respond."],
   ("Which runs first: a resolved promise's then or a setTimeout(…, 0)?", ["setTimeout", "The promise callback", "Random", "Neither"], 1, "Microtasks run before the next task."),
   projects=("project-35",),
   programs=[
    lab("Classic order", P, """
console.log("1 script");
setTimeout(() => console.log("5 timer (task)"), 0);
Promise.resolve().then(() => console.log("3 promise (microtask)"));
queueMicrotask(() => console.log("4 queueMicrotask"));
console.log("2 script end");
""", "Script, then all microtasks, then the timer."),
    lab("Blocking", P, """
const start = performance.now();
setTimeout(() => console.log("timer wanted 0 ms, ran after", Math.round(performance.now() - start) >= 100 ? "100+ ms" : "under 100 ms"), 0);
while (performance.now() - start < 120) { /* busy for 120 ms */ }
console.log("busy loop finished");
""", "A busy main thread delays every task."),
    lab("Chunking", P, """
let processed = 0, breaks = 0;
async function work() {
  for (let i = 0; i < 5; i++) {
    for (let j = 0; j < 1000; j++) processed++;
    breaks++;
    await new Promise((r) => setTimeout(r, 0));
  }
  console.log(processed + " items in " + breaks + " chunks; the page could respond between chunks");
}
work();
""", "Yielding with a timer lets clicks and rendering happen between chunks.")]),
 O(62, "Microtask and task queue explorer", ["lesson-080"],
   "See the microtask queue and the task queue separately, and how microtasks added by microtasks still run before the next task.",
   "Microtasks include promise reactions, await continuations and queueMicrotask. The engine drains the whole microtask queue, even new microtasks added during draining, before the next task. Tasks include timers, messages and events. An endless chain of microtasks can starve the page just like a long loop.",
   ["Run Nested microtasks and count how many run before the timer.", "In await steps, add another await and predict the new order.", "In Two timers, add a promise inside the first timer."],
   ("A microtask schedules another microtask. When does the second one run?", ["After the next timer", "Before the next task", "Never", "After rendering"], 1, "The microtask queue is drained completely."),
   projects=("project-35",),
   programs=[
    lab("Nested microtasks", P, """
setTimeout(() => console.log("task: timer"), 0);
Promise.resolve().then(() => {
  console.log("micro 1");
  Promise.resolve().then(() => console.log("micro 2 (added by micro 1)"));
});
""", "New microtasks still run before the timer."),
    lab("await steps", P, """
async function f() { console.log("f start"); await null; console.log("f after await"); }
f();
Promise.resolve().then(() => console.log("other microtask"));
console.log("sync end");
""", "Code after await continues as a microtask."),
    lab("Two timers", P, """
setTimeout(() => {
  console.log("timer 1");
  Promise.resolve().then(() => console.log("microtask from timer 1"));
}, 0);
setTimeout(() => console.log("timer 2"), 0);
""", "Microtasks run between tasks.")]),
 O(63, "Promise combinator explorer", ["lesson-078", "lesson-079"],
   "Run Promise.all, allSettled, race and any on the same set of fast, slow and failing promises and compare the results.",
   "Promise.all waits for every promise and rejects on the first failure. allSettled always waits for all and reports each outcome. race settles with whichever finishes first, success or failure. any fulfils with the first success and rejects only if all fail (with an AggregateError).",
   ["Run all four combinators and match each result to the rules.", "Make the failing promise succeed and rerun.", "Make every promise fail and check what any reports."],
   ("Which combinator never rejects?", ["all", "race", "allSettled", "any"], 2, "allSettled reports every outcome instead of rejecting."),
   projects=("project-34",),
   programs=[
    lab("Compare combinators", P, """
const make = () => [
  new Promise((r) => setTimeout(() => r("fast"), 20)),
  new Promise((_, x) => setTimeout(() => x(new Error("failed")), 40)),
  new Promise((r) => setTimeout(() => r("slow"), 60))
];
const show = (name, p) => p.then((v) => console.log(name + " ->", JSON.stringify(v)), (e) => console.log(name + " -> rejected:", e.message));
await show("all", Promise.all(make()));
await show("allSettled", Promise.allSettled(make()).then((r) => r.map((x) => x.status)));
await show("race", Promise.race(make()));
await show("any", Promise.any(make()));
""", "Same inputs, four different questions."),
    lab("Timeout with race", P, """
const timeout = (ms) => new Promise((_, x) => setTimeout(() => x(new Error("Timed out after " + ms + " ms")), ms));
const slow = fetch("https://api.example.com/slow?ms=300").then(() => "loaded");
try { console.log(await Promise.race([slow, timeout(100)])); }
catch (e) { console.log(e.message); }
""", "race is the classic way to add a timeout.")]),
 O(64, "Fetch request inspector", ["lesson-082", "lesson-083", "lesson-084"],
   "Build fetch requests to the practice API with different methods, query parameters, headers and bodies, and see exactly what the server received.",
   "fetch(url, options) sends a request. The options set the method, headers and body; query parameters belong in the URL, best built with URL and URLSearchParams. The practice API's /echo endpoint sends back what it received, which makes the request visible.",
   ["Run Echo a request and change a header.", "In Query parameters, add maxPrice=10 and compare the results.", "In POST JSON, remove the Content-Type header and read the error."],
   ("Where should a search term go in a GET request?", ["The body", "A query parameter in the URL", "A cookie", "The method"], 1, "GET requests carry their inputs in the URL."),
   projects=("project-32",),
   programs=[
    lab("Echo a request", P, """
const res = await fetch("https://api.example.com/echo?view=compact", {
  method: "PUT",
  headers: { "Content-Type": "application/json", "X-Client": "academy" },
  body: JSON.stringify({ title: "Hello" })
});
const seen = await res.json();
console.log(seen.method, seen.path, JSON.stringify(seen.query));
console.log("headers:", seen.headers["x-client"], seen.headers["content-type"]);
console.log("body:", seen.body);
""", "The echo endpoint reflects your request back."),
    lab("Query parameters", P, """
const url = new URL("https://api.example.com/products");
url.searchParams.set("category", "office");
url.searchParams.set("sort", "price");
console.log(url.href);
const list = await (await fetch(url)).json();
console.log(list.map((p) => p.name + " $" + p.price).join(", "));
""", "URLSearchParams handles encoding for you."),
    lab("POST JSON", P, """
for (const headers of [{ "Content-Type": "application/json" }, {}]) {
  const res = await fetch("https://api.example.com/orders", { method: "POST", headers, body: JSON.stringify({ items: [{ id: 2, qty: 2 }] }) });
  const body = await res.json();
  console.log(res.status, body.error || ("order " + body.id + " total " + body.total));
}
""", "Without the header, the server cannot tell the body is JSON.")]),
 O(65, "HTTP response explorer", ["lesson-081"],
   "Request different endpoints and inspect each response's status, status text, ok flag, headers and body.",
   "Every response has a status code: 2xx success, 3xx redirect, 4xx client error, 5xx server error. res.ok is true for 200–299. fetch only rejects when no response arrives at all, so a 404 or 500 must be checked with res.ok. Headers describe the body, such as Content-Type.",
   ["Run Status codes and find the first response with ok false.", "In Headers, read X-Total-Count and explain what it tells a client.", "In Body types, compare json() and text()."],
   ("fetch receives a 500 response. What happens?", ["fetch rejects", "It resolves with ok false", "It retries", "It returns null"], 1, "Only network failures reject."),
   projects=("project-32",),
   programs=[
    lab("Status codes", P, """
for (const path of ["/products/1", "/orders", "/products/99", "/status/500", "/text"]) {
  const res = await fetch("https://api.example.com" + path);
  console.log(path.padEnd(14), res.status, res.statusText.padEnd(22), "ok:", res.ok);
}
""", "Read status and ok before using the body."),
    lab("Headers", P, """
const res = await fetch("https://api.example.com/products?limit=2&page=1");
console.log("content-type:", res.headers.get("content-type"));
console.log("x-total-count:", res.headers.get("x-total-count"));
console.log("items on this page:", (await res.json()).length);
""", "Headers carry information about the response."),
    lab("Body types", P, """
const a = await fetch("https://api.example.com/text");
console.log("text():", await a.text());
const b = await fetch("https://api.example.com/users/1");
console.log("json():", (await b.json()).name);
try { await b.json(); } catch (e) { console.log("reading twice:", e.name); }
""", "A body can be read once, as text or JSON.")]),
 O(66, "JSON response validator", ["lesson-082"],
   "Check API responses before using them: invalid JSON, error bodies, missing fields and wrong types.",
   "Never assume a response has the shape you expect. Check res.ok, read the body safely (invalid JSON throws a SyntaxError), and validate required fields and types before rendering. Clear validation messages turn mysterious undefined errors into fixable reports.",
   ["Run Validate products and break one field in the sample.", "In Invalid JSON, compare the parse error with an HTTP error.", "Write a rule that requires price to be positive."],
   ("res.json() is called on a body that is not valid JSON. What happens?", ["It returns null", "It rejects with a SyntaxError", "It returns the text", "fetch rejects"], 1, "Parsing fails, so the promise rejects."),
   projects=("project-32",),
   programs=[
    lab("Validate products", P, """
const rules = { id: "number", name: "string", price: "number" };
function validate(item) {
  return Object.entries(rules).filter(([k, type]) => typeof item[k] !== type).map(([k, type]) => k + " should be a " + type);
}
const good = await (await fetch("https://api.example.com/products/1")).json();
const bad = { id: "7", name: "Mystery", price: null };
console.log("product 1:", validate(good).length ? validate(good) : "valid");
console.log("bad item:", validate(bad));
""", "A small schema catches surprises early."),
    lab("Invalid JSON", P, """
async function getJSON(path) {
  const res = await fetch("https://api.example.com" + path);
  const text = await res.text();
  let data;
  try { data = JSON.parse(text); } catch { throw new Error(path + ": response is not valid JSON"); }
  if (!res.ok) throw new Error(path + ": HTTP " + res.status + " " + (data.error || ""));
  return data;
}
for (const p of ["/broken-json", "/products/42", "/users/2"]) {
  try { console.log("ok:", (await getJSON(p)).name); } catch (e) { console.log(e.message); }
}
""", "Separate parse errors from HTTP errors.")]),
 O(67, "Network failure simulator", ["lesson-085"],
   "Trigger network errors, server errors, slow responses and invalid bodies, and see how a careful client reports each one.",
   "Requests fail in different ways: no connection (fetch rejects with TypeError), server errors (5xx), client errors (4xx), slow servers and broken bodies. Each needs a different message and a different decision about retrying. Classify failures first, then decide.",
   ["Run Failure types and match each line to a kind of failure.", "In User messages, change the wording for a 503.", "Add a timeout case using AbortSignal.timeout(100) against /slow."],
   ("Which failure makes fetch reject?", ["404", "500", "No network connection", "Invalid JSON"], 2, "Everything else is a response."),
   projects=("project-34",),
   programs=[
    lab("Failure types", P, """
async function classify(path, opts) {
  try {
    const res = await fetch("https://api.example.com" + path, opts);
    if (res.status >= 500) return "server error " + res.status + " (temporary, may retry)";
    if (!res.ok) return "client error " + res.status + " (fix the request)";
    await res.json();
    return "success";
  } catch (e) {
    if (e.name === "AbortError" || e.name === "TimeoutError") return "timed out";
    if (e.name === "SyntaxError") return "invalid response body";
    return "network error: " + e.message;
  }
}
for (const p of ["/users/1", "/network-error", "/status/503", "/products/99", "/broken-json"]) console.log(p.padEnd(15), classify.name && await classify(p));
console.log("/slow?ms=800".padEnd(15), await classify("/slow?ms=800", { signal: AbortSignal.timeout(100) }));
""", "Different failures need different handling."),
    lab("User messages", P, """
const messages = { network: "You seem to be offline. Check your connection.", 503: "The service is busy. Trying again shortly.", 404: "We couldn't find that item." };
async function friendly(path) {
  try { const r = await fetch("https://api.example.com" + path); return r.ok ? "Loaded." : messages[r.status] || "Something went wrong (" + r.status + ")."; }
  catch { return messages.network; }
}
for (const p of ["/network-error", "/status/503", "/products/77", "/status/418"]) console.log(await friendly(p));
""", "Tell users what happened and what to do.")]),
 O(68, "Request cancellation laboratory", ["lesson-085"],
   "Cancel requests with AbortController, add timeouts, and see how cancelled requests are reported.",
   "An AbortController's signal can be passed to fetch. Calling abort() rejects the request with an AbortError, which you usually ignore rather than show as a failure. AbortSignal.timeout(ms) cancels automatically. Cancelling outdated searches prevents stale results.",
   ["Run Abort a slow request and change when abort is called.", "In Timeout, give the request enough time to finish.", "In Latest search wins, add a fourth search."],
   ("What does fetch do when its signal is aborted?", ["Resolves with null", "Rejects with an AbortError", "Keeps going", "Retries"], 1, "Catch it and check e.name === \"AbortError\"."),
   projects=("project-35",),
   programs=[
    lab("Abort a slow request", P, """
const controller = new AbortController();
const request = fetch("https://api.example.com/slow?ms=500", { signal: controller.signal });
setTimeout(() => controller.abort(), 50);
try { await request; console.log("finished"); }
catch (e) { console.log("cancelled:", e.name); }
""", "abort() rejects the pending request."),
    lab("Timeout", P, """
for (const ms of [50, 300]) {
  try {
    const res = await fetch("https://api.example.com/slow?ms=" + ms, { signal: AbortSignal.timeout(150) });
    console.log(ms + " ms server:", (await res.json()).waited !== undefined ? "loaded" : "loaded");
  } catch (e) { console.log(ms + " ms server:", e.name); }
}
""", "AbortSignal.timeout cancels automatically."),
    lab("Latest search wins", P, """
let controller;
async function search(term, delay) {
  controller?.abort();
  controller = new AbortController();
  try {
    const res = await fetch("https://api.example.com/products?q=" + term + "&delay=" + delay, { signal: controller.signal });
    console.log("showing results for", term, "->", (await res.json()).map((p) => p.name).join(", "));
  } catch (e) { console.log("dropped", term, "(" + e.name + ")"); }
}
await Promise.all([search("l", 150), search("la", 100), search("lamp", 20)]);
""", "Only the newest search reaches the screen.")]),
 O(69, "Retry and backoff explorer", ["lesson-085"],
   "Retry a flaky endpoint with different attempt limits and delays and see which failures are worth retrying.",
   "Retry only temporary failures: network errors, 408, 429 and 5xx. Wait longer between attempts (exponential backoff, often with random jitter) so a struggling server can recover, respect a Retry-After header, and stop after a limit. Never retry 4xx errors such as 404 or 422, and be careful retrying non-idempotent POSTs.",
   ["Run Backoff and change fails=2 to fails=4.", "Lower the attempt limit to 2 and read the final error.", "Point the retry at /products/99 and check that it stops at once."],
   ("Which response should be retried?", ["404 Not Found", "422 Unprocessable", "503 Service Unavailable", "401 Unauthorized"], 2, "503 is temporary; the others need a different request."),
   projects=("project-34",),
   programs=[
    lab("Backoff", P, """
const retryable = (status) => status === 408 || status === 429 || status >= 500;
async function getWithRetry(url, { attempts = 4, base = 20 } = {}) {
  for (let i = 1; i <= attempts; i++) {
    const res = await fetch(url);
    if (res.ok) return "attempt " + i + ": ok";
    if (!retryable(res.status) || i === attempts) return "attempt " + i + ": giving up with " + res.status;
    const wait = base * 2 ** (i - 1);
    console.log("attempt " + i + ": " + res.status + ", waiting " + wait + " ms");
    await new Promise((r) => setTimeout(r, wait));
  }
}
console.log(await getWithRetry("https://api.example.com/flaky?key=lab&fails=2"));
console.log(await getWithRetry("https://api.example.com/products/99"));
""", "Wait longer after each failure; stop on permanent errors.")]),
 O(70, "Prototype chain visualizer", ["lesson-086"],
   "Build objects with Object.create and classes and print each object's prototype chain and where a property is found.",
   "When a property is missing on an object, JavaScript looks at its prototype, then that object's prototype, up to Object.prototype and finally null. Writes always create own properties. Object.getPrototypeOf walks the chain and Object.hasOwn tells own properties from inherited ones.",
   ["Run Show the chain and add a fourth level.", "In Where is it found?, look up toString and explain the answer.", "In Classes, compare the chain of an instance with a plain object."],
   ("Where is `[].map` defined?", ["On the array", "On Array.prototype", "On Object.prototype", "On window"], 1, "Arrays inherit map from Array.prototype."),
   projects=("project-39",),
   programs=[
    lab("Show the chain", P, """
const animal = { kind: "animal", describe() { return "I am a " + this.kind; } };
const dog = Object.create(animal); dog.kind = "dog";
const puppy = Object.create(dog); puppy.age = 1;
const names = new Map([[animal, "animal"], [dog, "dog"], [puppy, "puppy"], [Object.prototype, "Object.prototype"]]);
const chain = [];
for (let o = puppy; o; o = Object.getPrototypeOf(o)) chain.push(names.get(o));
console.log(chain.join(" -> ") + " -> null");
console.log(puppy.describe());
""", "Lookups walk this chain from left to right."),
    lab("Where is it found?", P, """
const base = { a: 1, shared: "base" };
const child = Object.create(base); child.b = 2; child.shared = "child";
function owner(obj, key) {
  let depth = 0;
  for (let o = obj; o; o = Object.getPrototypeOf(o), depth++) if (Object.hasOwn(o, key)) return key + " found " + depth + " step(s) up";
  return key + " not found";
}
for (const key of ["b", "a", "shared", "toString", "missing"]) console.log(owner(child, key));
""", "Shadowed properties are found on the closer object."),
    lab("Classes", P, """
class Shape { area() { return 0; } }
class Square extends Shape { constructor(s) { super(); this.s = s; } area() { return this.s ** 2; } }
const sq = new Square(3);
console.log(Object.getPrototypeOf(sq) === Square.prototype, Object.getPrototypeOf(Square.prototype) === Shape.prototype);
console.log(Object.keys(sq), Object.getOwnPropertyNames(Square.prototype));
""", "Classes build the same prototype chain.")]),
 O(71, "Class instance explorer", ["lesson-087", "lesson-088"],
   "Create class instances and see which data lives on the instance, which methods live on the prototype, and what private fields hide.",
   "A class's constructor sets per-instance data; methods are stored once on the prototype and shared. Static members live on the class itself. Private #fields exist on each instance but are invisible to outside code, Object.keys and JSON.",
   ["Run Instances and prototypes and add a method.", "In Private fields, try to read the field from outside (and read the error).", "In Static members, call the static method on an instance."],
   ("Where does a class method live?", ["On every instance", "On the class prototype", "On the global object", "Nowhere"], 1, "All instances share it through the prototype."),
   projects=("project-39",),
   programs=[
    lab("Instances and prototypes", P, """
class Counter { constructor(name) { this.name = name; this.count = 0; } inc() { this.count++; return this; } }
const a = new Counter("a").inc().inc(), b = new Counter("b");
console.log("a own keys:", Object.keys(a), "count:", a.count);
console.log("b count:", b.count);
console.log("shared method:", a.inc === b.inc, Object.hasOwn(a, "inc"));
""", "Data per instance, methods shared."),
    lab("Private fields", P, """
class Account {
  #balance = 0;
  deposit(n) { if (n <= 0) throw new RangeError("positive amounts only"); this.#balance += n; }
  get balance() { return this.#balance; }
}
const acc = new Account();
acc.deposit(25);
console.log("balance:", acc.balance, "| keys:", Object.keys(acc), "| JSON:", JSON.stringify(acc));
try { acc.deposit(-5); } catch (e) { console.log(e.name + ": " + e.message); }
""", "Private state can only change through the class's methods."),
    lab("Static members", P, """
class Temperature {
  static fromF(f) { return new Temperature(Math.round((f - 32) * 5 / 9)); }
  constructor(c) { this.c = c; }
}
console.log(Temperature.fromF(212).c, typeof Temperature.fromF, typeof new Temperature(1).fromF);
""", "Static methods belong to the class, not instances.")]),
 O(72, "Composition laboratory", ["lesson-089", "lesson-094", "lesson-095"],
   "Assemble objects from small behaviours and swap collaborators, then compare with an inheritance tree.",
   "Composition builds objects from parts they have or abilities they can use, instead of inheriting everything from a parent. Collaborators passed in from outside (dependency injection) can be replaced, for example with a fake in tests. Small parts are easier to reuse and to change than deep class hierarchies.",
   ["Run Abilities and give the robot a new ability.", "In Swap a collaborator, write a logger that counts messages.", "In Inheritance trouble, add a Penguin to both versions."],
   ("A Car uses an Engine. Which relationship is that?", ["is-a (inheritance)", "has-a (composition)", "Neither", "Both"], 1, "A car has an engine; it is not one."),
   projects=("project-39",),
   programs=[
    lab("Abilities", P, """
const walker = (self) => ({ walk: () => self.name + " walks" });
const talker = (self) => ({ talk: () => self.name + " says hi" });
const flyer = (self) => ({ fly: () => self.name + " flies" });
const make = (name, ...abilities) => abilities.reduce((obj, a) => Object.assign(obj, a(obj)), { name });
const robot = make("Robo", walker, talker);
const drone = make("Zip", flyer);
console.log(robot.walk(), "|", robot.talk(), "|", typeof robot.fly);
console.log(drone.fly(), "|", typeof drone.walk);
""", "Each object gets only the abilities it needs."),
    lab("Swap a collaborator", P, """
class Checkout { constructor(logger) { this.logger = logger; } pay(n) { this.logger.log("paid " + n); return n; } }
const consoleLogger = { log: (m) => console.log("[console] " + m) };
const memory = { lines: [], log(m) { this.lines.push(m); } };
new Checkout(consoleLogger).pay(10);
new Checkout(memory).pay(20);
console.log("memory logger kept:", memory.lines);
""", "The checkout never knows which logger it has."),
    lab("Inheritance trouble", P, """
class Bird { fly() { return "flies"; } }
class Penguin extends Bird { fly() { throw new Error("Penguins cannot fly"); } }
try { new Penguin().fly(); } catch (e) { console.log("inheritance:", e.message); }
const canSwim = { swim: () => "swims" };
const penguin = Object.assign({ name: "Pip" }, canSwim);
console.log("composition:", penguin.name, penguin.swim(), typeof penguin.fly);
""", "Composition avoids inheriting abilities that do not fit.")]),
 O(73, "Iterator visualizer", ["lesson-090"],
   "Call next() on iterators one step at a time and see the { value, done } results that for...of and spread use behind the scenes.",
   "An iterable has a Symbol.iterator method that returns an iterator; an iterator has next(), which returns { value, done }. for...of, spread, destructuring and Array.from all use this protocol. Adding Symbol.iterator to your own objects makes them work with all of these.",
   ["Run Step by step and add another next() call.", "In Custom iterable, change the range and spread it.", "In One-shot iterators, explain why the second loop prints nothing."],
   ("What does next() return when an iterator is finished?", ["null", "{ value: undefined, done: true }", "It throws", "false"], 1, "done: true tells loops to stop."),
   projects=("project-33",),
   programs=[
    lab("Step by step", P, """
const it = ["red", "green"][Symbol.iterator]();
console.log(JSON.stringify(it.next()));
console.log(JSON.stringify(it.next()));
console.log(JSON.stringify(it.next()));
const map = new Map([["a", 1]]);
console.log(JSON.stringify(map.entries().next()));
""", "Every iterable hands out values through next()."),
    lab("Custom iterable", P, """
const range = { from: 3, to: 6, [Symbol.iterator]() { let n = this.from, to = this.to; return { next: () => n <= to ? { value: n++, done: false } : { value: undefined, done: true } }; } };
console.log([...range]);
for (const n of range) if (n % 2 === 0) console.log("even:", n);
const [first, second] = range;
console.log(first, second);
""", "One method makes the object work everywhere."),
    lab("One-shot iterators", P, """
const it = [1, 2, 3].values();
console.log("first pass:", [...it]);
console.log("second pass:", [...it]);
const arr = [1, 2, 3];
console.log("arrays restart:", [...arr], [...arr]);
""", "An iterator is used up; an iterable makes fresh ones.")]),
 O(74, "Generator execution explorer", ["lesson-090"],
   "Step through a generator with next() and watch it pause at each yield, resume, and finish.",
   "A generator function (function*) does not run when called; it returns a generator object. Each next() runs it until the next yield, which hands out a value and pauses. return ends it. Generators make lazy and infinite sequences easy, and yield* delegates to another iterable.",
   ["Run Pausing and count how many next() calls are needed.", "In Lazy pipeline, change take(5) to take(2) and count the reads.", "In yield*, add another level to the tree."],
   ("When does a generator function's body start running?", ["When it is called", "On the first next()", "On import", "Never"], 1, "Calling it only creates the generator object."),
   projects=("project-33",),
   programs=[
    lab("Pausing", P, """
function* steps() {
  console.log("  (running until the first yield)");
  yield "boil water";
  console.log("  (resumed)");
  yield "add tea";
  return "done";
}
const g = steps();
console.log("created; nothing ran yet");
console.log(JSON.stringify(g.next()));
console.log(JSON.stringify(g.next()));
console.log(JSON.stringify(g.next()));
""", "Each next() resumes the generator where it paused."),
    lab("Lazy pipeline", P, """
let reads = 0;
function* naturals() { for (let n = 1; ; n++) { reads++; yield n; } }
function* filter(it, fn) { for (const x of it) if (fn(x)) yield x; }
function* take(it, k) { if (k <= 0) return; for (const x of it) { yield x; if (--k === 0) return; } }
console.log([...take(filter(naturals(), (n) => n % 3 === 0), 5)]);
console.log("numbers read:", reads);
""", "Only the values that are needed are computed."),
    lab("yield*", P, """
const tree = { name: "src", kids: [{ name: "app.js", kids: [] }, { name: "ui", kids: [{ name: "button.js", kids: [] }] }] };
function* walk(node, depth = 0) { yield "  ".repeat(depth) + node.name; for (const k of node.kids) yield* walk(k, depth + 1); }
for (const line of walk(tree)) console.log(line);
""", "yield* hands over to a nested generator.")]),
 O(75, "Module dependency graph", ["lesson-091", "lesson-092", "lesson-093"],
   "Load small modules that import each other and see the evaluation order, shared module state and how to find cycles in an import graph.",
   "Each module is evaluated once, after the modules it imports. Importers share the same instance, and imports are live, read-only bindings. A clear graph has dependencies pointing one way (UI to logic, never back) and no cycles; tools sort the graph to decide load order.",
   ["Run Evaluation order and add a third module.", "In Shared instance, import the store a third time.", "In Load order, add a cycle and read the error."],
   ("Two modules import store.js and each adds an item. How many items does the store hold?", ["1", "2", "0", "It depends on the browser"], 1, "There is one shared module instance."),
   projects=("project-39",),
   programs=[
    lab("Evaluation order", P, """
const mod = (code) => "data:text/javascript," + encodeURIComponent(code + "\\n// " + Math.random());
globalThis.__order = [];
const a = mod("globalThis.__order.push('a evaluated'); export const a = 1;");
const b = mod(`import { a } from "${a}"; globalThis.__order.push("b evaluated (imports a)"); export const b = a + 1;`);
const main = await import(mod(`import { b } from "${b}"; globalThis.__order.push("main evaluated (imports b)"); export const result = b * 10;`));
console.log(globalThis.__order.join(" -> "));
console.log("result:", main.result);
""", "Dependencies are evaluated before the modules that import them."),
    lab("Shared instance", P, """
const mod = (code) => "data:text/javascript," + encodeURIComponent(code + "\\n// " + Math.random());
const store = mod("const items = []; export const add = (x) => items.push(x); export const size = () => items.length;");
const first = await import(store), second = await import(store);
first.add("lamp"); second.add("pen");
console.log("same instance:", first === second, "| size:", first.size());
""", "A module is a natural singleton."),
    lab("Load order", P, """
function loadOrder(graph) {
  const done = new Set(), visiting = new Set(), order = [];
  const visit = (f, path) => {
    if (done.has(f)) return;
    if (visiting.has(f)) throw new Error("Circular import: " + [...path.slice(path.indexOf(f)), f].join(" -> "));
    visiting.add(f); (graph[f] || []).forEach((d) => visit(d, [...path, f])); visiting.delete(f); done.add(f); order.push(f);
  };
  Object.keys(graph).forEach((f) => visit(f, []));
  return order;
}
console.log(loadOrder({ "main.js": ["ui.js", "api.js"], "ui.js": ["logic.js"], "api.js": [], "logic.js": [] }).join(", "));
try { loadOrder({ "a.js": ["b.js"], "b.js": ["a.js"] }); } catch (e) { console.log(e.message); }
""", "A topological sort gives a safe order and finds cycles.")]),
 O(76, "Canvas coordinate explorer", ["lesson-096"],
   "Click on a canvas and compare page, element and canvas coordinates, with and without CSS scaling.",
   "Canvas coordinates start at the top-left and y grows downwards. Mouse events report positions relative to the viewport (clientX, clientY). Subtract the canvas's bounding rectangle and border, then scale by canvas.width / clientWidth when CSS resizes the canvas, to get drawing coordinates.",
   ["Run Coordinates and click around the canvas in the preview.", "In Scaled canvas, compare the raw and corrected positions.", "In Grid, change the spacing and click again."],
   ("A canvas is 200 pixels wide but displayed at 400 CSS pixels. A click is 100 CSS pixels from its left edge. What is the canvas x?", ["100", "50", "200", "400"], 1, "Scale by 200 / 400."),
   projects=("project-36",),
   programs=[
    lab("Coordinates", CAN, """
const canvas = document.querySelector("#c"), ctx = canvas.getContext("2d");
ctx.fillStyle = "#e0f2fe"; ctx.fillRect(0, 0, canvas.width, canvas.height);
ctx.fillStyle = "#0f172a"; ctx.font = "12px sans-serif"; ctx.fillText("(0, 0) is here", 4, 14);
canvas.addEventListener("click", (e) => {
  const r = canvas.getBoundingClientRect();
  const x = Math.round((e.clientX - r.left - canvas.clientLeft) * canvas.width / canvas.clientWidth);
  const y = Math.round((e.clientY - r.top - canvas.clientTop) * canvas.height / canvas.clientHeight);
  ctx.fillStyle = "#dc2626"; ctx.beginPath(); ctx.arc(x, y, 4, 0, Math.PI * 2); ctx.fill();
  document.querySelector("#out").textContent = "client (" + Math.round(e.clientX) + ", " + Math.round(e.clientY) + ") -> canvas (" + x + ", " + y + ")";
});
console.log("Click the canvas in the preview.");
""", "Click to plot points; the text shows both coordinate systems."),
    lab("Scaled canvas", "<canvas id=\"c\" width=\"120\" height=\"60\" style=\"width:240px;height:120px;border:1px solid #94a3b8\"></canvas>\n<p id=\"out\"></p>", """
const canvas = document.querySelector("#c");
const r = canvas.getBoundingClientRect();
const clientX = r.left + canvas.clientLeft + 120, clientY = r.top + canvas.clientTop + 60;
console.log("drawing size:", canvas.width + "x" + canvas.height, "| shown at:", canvas.clientWidth + "x" + canvas.clientHeight);
console.log("raw offset:", Math.round(clientX - r.left - canvas.clientLeft), "-> corrected x:", Math.round((clientX - r.left - canvas.clientLeft) * canvas.width / canvas.clientWidth));
""", "CSS size and drawing size can differ."),
    lab("Grid", CAN, """
const canvas = document.querySelector("#c"), ctx = canvas.getContext("2d");
const step = 40;
ctx.strokeStyle = "#cbd5e1"; ctx.fillStyle = "#475569"; ctx.font = "10px sans-serif";
for (let x = 0; x <= canvas.width; x += step) { ctx.beginPath(); ctx.moveTo(x + 0.5, 0); ctx.lineTo(x + 0.5, canvas.height); ctx.stroke(); ctx.fillText(x, x + 2, 10); }
for (let y = step; y <= canvas.height; y += step) { ctx.beginPath(); ctx.moveTo(0, y + 0.5); ctx.lineTo(canvas.width, y + 0.5); ctx.stroke(); ctx.fillText(y, 2, y - 2); }
console.log("grid every " + step + " px; y grows downwards");
""", "A labelled grid makes coordinates visible.")]),
 O(77, "Animation frame visualizer", ["lesson-096", "lesson-100"],
   "Run requestAnimationFrame loops, measure frame times, and see how long tasks cause dropped frames.",
   "requestAnimationFrame runs your callback before the next repaint, usually about every 16.7 ms at 60 Hz. Move objects by elapsed time so speed is the same on every display. Any task longer than a frame delays drawing and makes animation stutter; split work up or move it to a worker.",
   ["Run Frame timing and read the average frame time.", "In Time-based movement, compare positions after the same time on different frame counts.", "In Dropped frames, change the busy time from 60 to 5 ms."],
   ("Why move animation by elapsed time instead of a fixed amount per frame?", ["It uses less memory", "Speed stays the same at any frame rate", "It is required", "It avoids clearRect"], 1, "High-refresh screens call you more often."),
   projects=("project-36",),
   programs=[
    lab("Frame timing", CAN, """
const times = [];
await new Promise((done) => { const f = (t) => { times.push(t); times.length < 31 ? requestAnimationFrame(f) : done(); }; requestAnimationFrame(f); });
const gaps = times.slice(1).map((t, i) => t - times[i]);
const avg = gaps.reduce((s, g) => s + g, 0) / gaps.length;
console.log("frames:", gaps.length, "| average gap:", avg.toFixed(1), "ms | about", Math.round(1000 / avg), "frames per second");
""", "Your display's refresh rate decides how often frames run."),
    lab("Time-based movement", CAN, """
const canvas = document.querySelector("#c"), ctx = canvas.getContext("2d");
const ball = { x: 10, speed: 100 };
let last = null;
await new Promise((done) => {
  const frame = (t) => {
    if (last !== null) ball.x += ball.speed * (t - last) / 1000;
    last = t;
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.beginPath(); ctx.arc(ball.x, 70, 10, 0, Math.PI * 2); ctx.fillStyle = "#f97316"; ctx.fill();
    ball.x < 200 ? requestAnimationFrame(frame) : done();
  };
  requestAnimationFrame(frame);
});
console.log("ball reached x =", Math.round(ball.x), "moving 100 px per second");
""", "Clear, update by elapsed time, draw."),
    lab("Dropped frames", CAN, """
const gaps = [];
let last = null, frames = 0;
await new Promise((done) => {
  const f = (t) => {
    if (last !== null) gaps.push(t - last);
    last = t;
    if (++frames === 5) { const s = performance.now(); while (performance.now() - s < 60) {} }
    frames < 15 ? requestAnimationFrame(f) : done();
  };
  requestAnimationFrame(f);
});
const longest = Math.max(...gaps);
console.log("longest gap between frames:", Math.round(longest) >= 50 ? "50+ ms (frames were dropped)" : Math.round(longest) + " ms");
""", "A 60 ms task blocks several frames.")]),
 O(78, "Web Worker communication explorer", ["lesson-097"],
   "Send messages to a worker and back, compare the main thread's responsiveness, and see copying versus transferring data.",
   "Workers run on another thread and communicate only through postMessage. Messages are copied with structured clone; ArrayBuffers can be transferred instead, which moves them without copying and empties the sender's copy. Workers have no DOM, so the page renders the results.",
   ["Run Round trip and change the number sent.", "In Main thread stays free, count the ticks during the work.", "In Copy or transfer, compare the byte lengths afterwards."],
   ("Can a worker change document.body?", ["Yes", "No: workers have no DOM", "Only with permission", "Only in Chrome"], 1, "Send results back and let the page update."),
   projects=("project-37",),
   programs=[
    lab("Round trip", P, """
const worker = new Worker(URL.createObjectURL(new Blob(["onmessage = (e) => postMessage(e.data.map((n) => n * n));"], { type: "text/javascript" })));
const result = await new Promise((resolve) => { worker.onmessage = (e) => resolve(e.data); worker.postMessage([1, 2, 3, 4]); });
console.log("squares from the worker:", result);
worker.terminate();
""", "postMessage out, message event back."),
    lab("Main thread stays free", P, """
const worker = new Worker(URL.createObjectURL(new Blob([`onmessage = () => { const s = performance.now(); while (performance.now() - s < 300) {} postMessage("done"); };`], { type: "text/javascript" })));
let ticks = 0;
const timer = setInterval(() => ticks++, 20);
await new Promise((resolve) => { worker.onmessage = resolve; worker.postMessage("go"); });
clearInterval(timer);
console.log("timer ticks while the worker was busy:", ticks > 5 ? "many (page stayed responsive)" : ticks);
worker.terminate();
""", "The page keeps running while the worker works."),
    lab("Copy or transfer", P, """
const worker = new Worker(URL.createObjectURL(new Blob(["onmessage = (e) => postMessage(e.data.byteLength);"], { type: "text/javascript" })));
const ask = (data, transfer) => new Promise((r) => { worker.onmessage = (e) => r(e.data); worker.postMessage(data, transfer || []); });
const a = new ArrayBuffer(1024), b = new ArrayBuffer(1024);
console.log("copied: worker saw", await ask(a), "bytes; page still has", a.byteLength);
console.log("transferred: worker saw", await ask(b, [b]), "bytes; page now has", b.byteLength);
worker.terminate();
""", "Transfer moves the memory instead of copying it.")]),
 O(79, "File processing laboratory", ["lesson-098"],
   "Inspect File and Blob objects, read them as text or bytes, slice them, and build downloadable results.",
   "A File is a Blob with a name. Read it with await file.text() or arrayBuffer(); slice reads only part. Check size and content before trusting it. new Blob([...]) creates data, and URL.createObjectURL makes a temporary link for downloads or previews, which should be revoked afterwards.",
   ["Run Inspect a file and pick your own file in the preview's input.", "In Identify by bytes, add the JPEG signature.", "In Build a download, change the CSV and click the link in the preview."],
   ("How many bytes is `new Blob([\"abc\"])`?", ["1", "3", "6", "0"], 1, "One byte per ASCII character."),
   projects=("project-37",),
   programs=[
    lab("Inspect a file", "<input type=\"file\" id=\"f\">\n<p id=\"out\"></p>", """
async function describe(file) {
  const head = await file.slice(0, 40).text();
  return file.name + " | " + (file.type || "unknown type") + " | " + file.size + " bytes | starts with: " + JSON.stringify(head);
}
const input = document.querySelector("#f");
input.addEventListener("change", async () => { document.querySelector("#out").textContent = await describe(input.files[0]); });
console.log(await describe(new File(["city,temp\\nOslo,-3\\n"], "sample.csv", { type: "text/csv" })));
console.log("Choose a file in the preview to inspect it.");
""", "Your file never leaves the browser."),
    lab("Identify by bytes", P, """
const signatures = { "89504e47": "PNG", "25504446": "PDF", "47494638": "GIF" };
async function kind(blob) {
  const bytes = new Uint8Array(await blob.slice(0, 4).arrayBuffer());
  return signatures[Array.from(bytes, (b) => b.toString(16).padStart(2, "0")).join("")] || "unknown";
}
console.log(await kind(new Blob([new Uint8Array([0x89, 0x50, 0x4e, 0x47])])), await kind(new Blob(["%PDF-1.7"])), await kind(new File(["hi"], "x.png")));
""", "The first bytes reveal the real format."),
    lab("Build a download", "<a id=\"dl\">Download CSV</a>", """
const csv = "product,price\\nDesk lamp,24.99\\nNotebook,4.50\\n";
const url = URL.createObjectURL(new Blob([csv], { type: "text/csv" }));
const link = document.querySelector("#dl");
link.href = url; link.download = "products.csv";
console.log("link ready:", link.download, url.slice(0, 5));
""", "Click the link in the preview to save the file.")]),
 O(80, "Offline cache explorer", ["lesson-099"],
   "Switch a simulated network on and off and watch cache-first, network-first and stale-while-revalidate strategies answer requests.",
   "A service worker can answer requests from Cache Storage. Cache first is fast and works offline but can be stale; network first is fresh but slow offline; stale-while-revalidate answers from the cache and refreshes in the background. The sandboxed runner has no service workers, so this lab uses a stand-in cache with the same methods.",
   ["Run Strategies and read which source answered each request.", "In Versioned caches, add a v4 and rerun the cleanup.", "Change a strategy so errors are never cached."],
   ("Which strategy shows the cached copy immediately and updates it in the background?", ["Cache first", "Network first", "Stale-while-revalidate", "Network only"], 2, "Fast now, fresh next time."),
   projects=("project-38",),
   programs=[
    lab("Strategies", P, """
const store = new Map();
const cache = { match: async (u) => store.get(u), put: async (u, v) => { store.set(u, v); } };
let online = true;
const net = async (u) => { if (!online) throw new TypeError("offline"); return (await (await fetch(u)).json()).name; };
const strategies = {
  "cache first": async (u) => (await cache.match(u)) ? "cache: " + await cache.match(u) : (await cache.put(u, await net(u)), "network: " + await cache.match(u)),
  "network first": async (u) => { try { const v = await net(u); await cache.put(u, v); return "network: " + v; } catch { const v = await cache.match(u); return v ? "cache: " + v : "failed"; } }
};
const url = "https://api.example.com/products/5";
for (const state of [true, false]) {
  online = state;
  for (const [name, run] of Object.entries(strategies)) console.log((state ? "online " : "offline") + " | " + name.padEnd(13) + " | " + await run(url));
}
""", "Each strategy trades freshness against speed and resilience."),
    lab("Versioned caches", P, """
const keys = ["notes-v1", "notes-v2", "notes-v3", "fonts-v1"];
const CURRENT = "notes-v3";
const stale = keys.filter((k) => k.startsWith("notes-v") && k !== CURRENT);
console.log("activate step deletes:", stale.join(", "));
console.log("kept:", keys.filter((k) => !stale.includes(k)).join(", "));
""", "Clean up old versions when a new service worker activates.")])
]
