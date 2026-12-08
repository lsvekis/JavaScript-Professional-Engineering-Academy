"""Module 27 · Advanced Engineering Patterns (Lessons 131–135)."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR

PAT_NOTE = "Patterns are named, reusable answers to problems that keep coming back. Each one here runs as plain JavaScript, so you can see exactly what it does before you use it in a larger application."

# ------------------------------------------------------------------ Lesson 131
L131 = {
 "number": 131,
 "openingQuestion": "When a booking is made, the schedule, the email sender and the statistics all need to know. How can one part of an application announce something without knowing who is listening?",
 "objective": "Use the observer and publish-subscribe patterns: subscribe and unsubscribe listeners, publish events with data, keep publishers and subscribers decoupled, and avoid leaks and ordering surprises.",
 "prerequisites": ["lesson-130", "lesson-091"], "estimatedMinutes": 50, "skills": ["engineering-patterns", "observer"],
 "starter": {"code": "const listeners = [];\nconst onBooked = (fn) => listeners.push(fn);\nconst book = (member) => { console.log(\"booked\", member); listeners.forEach((fn) => fn(member)); };\nonBooked((m) => console.log(\"email sent to\", m));\nonBooked((m) => console.log(\"stats updated for\", m));\nbook(\"Ada\");\n",
  "note": PAT_NOTE},
 "beginner": [
  "In the **observer** pattern a *subject* keeps a list of *observers* (functions) and calls each one when something happens.",
  "The subject does not need to know what the observers do. Adding a new reaction means adding a listener, not editing the subject.",
  "**Publish-subscribe** adds a middle object, an *event bus*: publishers send named events to the bus and subscribers ask the bus for events by name.",
  "You already use this pattern: `addEventListener` subscribes to DOM events and `dispatchEvent` publishes them."
 ],
 "professional": [
  "Always return an **unsubscribe** function (or support `off`). Forgotten listeners keep objects alive and run on stale data: a classic memory leak.",
  "Copy the listener list before notifying, so a listener that unsubscribes (or subscribes) during an event does not skip or double-call others.",
  "Isolate failures: one listener that throws should not stop the rest. Catch, report and continue.",
  "Use events for *notifications* (something happened), not for requests that need an answer. Too many anonymous events make the flow hard to follow, so name events clearly and document their payloads."
 ],
 "definitions": [
  {"term": "Observer pattern", "definition": "A subject notifies a list of registered observer functions when its state changes."},
  {"term": "Publish-subscribe", "definition": "Publishers send named messages to a bus; subscribers receive messages by name without knowing the publisher."},
  {"term": "Event bus", "definition": "An object that routes named events from publishers to subscribers."},
  {"term": "Unsubscribe", "definition": "Removing a listener so it is no longer called."},
  {"term": "Payload", "definition": "The data sent with an event."}
 ],
 "visual": {"object": "object-098", "title": "Application architecture designer", "caption": "See how an event bus lets components react to each other without direct dependencies."},
 "examples": [
  EX("subject", "A subject with observers", "A small store that notifies observers every time its value changes.", """
    function createStore(initial) {
      let value = initial;
      const observers = new Set();
      return {
        get: () => value,
        set(next) { const prev = value; value = next; for (const fn of [...observers]) fn(next, prev); },
        subscribe(fn) { observers.add(fn); return () => observers.delete(fn); }
      };
    }
    const seats = createStore(12);
    const stop = seats.subscribe((now, before) => console.log("seats", before, "->", now));
    seats.set(11);
    seats.set(10);
    stop();
    seats.set(9);
    console.log("final", seats.get());
   """, ["seats 12 -> 11", "seats 11 -> 10", "final 9"], ["Not returning an unsubscribe function, so listeners can never be removed."], "Add a second observer that warns when seats drop below 10.", ["observer", "unsubscribe"], "patterns", "class booking", difficulty="intermediate"),
  EX("bus", "An event bus", "Publishers and subscribers only share event names.", """
    function createBus() {
      const handlers = new Map();
      return {
        on(name, fn) {
          if (!handlers.has(name)) handlers.set(name, new Set());
          handlers.get(name).add(fn);
          return () => handlers.get(name).delete(fn);
        },
        emit(name, payload) {
          const list = [...(handlers.get(name) || [])];
          for (const fn of list) fn(payload);
          return list.length;
        }
      };
    }
    const bus = createBus();
    bus.on("booking:created", (b) => console.log("email:", b.member, "booked", b.cls));
    bus.on("booking:created", (b) => console.log("stats: +1", b.cls));
    bus.on("booking:cancelled", (b) => console.log("waitlist: offer", b.cls));
    console.log("listeners:", bus.emit("booking:created", { member: "Ada", cls: "Yoga" }));
    console.log("listeners:", bus.emit("booking:cancelled", { member: "Sam", cls: "Pilates" }));
    console.log("listeners:", bus.emit("unknown"));
   """, ["email: Ada booked Yoga", "stats: +1 Yoga", "listeners: 2", "waitlist: offer Pilates", "listeners: 1", "listeners: 0"], ["Mistyping an event name: nothing fails, nothing happens."], "Add a once(name, fn) method that unsubscribes after the first call.", ["publish-subscribe", "event bus"], "patterns", "class booking", difficulty="intermediate"),
  EX("isolate", "Isolating a failing listener", "One broken listener must not stop the others.", """
    const listeners = [
      () => console.log("schedule updated"),
      () => { throw new Error("email server down"); },
      () => console.log("stats updated")
    ];
    function notify() {
      const errors = [];
      for (const fn of listeners) {
        try { fn(); } catch (e) { errors.push(e.message); }
      }
      return errors;
    }
    console.log("errors:", notify());
   """, ["schedule updated", "stats updated", "errors: [\"email server down\"]"], ["Letting one exception skip every listener after it."], "Report each error with the index of the listener that failed.", ["error isolation", "observer"], "patterns", "notifications", difficulty="advanced"),
  EX("event-target", "Using the built-in EventTarget", "JavaScript already has an event bus: EventTarget with CustomEvent.", """
    class BookingService extends EventTarget {
      book(member, cls) {
        this.dispatchEvent(new CustomEvent("booked", { detail: { member, cls } }));
      }
    }
    const service = new BookingService();
    const onBooked = (e) => console.log("booked:", e.detail.member, e.detail.cls);
    service.addEventListener("booked", onBooked);
    service.book("Ada", "Yoga");
    service.removeEventListener("booked", onBooked);
    service.book("Sam", "Spin");
    console.log("done");
   """, ["booked: Ada Yoga", "done"], ["Passing a new arrow function to removeEventListener, which removes nothing."], "Add a { once: true } listener and book twice.", ["EventTarget", "CustomEvent"], "patterns", "booking service", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "leaky-listener", "title": "The listener that never leaves", "objective": "See why unsubscribing matters and fix it.",
   "starter": """
    const listeners = new Set();
    const subscribe = (fn) => { listeners.add(fn); return () => listeners.delete(fn); };
    function openPanel(name) {
      subscribe((msg) => console.log(name + " got " + msg));
    }
    openPanel("panel A");
    // panel A is closed here, but its listener is still registered
    openPanel("panel B");
    listeners.forEach((fn) => fn("update"));
   """,
   "prediction": {"question": "What is printed?", "options": ["panel B got update", "panel A got update, then panel B got update", "Nothing", "An error"], "answer": 1, "explanation": "Panel A never unsubscribed, so both listeners run."},
   "instructions": ["Predict, then run.", "Make openPanel return the unsubscribe function, keep it for panel A and call it before opening panel B.", "Press **Run Tests**."],
   "sampleInput": "two panels", "expectedOutput": "panel B got update",
   "hints": ["subscribe already returns a function.", "return subscribe(...) from openPanel.", "const closeA = openPanel(\"panel A\"); closeA();"],
   "solution": """
    const listeners = new Set();
    const subscribe = (fn) => { listeners.add(fn); return () => listeners.delete(fn); };
    function openPanel(name) {
      return subscribe((msg) => console.log(name + " got " + msg));
    }
    const closeA = openPanel("panel A");
    closeA();
    openPanel("panel B");
    listeners.forEach((fn) => fn("update"));
   """,
   "tests": [{"name": "Only panel B listens", "kind": "output", "expect": ["panel B got update"]}, {"name": "One listener left", "kind": "value", "expr": "listeners.size", "expect": 1}]},
  {"type": "B", "slug": "once", "title": "Subscribe once", "objective": "Add a once method to an event bus.",
   "starter": """
    // Complete createBus so that once(name, fn) calls fn for the first matching emit only.
    // on(name, fn) returns an unsubscribe function; emit(name, payload) calls every handler.
    function createBus() {
      const handlers = new Map();
      const on = (name, fn) => {
        if (!handlers.has(name)) handlers.set(name, new Set());
        handlers.get(name).add(fn);
        return () => handlers.get(name).delete(fn);
      };
      const emit = (name, payload) => { for (const fn of [...(handlers.get(name) || [])]) fn(payload); };
      const once = (name, fn) => {
        // your code
      };
      return { on, emit, once };
    }
    const bus = createBus();
    bus.once("ready", (v) => console.log("first ready:", v));
    bus.on("ready", (v) => console.log("ready:", v));
    bus.emit("ready", 1);
    bus.emit("ready", 2);
   """,
   "instructions": ["Write `once`. It should return an unsubscribe function too.", "Press **Run Tests**."],
   "sampleInput": "two ready events", "expectedOutput": "first ready: 1\nready: 1\nready: 2",
   "hints": ["Wrap fn in another function.", "The wrapper unsubscribes itself, then calls fn.", "const off = on(name, (p) => { off(); fn(p); }); return off;"],
   "solution": """
    function createBus() {
      const handlers = new Map();
      const on = (name, fn) => {
        if (!handlers.has(name)) handlers.set(name, new Set());
        handlers.get(name).add(fn);
        return () => handlers.get(name).delete(fn);
      };
      const emit = (name, payload) => { for (const fn of [...(handlers.get(name) || [])]) fn(payload); };
      const once = (name, fn) => {
        const off = on(name, (payload) => { off(); fn(payload); });
        return off;
      };
      return { on, emit, once };
    }
    const bus = createBus();
    bus.once("ready", (v) => console.log("first ready:", v));
    bus.on("ready", (v) => console.log("ready:", v));
    bus.emit("ready", 1);
    bus.emit("ready", 2);
   """,
   "tests": [{"name": "Runs once", "kind": "output", "expect": ["first ready: 1", "ready: 1", "ready: 2"]},
             {"name": "Cancel before emit", "kind": "value", "expr": "(() => { const b = createBus(); let n = 0; const off = b.once(\"x\", () => n++); off(); b.emit(\"x\"); return n; })()", "expect": 0}]},
  {"type": "C", "slug": "typed-bus", "title": "A documented event bus", "objective": "Build a bus that only accepts known event names, checks payloads and isolates listener errors.",
   "starter": """
    // createBus(schema): schema maps event names to an array of required payload keys.
    //   on(name, fn): throws Error("Unknown event: <name>") for names not in schema; returns unsubscribe.
    //   emit(name, payload): throws Error("Unknown event: <name>") for unknown names;
    //     throws Error("<name> needs <key>") for the first missing key;
    //     calls every listener; a listener that throws does not stop the others;
    //     returns { delivered: <listeners that finished>, failed: <listeners that threw> }.
    const bus = createBus({ "booking:created": ["member", "cls"], "booking:cancelled": ["member"] });
    bus.on("booking:created", (p) => console.log("email", p.member));
    bus.on("booking:created", () => { throw new Error("stats offline"); });
    console.log(bus.emit("booking:created", { member: "Ada", cls: "Yoga" }));
    try { bus.emit("booking:created", { member: "Sam" }); } catch (e) { console.log(e.message); }
    try { bus.on("booking:moved", () => {}); } catch (e) { console.log(e.message); }
   """,
   "instructions": ["Write `createBus(schema)`.", "Press **Run Tests**."],
   "sampleInput": "two event types", "expectedOutput": "email Ada\n{delivered: 1, failed: 1}\nbooking:created needs cls\nUnknown event: booking:moved",
   "hints": ["Check `name in schema` (or Object.hasOwn) in both on and emit.", "schema[name].find((k) => !(k in payload)) gives the first missing key.", "Wrap each listener call in try/catch and count."],
   "solution": """
    function createBus(schema) {
      const handlers = new Map();
      const known = (name) => { if (!Object.hasOwn(schema, name)) throw new Error("Unknown event: " + name); };
      return {
        on(name, fn) {
          known(name);
          if (!handlers.has(name)) handlers.set(name, new Set());
          handlers.get(name).add(fn);
          return () => handlers.get(name).delete(fn);
        },
        emit(name, payload = {}) {
          known(name);
          const missing = schema[name].find((k) => !(k in payload));
          if (missing) throw new Error(name + " needs " + missing);
          let delivered = 0, failed = 0;
          for (const fn of [...(handlers.get(name) || [])]) {
            try { fn(payload); delivered++; } catch { failed++; }
          }
          return { delivered, failed };
        }
      };
    }
    const bus = createBus({ "booking:created": ["member", "cls"], "booking:cancelled": ["member"] });
    bus.on("booking:created", (p) => console.log("email", p.member));
    bus.on("booking:created", () => { throw new Error("stats offline"); });
    console.log(bus.emit("booking:created", { member: "Ada", cls: "Yoga" }));
    try { bus.emit("booking:created", { member: "Sam" }); } catch (e) { console.log(e.message); }
    try { bus.on("booking:moved", () => {}); } catch (e) { console.log(e.message); }
   """,
   "tests": [{"name": "Delivers, validates and isolates", "kind": "output", "expect": ["email Ada", "{delivered: 1, failed: 1}", "booking:created needs cls", "Unknown event: booking:moved"]},
             {"name": "No listeners", "kind": "value", "expr": "createBus({ ping: [] }).emit(\"ping\").delivered", "expect": 0},
             {"name": "Unsubscribe works", "kind": "value", "expr": "(() => { const b = createBus({ x: [] }); const off = b.on(\"x\", () => {}); off(); return b.emit(\"x\").delivered; })()", "expect": 0}]}
 ],
 "prediction": {"code": "const fns = new Set();\nconst on = (f) => (fns.add(f), () => fns.delete(f));\nconst offA = on(() => console.log(\"A\"));\non(() => console.log(\"B\"));\noffA();\nfns.forEach((f) => f());\n", "question": "What is printed?", "options": ["A then B", "B", "A", "Nothing"], "answer": 1, "explanation": "A unsubscribed before the notification, so only B runs."},
 "debugging": "debug-131",
 "scenario": {"title": "Decoupling a booking system", "text": "A studio's booking function had grown to 200 lines: it saved the booking, sent the email, updated the dashboard and wrote statistics. The team made it publish a booking:created event instead. Email, dashboard and statistics each became a 20-line subscriber, and adding SMS reminders later meant adding one subscriber without touching the booking code.", "code": "const subscribers = [\"email\", \"dashboard\", \"stats\", \"sms\"];\nconsole.log(\"booking:created has \" + subscribers.length + \" subscribers\");\n"},
 "quiz": [
  Q("q-131-1", "Concept", "What does the subject know about its observers in the observer pattern?", ["Their full implementation", "Only that they are functions to call", "Their names and types", "Nothing; it cannot call them"], 1, ["No: that is coupling.", "Correct.", "Not needed.", "It calls them."]),
  Q("q-131-2", "Concept", "What does an event bus add compared with a plain observer list?", ["Faster code", "A middle object routing named events, so publishers and subscribers do not reference each other", "Type checking", "Persistence"], 1, ["No.", "Correct.", "Not by itself.", "No."]),
  Q("q-131-3", "Identify the bug", "A panel is closed and reopened five times; each update now logs six times. Why?", ["The bus is slow", "The panel never unsubscribes when it closes", "Events are queued", "The payload is wrong"], 1, ["No.", "Correct: listeners accumulate.", "No.", "No."]),
  Q("q-131-4", "Concept", "Why copy the listener list before notifying?", ["To save memory", "So listeners that subscribe or unsubscribe during the event do not change who is called this time", "It is required by Set", "To sort them"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-131-5", "Predict output", "removeEventListener(\"x\", () => f()) after addEventListener(\"x\", () => f()). Is the listener removed?", ["Yes", "No: they are two different functions", "Only once", "It throws"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-131-6", "Compare two solutions", "Request the current price from another module: event or direct function call?", ["Event, always", "Direct call: events are for notifications, not questions that need an answer", "Neither", "Global variable"], 1, ["Events make answers awkward.", "Correct.", "No.", "No."])
 ],
 "summary": ["Observers subscribe to a subject; the subject calls them on change.", "Publish-subscribe routes named events through a bus.", "Always support unsubscribing to avoid leaks.", "Isolate listener errors and use events for notifications."],
 "relatedProject": "project-52", "next": "lesson-132",
 "prompts": PR("observer and publish-subscribe patterns", "Explain observer and pub-sub using a newspaper subscription as the analogy.", "Give me four event-bus snippets and ask which leak listeners or break when one throws.", "My handlers run several times after I reopen a panel.", "Give me three features to build with an event bus.", "Review my event bus for leaks, error isolation and unclear event names.")
}
D131 = {"id": "debug-131", "slug": "skipped-listener", "lesson": "lesson-131", "level": 6, "category": "Patterns", "title": "A listener is skipped after another unsubscribes", "env": "worker",
 "problem": "Three listeners handle the first event. The first one unsubscribes itself as it runs, and then the second one never runs.",
 "reproduce": ["Press **Run Code**.", "Count the lines printed for the first event.", "Look at how emit loops over the array."],
 "expected": "once: first\nlog: first\nstats: first\nlog: second\nstats: second", "actual": "once: first\nstats: first\n…",
 "broken": """
  const listeners = [];
  const on = (fn) => { listeners.push(fn); return () => listeners.splice(listeners.indexOf(fn), 1); };
  const emit = (msg) => { for (let i = 0; i < listeners.length; i++) listeners[i](msg); };
  const off = on((m) => { off(); console.log("once: " + m); });
  on((m) => console.log("log: " + m));
  on((m) => console.log("stats: " + m));
  emit("first");
  emit("second");
 """,
 "fixed": """
  const listeners = [];
  const on = (fn) => { listeners.push(fn); return () => listeners.splice(listeners.indexOf(fn), 1); };
  const emit = (msg) => { for (const fn of [...listeners]) fn(msg); };
  const off = on((m) => { off(); console.log("once: " + m); });
  on((m) => console.log("log: " + m));
  on((m) => console.log("stats: " + m));
  emit("first");
  emit("second");
 """,
 "hints": ["What happens to the indexes when an item is removed during the loop?", "After splice, the second listener moves to index 0, but i is already 1.", "Loop over a copy of the array."],
 "tests": [{"name": "Every listener runs", "kind": "output", "expect": ["once: first", "log: first", "stats: first", "log: second", "stats: second"]}],
 "rootCause": "emit looped over the live array by index; when the first listener removed itself, the others shifted left and the loop skipped one.",
 "prevention": ["Iterate over a copy of the listener list.", "Test listeners that unsubscribe during an event.", "Prefer a Set and copy it with [...set]."]}

# ------------------------------------------------------------------ Lesson 132
L132 = {
 "number": 132,
 "openingQuestion": "A shop charges shipping differently for standard, express and pickup orders, and next month there will be a fourth option. How do you add behaviour without growing a giant if/else?",
 "objective": "Use the strategy pattern to swap algorithms behind one interface, and the factory pattern to create the right object from data; register new variants without editing existing code.",
 "prerequisites": ["lesson-131", "lesson-088"], "estimatedMinutes": 50, "skills": ["engineering-patterns", "strategy-factory"],
 "starter": {"code": "const shipping = {\n  standard: (kg) => 4 + kg * 0.5,\n  express: (kg) => 12 + kg,\n  pickup: () => 0\n};\nfor (const method of [\"standard\", \"express\", \"pickup\"]) console.log(method, shipping[method](4));\n",
  "note": PAT_NOTE},
 "beginner": [
  "A **strategy** is one way of doing a job, packaged as a function or object with an agreed shape. Several strategies share the same shape, so they can be swapped.",
  "Instead of `if (method === \"express\") ... else if ...`, keep a lookup object from names to strategies and call the one you need.",
  "A **factory** is a function that creates objects for you. You tell it *what* you want (often from data, like `{ type: \"email\" }`) and it decides *how* to build it.",
  "Both patterns help you follow the open/closed principle: open for extension (add a strategy) and closed for modification (do not edit the code that uses them)."
 ],
 "professional": [
  "Define the strategy **interface** clearly: inputs, outputs and errors. Every strategy must honour it, and tests should run the same checks against each one.",
  "Handle unknown names explicitly: throw a clear error or use a documented default. Silent `undefined` strategies cause errors far from their cause.",
  "Registries (`register(name, factory)`) let plugins or configuration add variants at start-up. Freeze the registry afterwards if late changes would be unsafe.",
  "Do not use a pattern for two branches that will never grow. A plain if is clearer until variation actually appears."
 ],
 "definitions": [
  {"term": "Strategy pattern", "definition": "Interchangeable algorithms behind one interface, chosen at run time."},
  {"term": "Factory", "definition": "A function or object that creates other objects, hiding which concrete type is built."},
  {"term": "Registry", "definition": "A map from names to strategies or factories that can be extended."},
  {"term": "Interface", "definition": "The agreed inputs, outputs and behaviour every implementation must provide."},
  {"term": "Open/closed principle", "definition": "Code should be open for extension but closed for modification."}
 ],
 "visual": {"object": "object-072", "title": "Composition laboratory", "caption": "Swap the behaviour an object is composed with and watch the result change."},
 "examples": [
  EX("strategy-map", "Strategies in a lookup object", "The checkout chooses a pricing strategy by name.", """
    const discounts = {
      none: (total) => total,
      percent10: (total) => total * 0.9,
      over50: (total) => (total >= 50 ? total - 10 : total)
    };
    function checkout(total, discountName) {
      const strategy = discounts[discountName];
      if (!strategy) throw new Error("Unknown discount: " + discountName);
      return strategy(total).toFixed(2);
    }
    console.log(checkout(60, "none"));
    console.log(checkout(60, "percent10"));
    console.log(checkout(60, "over50"));
    try { checkout(60, "vip"); } catch (e) { console.log(e.message); }
   """, ["60.00", "54.00", "50.00", "Unknown discount: vip"], ["Returning undefined for an unknown name and failing later with 'strategy is not a function'."], "Add a buy-one-get-one strategy that needs the item list, and adjust the interface.", ["strategy", "lookup table"], "patterns", "checkout", difficulty="intermediate"),
  EX("strategy-objects", "Strategy objects with a shared interface", "Each sorter has a label and a compare function; the list code never changes.", """
    const sorters = [
      { label: "cheapest first", compare: (a, b) => a.price - b.price },
      { label: "name A-Z", compare: (a, b) => a.name.localeCompare(b.name) },
      { label: "best rated", compare: (a, b) => b.rating - a.rating }
    ];
    const products = [
      { name: "Lamp", price: 30, rating: 4.1 },
      { name: "Desk", price: 120, rating: 4.7 },
      { name: "Chair", price: 85, rating: 3.9 }
    ];
    for (const s of sorters) console.log(s.label + ":", [...products].sort(s.compare).map((p) => p.name).join(", "));
   """, ["cheapest first: Lamp, Chair, Desk", "name A-Z: Chair, Desk, Lamp", "best rated: Desk, Lamp, Chair"], ["Sorting the original array in place and changing the order for everyone."], "Add a 'most expensive first' sorter without touching the loop.", ["strategy", "interfaces"], "patterns", "product list", difficulty="intermediate"),
  EX("factory", "A factory for notifications", "Create the right sender from configuration data.", """
    function createNotifier(config) {
      switch (config.type) {
        case "email": return { send: (msg) => "email to " + config.to + ": " + msg };
        case "sms": return { send: (msg) => "sms to " + config.phone + ": " + msg.slice(0, 20) };
        case "log": return { send: (msg) => "log: " + msg };
        default: throw new Error("No notifier for type " + config.type);
      }
    }
    const configs = [{ type: "email", to: "ada@example.com" }, { type: "sms", phone: "555-0100" }, { type: "log" }];
    for (const c of configs) console.log(createNotifier(c).send("Your class starts in one hour"));
   """, ["email to ada@example.com: Your class starts in one hour", "sms to 555-0100: Your class starts in", "log: Your class starts in one hour"], ["Spreading `new EmailSender()` calls across the code base, so changing the sender means editing every caller."], "Add a 'push' type that needs a deviceId and fails clearly without one.", ["factory", "configuration"], "patterns", "notifications", difficulty="intermediate"),
  EX("registry", "A registry that can be extended", "New formats are registered, not added to a switch.", """
    const exporters = new Map();
    const register = (name, fn) => { if (exporters.has(name)) throw new Error(name + " already registered"); exporters.set(name, fn); };
    const exportRows = (format, rows) => {
      const fn = exporters.get(format);
      if (!fn) throw new Error("Formats: " + [...exporters.keys()].join(", "));
      return fn(rows);
    };
    register("csv", (rows) => rows.map((r) => Object.values(r).join(",")).join("\\n"));
    register("json", (rows) => JSON.stringify(rows));
    const rows = [{ id: 1, name: "Ada" }, { id: 2, name: "Sam" }];
    console.log(exportRows("csv", rows));
    console.log(exportRows("json", rows));
    register("tsv", (r) => r.map((x) => Object.values(x).join("\\t")).join("\\n"));
    try { exportRows("xml", rows); } catch (e) { console.log(e.message); }
   """, ["1,Ada\n2,Sam", "[{\"id\":1,\"name\":\"Ada\"},{\"id\":2,\"name\":\"Sam\"}]", "Formats: csv, json, tsv"], ["Allowing a registration to silently replace an existing one."], "Add a markdown table exporter by registering it.", ["registry", "open/closed"], "patterns", "data export", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "missing-strategy", "title": "The missing strategy", "objective": "Predict the error from an unknown strategy name and add a clear message.",
   "starter": """
    const tax = { uk: (n) => n * 0.2, de: (n) => n * 0.19 };
    function taxFor(country, amount) {
      return tax[country](amount);
    }
    try { console.log(taxFor("fr", 100)); } catch (e) { console.log(e.constructor.name); }
   """,
   "prediction": {"question": "What is printed?", "options": ["0", "undefined", "TypeError", "NaN"], "answer": 2, "explanation": "tax.fr is undefined, and calling undefined throws a TypeError."},
   "instructions": ["Predict, then run.", "Make taxFor throw `new Error(\"No tax rule for fr\")` (using the country) when the strategy is missing, and print e.message in the catch.", "Press **Run Tests**."],
   "sampleInput": "an unknown country", "expectedOutput": "No tax rule for fr",
   "hints": ["Look the strategy up first and check it.", "if (!rule) throw new Error(...)", "console.log(e.message) in the catch."],
   "solution": """
    const tax = { uk: (n) => n * 0.2, de: (n) => n * 0.19 };
    function taxFor(country, amount) {
      const rule = tax[country];
      if (!rule) throw new Error("No tax rule for " + country);
      return rule(amount);
    }
    try { console.log(taxFor("fr", 100)); } catch (e) { console.log(e.message); }
   """,
   "tests": [{"name": "Clear error", "kind": "output", "expect": ["No tax rule for fr"]}, {"name": "Known country", "kind": "value", "expr": "taxFor(\"uk\", 50)", "expect": 10}]},
  {"type": "B", "slug": "shipping-strategies", "title": "Shipping strategies", "objective": "Replace an if/else chain with a strategy map.",
   "starter": """
    // Rewrite shippingCost using an object of strategies named standard, express and pickup.
    // standard: 4 + 0.5 per kg; express: 12 + 1 per kg; pickup: 0. Unknown methods throw Error("Unknown method: <name>").
    function shippingCost(method, kg) {
      if (method === "standard") return 4 + kg * 0.5;
      else if (method === "express") return 12 + kg;
      else if (method === "pickup") return 0;
    }
    for (const m of ["standard", "express", "pickup"]) console.log(m, shippingCost(m, 6));
   """,
   "instructions": ["Create `const strategies = { ... }` and use it in `shippingCost`.", "Press **Run Tests**."],
   "sampleInput": "6 kg", "expectedOutput": "standard 7\nexpress 18\npickup 0",
   "hints": ["Move each branch into a property.", "Look up strategies[method].", "Throw for unknown methods."],
   "solution": """
    const strategies = {
      standard: (kg) => 4 + kg * 0.5,
      express: (kg) => 12 + kg,
      pickup: () => 0
    };
    function shippingCost(method, kg) {
      const s = strategies[method];
      if (!s) throw new Error("Unknown method: " + method);
      return s(kg);
    }
    for (const m of ["standard", "express", "pickup"]) console.log(m, shippingCost(m, 6));
   """,
   "tests": [{"name": "Same results", "kind": "output", "expect": ["standard 7", "express 18", "pickup 0"]},
             {"name": "Uses a strategy object", "kind": "value", "expr": "typeof strategies.express", "expect": "function"},
             {"name": "No if/else chain", "kind": "check", "code": "return !/else if/.test(__jspa.source);"},
             {"name": "Unknown method", "kind": "value", "expr": "(() => { try { shippingCost(\"drone\", 1); return \"no error\"; } catch (e) { return e.message; } })()", "expect": "Unknown method: drone"}]},
  {"type": "C", "slug": "validator-factory", "title": "A validator factory", "objective": "Build validators from a configuration array with a factory and a registry of rule strategies.",
   "starter": """
    // rules is a registry: rule name -> (option) => (value) => error message or null.
    //   required:  (on) => value is "" / undefined / null -> "is required"
    //   minLength: (n) => string shorter than n -> "must be at least <n> characters"
    //   pattern:   ([re, label]) => value does not match re -> "must be <label>"
    // createValidator(config): config is { field: { ruleName: option, ... } }.
    //   Returns validate(obj) -> array of "<field> <message>" for every failing rule, in config order.
    //   Throws Error("Unknown rule: <name>") when the config names a rule that is not registered.
    const rules = {};
    const validate = createValidator({
      name: { required: true, minLength: 2 },
      email: { required: true, pattern: [/^[^@\\s]+@[^@\\s]+$/, "an email address"] }
    });
    console.log(validate({ name: "A", email: "ada.example.com" }));
    console.log(validate({ name: "Ada", email: "ada@example.com" }));
    try { createValidator({ age: { between: [1, 99] } }); } catch (e) { console.log(e.message); }
   """,
   "instructions": ["Fill in `rules` and write `createValidator(config)`.", "Build the rule functions when createValidator runs, so unknown rules fail early.", "Press **Run Tests**."],
   "sampleInput": "two objects", "expectedOutput": "[\"name must be at least 2 characters\", \"email must be an email address\"]\n[]\nUnknown rule: between",
   "hints": ["Loop Object.entries(config), then Object.entries of each field's rules.", "checks.push({ field, check: rules[name](option) }).", "validate maps checks to messages and filters out null."],
   "solution": """
    const rules = {
      required: () => (v) => (v === "" || v === undefined || v === null ? "is required" : null),
      minLength: (n) => (v) => (typeof v === "string" && v.length < n ? "must be at least " + n + " characters" : null),
      pattern: ([re, label]) => (v) => (!re.test(String(v ?? "")) ? "must be " + label : null)
    };
    function createValidator(config) {
      const checks = [];
      for (const [field, fieldRules] of Object.entries(config)) {
        for (const [name, option] of Object.entries(fieldRules)) {
          if (!rules[name]) throw new Error("Unknown rule: " + name);
          checks.push({ field, check: rules[name](option) });
        }
      }
      return (obj) => checks.map(({ field, check }) => { const m = check(obj[field]); return m && field + " " + m; }).filter(Boolean);
    }
    const validate = createValidator({
      name: { required: true, minLength: 2 },
      email: { required: true, pattern: [/^[^@\\s]+@[^@\\s]+$/, "an email address"] }
    });
    console.log(validate({ name: "A", email: "ada.example.com" }));
    console.log(validate({ name: "Ada", email: "ada@example.com" }));
    try { createValidator({ age: { between: [1, 99] } }); } catch (e) { console.log(e.message); }
   """,
   "tests": [{"name": "Validates and rejects unknown rules", "kind": "output", "expect": ["[\"name must be at least 2 characters\", \"email must be an email address\"]", "[]", "Unknown rule: between"]},
             {"name": "Required", "kind": "value", "expr": "createValidator({ x: { required: true } })({}).join()", "expect": "x is required"},
             {"name": "New rule by registration", "kind": "value", "expr": "(() => { rules.max = (n) => (v) => (v > n ? \"is too big\" : null); return createValidator({ qty: { max: 5 } })({ qty: 9 }).join(); })()", "expect": "qty is too big"}]}
 ],
 "prediction": {"code": "const greet = { en: (n) => \"Hi \" + n, es: (n) => \"Hola \" + n };\nconst pick = (lang) => greet[lang] ?? greet.en;\nconsole.log(pick(\"fr\")(\"Ada\"));\n", "question": "What is printed?", "options": ["Hola Ada", "Hi Ada", "undefined", "TypeError"], "answer": 1, "explanation": "greet.fr is undefined, so ?? falls back to the English strategy."},
 "debugging": "debug-132",
 "scenario": {"title": "Adding a payment method in an afternoon", "text": "An online shop supported cards and invoices through a 300-line if/else. After refactoring to a payment-strategy registry with one shared test suite, adding a gift-card method took one new file of 40 lines and passed the same 12 tests every other method passes.", "code": "const methods = [\"card\", \"invoice\", \"gift-card\"];\nconst sharedTests = 12;\nconsole.log(methods.length * sharedTests + \" strategy tests\");\n"},
 "quiz": [
  Q("q-132-1", "Concept", "What do all strategies for one job have in common?", ["The same name", "The same interface (inputs and outputs)", "The same code", "The same file"], 1, ["No.", "Correct.", "No: that is the point.", "Not required."]),
  Q("q-132-2", "Concept", "What does a factory hide from its callers?", ["The result", "Which concrete object is built and how", "Errors", "The configuration"], 1, ["No.", "Correct.", "It should not.", "Callers pass it."]),
  Q("q-132-3", "Identify the bug", "strategies[name](x) throws 'strategies[name] is not a function'. Most likely?", ["A syntax error", "The name is not registered (typo or missing strategy)", "x is null", "The map is frozen"], 1, ["No.", "Correct.", "That would be a different error.", "Freezing allows reads."]),
  Q("q-132-4", "Concept", "Which principle do registries support?", ["DRY", "Open/closed", "YAGNI", "KISS"], 1, ["Related, but no.", "Correct.", "No.", "No."]),
  Q("q-132-5", "Compare two solutions", "Two branches that will never change: strategy registry or if/else?", ["Registry", "If/else: the pattern adds indirection without benefit", "A class hierarchy", "A factory"], 1, ["Overkill.", "Correct.", "Overkill.", "Overkill."]),
  Q("q-132-6", "Concept", "Why run one shared test suite against every strategy?", ["Speed", "To prove each honours the same interface", "Coverage numbers", "It is required by Node"], 1, ["No.", "Correct.", "Not the reason.", "No."])
 ],
 "summary": ["Strategies are interchangeable algorithms with one interface.", "Factories create the right object from data.", "Registries let you add variants without editing callers.", "Fail clearly for unknown names; do not over-apply patterns."],
 "relatedProject": "project-52", "next": "lesson-133",
 "prompts": PR("strategy and factory patterns", "Explain strategies and factories using choosing a route in a maps app as the analogy.", "Give me four if/else chains and ask which deserve a strategy map.", "Adding a new option means editing five files.", "Give me three features to design with strategies or a factory.", "Review my strategy registry for unclear interfaces, silent fallbacks and missing shared tests.")
}
D132 = {"id": "debug-132", "slug": "shared-instance", "lesson": "lesson-132", "level": 6, "category": "Patterns", "title": "Every cart shares the same items", "env": "worker",
 "problem": "The cart factory should create a separate cart for each customer, but adding an item to Ada's cart also shows it in Sam's.",
 "reproduce": ["Press **Run Code**.", "Compare the two carts.", "Check what the factory returns each time."],
 "expected": "ada: Lamp\nsam: Desk", "actual": "ada: Lamp, Desk\nsam: Lamp, Desk",
 "broken": """
  const items = [];
  function createCart(owner) {
    return { owner, items, add(name) { this.items.push(name); } };
  }
  const ada = createCart("ada");
  const sam = createCart("sam");
  ada.add("Lamp");
  sam.add("Desk");
  console.log("ada: " + ada.items.join(", "));
  console.log("sam: " + sam.items.join(", "));
 """,
 "fixed": """
  function createCart(owner) {
    const items = [];
    return { owner, items, add(name) { this.items.push(name); } };
  }
  const ada = createCart("ada");
  const sam = createCart("sam");
  ada.add("Lamp");
  sam.add("Desk");
  console.log("ada: " + ada.items.join(", "));
  console.log("sam: " + sam.items.join(", "));
 """,
 "hints": ["Is ada.items === sam.items?", "The array is created once, outside the factory.", "Create a new array inside createCart."],
 "tests": [{"name": "Separate carts", "kind": "output", "expect": ["ada: Lamp", "sam: Desk"]}],
 "rootCause": "The factory put the same module-level array into every cart, so all carts shared one items list.",
 "prevention": ["Create mutable state inside the factory call.", "Test that two products of a factory are independent.", "Prefer returning fresh objects and arrays."]}

# ------------------------------------------------------------------ Lesson 133
L133 = {
 "number": 133,
 "openingQuestion": "If SQL queries are spread through your route handlers, switching databases or testing a rule means touching everything. Where should data access and business rules live?",
 "objective": "Separate an application into a repository layer (data access behind a small interface) and a service layer (business rules and workflows), keep handlers thin, and test each layer alone.",
 "prerequisites": ["lesson-132", "lesson-114"], "estimatedMinutes": 50, "skills": ["engineering-patterns", "layered-services"],
 "starter": {"code": "const repo = { rows: [], save(b) { this.rows.push(b); return b; }, countFor(member) { return this.rows.filter((r) => r.member === member).length; } };\nconst service = { book(member, cls) { if (repo.countFor(member) >= 2) throw new Error(\"limit reached\"); return repo.save({ member, cls }); } };\nservice.book(\"Ada\", \"Yoga\");\nservice.book(\"Ada\", \"Spin\");\ntry { service.book(\"Ada\", \"Pilates\"); } catch (e) { console.log(e.message); }\nconsole.log(repo.rows.length, \"bookings\");\n",
  "note": PAT_NOTE},
 "beginner": [
  "A **repository** is an object that hides where data is stored. Callers say `bookings.save(b)` or `bookings.findByMember(id)`; they do not know if it is SQL, a file or memory.",
  "A **service** holds the business rules: \"a member can book at most two classes a day\". It uses repositories but contains no SQL.",
  "Route handlers (or UI code) stay **thin**: read input, call a service, turn the result into a response.",
  "Because the layers only talk through small interfaces, you can test a service with an in-memory repository and no database at all."
 ],
 "professional": [
  "Design repository methods around what the application needs (`findUpcomingByMember`), not generic `query(sql)` passthroughs that leak storage details.",
  "Services own **transactions and workflows**: book a class, charge, send a confirmation. If a step fails, the service decides what to undo.",
  "Return domain objects or plain data from repositories, not database rows with storage-specific names, and map errors (unique constraint) to domain errors (AlreadyBooked).",
  "Keep the layers honest with tests: unit tests for services using fake repositories, integration tests for repositories against the real database."
 ],
 "definitions": [
  {"term": "Repository", "definition": "An object that provides collection-like access to stored data and hides how it is stored."},
  {"term": "Service layer", "definition": "Code holding business rules and workflows, between the handlers and the repositories."},
  {"term": "Thin handler", "definition": "A route or UI handler that only translates input and output and delegates the work."},
  {"term": "In-memory repository", "definition": "A repository implementation that keeps data in memory, used for tests and prototypes."},
  {"term": "Domain error", "definition": "An error that describes a business rule failure, such as LimitReached, rather than a storage failure."}
 ],
 "visual": {"object": "object-088", "title": "Database query explorer", "caption": "See the queries a repository runs on behalf of the service above it."},
 "examples": [
  EX("memory-repo", "An in-memory repository", "A repository with the methods the application needs.", """
    function createMemberRepo() {
      const rows = new Map();
      let nextId = 1;
      return {
        create(data) { const m = { id: nextId++, ...data }; rows.set(m.id, m); return { ...m }; },
        findById(id) { const m = rows.get(id); return m ? { ...m } : null; },
        findByEmail(email) { for (const m of rows.values()) if (m.email === email) return { ...m }; return null; },
        count: () => rows.size
      };
    }
    const members = createMemberRepo();
    members.create({ name: "Ada", email: "ada@example.com" });
    members.create({ name: "Sam", email: "sam@example.com" });
    console.log(members.findByEmail("sam@example.com"));
    console.log(members.findById(9));
    console.log("count", members.count());
   """, ["{id: 2, name: \"Sam\", email: \"sam@example.com\"}", "null", "count 2"], ["Returning the stored object itself, so callers can change stored data without saving."], "Add update(id, changes) that returns null for an unknown id.", ["repository", "encapsulation"], "patterns", "member records", difficulty="intermediate"),
  EX("sql-repo", "The same interface over SQL", "The academy's practice database behind the same repository methods. Real database drivers are asynchronous, so these methods return promises.", """
    const db = academy.db();
    const sqlMembers = {
      async create(data) { const r = await db.run("INSERT INTO members (name, email) VALUES (?, ?)", [data.name, data.email]); return { id: r.lastID, ...data }; },
      async findByEmail(email) { return (await db.get("SELECT id, name, email FROM members WHERE email = ?", [email])) ?? null; },
      async count() { return (await db.get("SELECT COUNT(*) AS n FROM members")).n; }
    };
    (async () => {
      await db.exec("CREATE TABLE members (id INTEGER PRIMARY KEY, name TEXT, email TEXT UNIQUE)");
      await sqlMembers.create({ name: "Ada", email: "ada@example.com" });
      await sqlMembers.create({ name: "Sam", email: "sam@example.com" });
      console.log(await sqlMembers.findByEmail("ada@example.com"));
      console.log("count", await sqlMembers.count());
    })();
   """, ["{id: 1, name: \"Ada\", email: \"ada@example.com\"}", "count 2"], ["Letting SQL strings leak into services and route handlers."], "Add findById and compare it with the in-memory version.", ["repository", "SQL"], "patterns", "member records", difficulty="advanced"),
  EX("service", "A service with business rules", "The service enforces rules and talks to repositories only.", """
    const bookingsRepo = { rows: [], add(b) { this.rows.push(b); return b; }, forMemberOnDay(m, day) { return this.rows.filter((b) => b.member === m && b.day === day); } };
    const classesRepo = { find: (id) => ({ yoga: { id: "yoga", capacity: 2, booked: 2 }, spin: { id: "spin", capacity: 10, booked: 3 } })[id] ?? null };
    class LimitReached extends Error {}
    const bookingService = {
      book(member, classId, day) {
        const cls = classesRepo.find(classId);
        if (!cls) throw new Error("No class " + classId);
        if (cls.booked >= cls.capacity) throw new LimitReached("Class full");
        if (bookingsRepo.forMemberOnDay(member, day).length >= 2) throw new LimitReached("Two bookings per day");
        return bookingsRepo.add({ member, classId, day });
      }
    };
    for (const [c, d] of [["spin", "mon"], ["yoga", "mon"], ["spin", "mon"], ["spin", "mon"], ["pilates", "tue"]]) {
      try { console.log("ok", bookingService.book("ada", c, d).classId); }
      catch (e) { console.log(e.constructor.name + ":", e.message); }
    }
   """, ["ok spin", "LimitReached: Class full", "ok spin", "LimitReached: Two bookings per day", "Error: No class pilates"], ["Putting the capacity check in the route handler, where other callers skip it."], "Add a rule that bookings close one hour before the class.", ["service layer", "domain errors"], "patterns", "class booking", difficulty="advanced"),
  EX("thin-handler", "A thin handler", "The handler translates; the service decides; errors map to status codes.", """
    class NotFound extends Error {}
    class Invalid extends Error {}
    const service = {
      getMember(id) {
        if (!Number.isInteger(id)) throw new Invalid("id must be a whole number");
        if (id !== 1) throw new NotFound("Member " + id + " not found");
        return { id: 1, name: "Ada" };
      }
    };
    function handle(req) {
      try { return { status: 200, body: service.getMember(Number(req.params.id)) }; }
      catch (e) {
        if (e instanceof Invalid) return { status: 400, body: { error: e.message } };
        if (e instanceof NotFound) return { status: 404, body: { error: e.message } };
        return { status: 500, body: { error: "Internal error" } };
      }
    }
    for (const id of ["1", "7", "x"]) { const r = handle({ params: { id } }); console.log(r.status, r.body); }
   """, ["200 {id: 1, name: \"Ada\"}", "404 {error: \"Member 7 not found\"}", "400 {error: \"id must be a whole number\"}"], ["Returning raw internal error messages (with SQL) for unexpected errors."], "Add a Conflict error that maps to 409.", ["thin handlers", "error mapping"], "patterns", "REST API", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "leaky-repo", "title": "The leaking repository", "objective": "See why a repository should return copies.",
   "starter": """
    const rows = new Map([[1, { id: 1, name: "Ada", plan: "basic" }]]);
    const repo = { findById: (id) => rows.get(id) ?? null };
    const m = repo.findById(1);
    m.plan = "pro";                 // changed, but never saved
    console.log(repo.findById(1).plan);
   """,
   "prediction": {"question": "What is printed?", "options": ["basic", "pro", "undefined", "An error"], "answer": 1, "explanation": "findById returned the stored object itself, so changing it changed the stored data."},
   "instructions": ["Predict, then run.", "Make findById return a copy (or null), so the stored plan stays basic until saved.", "Press **Run Tests**."],
   "sampleInput": "one member", "expectedOutput": "basic",
   "hints": ["Spread the object into a new one.", "const r = rows.get(id); return r ? { ...r } : null;", "Unknown ids should still give null."],
   "solution": """
    const rows = new Map([[1, { id: 1, name: "Ada", plan: "basic" }]]);
    const repo = { findById: (id) => { const r = rows.get(id); return r ? { ...r } : null; } };
    const m = repo.findById(1);
    m.plan = "pro";                 // changed, but never saved
    console.log(repo.findById(1).plan);
   """,
   "tests": [{"name": "Stored data unchanged", "kind": "output", "expect": ["basic"]}, {"name": "Unknown id", "kind": "value", "expr": "repo.findById(5)", "expect": None}]},
  {"type": "B", "slug": "todo-repo", "title": "A to-do repository", "objective": "Write an in-memory repository with a small, purposeful interface.",
   "starter": """
    // createTodoRepo() returns an object with:
    //   add(title) -> { id, title, done: false } with ids 1, 2, 3...
    //   complete(id) -> the updated copy, or null for an unknown id
    //   listOpen() -> copies of todos not done, in id order
    const repo = createTodoRepo();
    repo.add("Write tests"); repo.add("Fix bug"); repo.add("Deploy");
    console.log(repo.complete(2));
    console.log(repo.complete(9));
    console.log(repo.listOpen().map((t) => t.title));
   """,
   "instructions": ["Write `createTodoRepo()`.", "Press **Run Tests**."],
   "sampleInput": "three todos", "expectedOutput": "{id: 2, title: \"Fix bug\", done: true}\nnull\n[\"Write tests\", \"Deploy\"]",
   "hints": ["Keep a Map and a nextId counter inside the function.", "complete sets done = true on the stored todo and returns a copy.", "listOpen filters [...map.values()]."],
   "solution": """
    function createTodoRepo() {
      const todos = new Map();
      let nextId = 1;
      return {
        add(title) { const t = { id: nextId++, title, done: false }; todos.set(t.id, t); return { ...t }; },
        complete(id) { const t = todos.get(id); if (!t) return null; t.done = true; return { ...t }; },
        listOpen() { return [...todos.values()].filter((t) => !t.done).map((t) => ({ ...t })); }
      };
    }
    const repo = createTodoRepo();
    repo.add("Write tests"); repo.add("Fix bug"); repo.add("Deploy");
    console.log(repo.complete(2));
    console.log(repo.complete(9));
    console.log(repo.listOpen().map((t) => t.title));
   """,
   "tests": [{"name": "Repository works", "kind": "output", "expect": ["{id: 2, title: \"Fix bug\", done: true}", "null", "[\"Write tests\", \"Deploy\"]"]},
             {"name": "Independent repos", "kind": "value", "expr": "(() => { const a = createTodoRepo(); createTodoRepo().add(\"x\"); return a.listOpen().length; })()", "expect": 0},
             {"name": "Returns copies", "kind": "value", "expr": "(() => { const r = createTodoRepo(); r.add(\"a\").done = true; return r.listOpen().length; })()", "expect": 1}]},
  {"type": "C", "slug": "transfer-service", "title": "A points-transfer service", "objective": "Write a service that enforces rules over a repository and leaves data unchanged when a rule fails.",
   "starter": """
    // accounts is a repository: get(id) -> copy or null, save(account).
    // createTransferService(accounts) returns { transfer(fromId, toId, points) } which:
    //   throws Error("Points must be a positive whole number") unless points is a positive integer
    //   throws Error("Unknown account <id>") for a missing account (check from first)
    //   throws Error("Cannot transfer to the same account") when fromId === toId
    //   throws Error("Not enough points") when the sender has fewer points
    //   otherwise saves both accounts and returns { from: <new balance>, to: <new balance> }
    function createAccountRepo(initial) {
      const rows = new Map(initial.map((a) => [a.id, { ...a }]));
      return { get: (id) => (rows.has(id) ? { ...rows.get(id) } : null), save: (a) => rows.set(a.id, { ...a }) };
    }
    const accounts = createAccountRepo([{ id: "ada", points: 120 }, { id: "sam", points: 40 }]);
    const service = createTransferService(accounts);
    console.log(service.transfer("ada", "sam", 50));
    for (const args of [["sam", "ada", 500], ["ada", "zoe", 5], ["ada", "ada", 5], ["ada", "sam", 2.5]]) {
      try { service.transfer(...args); } catch (e) { console.log(e.message); }
    }
    console.log(accounts.get("ada").points, accounts.get("sam").points);
   """,
   "instructions": ["Write `createTransferService(accounts)`.", "Check every rule before saving anything.", "Press **Run Tests**."],
   "sampleInput": "two accounts", "expectedOutput": "{from: 70, to: 90}\nNot enough points\nUnknown account zoe\nCannot transfer to the same account\nPoints must be a positive whole number\n70 90",
   "hints": ["Number.isInteger(points) && points > 0.", "Load both accounts and check them before changing either.", "Subtract and add on the copies, then save both."],
   "solution": """
    function createAccountRepo(initial) {
      const rows = new Map(initial.map((a) => [a.id, { ...a }]));
      return { get: (id) => (rows.has(id) ? { ...rows.get(id) } : null), save: (a) => rows.set(a.id, { ...a }) };
    }
    function createTransferService(accounts) {
      return {
        transfer(fromId, toId, points) {
          if (!Number.isInteger(points) || points <= 0) throw new Error("Points must be a positive whole number");
          const from = accounts.get(fromId);
          if (!from) throw new Error("Unknown account " + fromId);
          const to = accounts.get(toId);
          if (!to) throw new Error("Unknown account " + toId);
          if (fromId === toId) throw new Error("Cannot transfer to the same account");
          if (from.points < points) throw new Error("Not enough points");
          from.points -= points; to.points += points;
          accounts.save(from); accounts.save(to);
          return { from: from.points, to: to.points };
        }
      };
    }
    const accounts = createAccountRepo([{ id: "ada", points: 120 }, { id: "sam", points: 40 }]);
    const service = createTransferService(accounts);
    console.log(service.transfer("ada", "sam", 50));
    for (const args of [["sam", "ada", 500], ["ada", "zoe", 5], ["ada", "ada", 5], ["ada", "sam", 2.5]]) {
      try { service.transfer(...args); } catch (e) { console.log(e.message); }
    }
    console.log(accounts.get("ada").points, accounts.get("sam").points);
   """,
   "tests": [{"name": "Rules enforced, data consistent", "kind": "output", "expect": ["{from: 70, to: 90}", "Not enough points", "Unknown account zoe", "Cannot transfer to the same account", "Points must be a positive whole number", "70 90"]},
             {"name": "Works with any repository", "kind": "value", "expr": "(() => { const saved = []; const fake = { get: (id) => ({ id, points: 10 }), save: (a) => saved.push(a.id) }; createTransferService(fake).transfer(\"x\", \"y\", 3); return saved.join(); })()", "expect": "x,y"}]}
 ],
 "prediction": {"code": "const store = new Map([[1, { n: 1 }]]);\nconst get = (id) => ({ ...store.get(id) });\nconst a = get(1);\na.n = 5;\nconsole.log(store.get(1).n, a.n);\n", "question": "What is printed?", "options": ["1 5", "5 5", "1 1", "5 1"], "answer": 0, "explanation": "get returns a copy, so changing it leaves the stored object at 1."},
 "debugging": "debug-133",
 "scenario": {"title": "Switching databases without rewriting the app", "text": "A small CRM started with a JSON file for storage. Because every read and write went through four repositories, moving to a SQL database meant writing four new repository implementations and running the same 30 repository tests against them. The services, handlers and 120 service tests did not change.", "code": "const repositories = 4, serviceTestsChanged = 0;\nconsole.log(repositories + \" repositories rewritten, \" + serviceTestsChanged + \" service tests changed\");\n"},
 "quiz": [
  Q("q-133-1", "Concept", "Where should the rule 'at most two bookings a day' live?", ["In the SQL", "In the service layer", "In the route handler", "In the HTML form only"], 1, ["Storage is not the place for workflows.", "Correct.", "Handlers should be thin.", "Users can bypass it."]),
  Q("q-133-2", "Concept", "What is a repository's job?", ["Business rules", "Hide how data is stored behind purposeful methods", "Render pages", "Send emails"], 1, ["That is the service.", "Correct.", "No.", "No."]),
  Q("q-133-3", "Concept", "How can you unit test a service without a database?", ["You cannot", "Give it an in-memory or fake repository", "Mock SQL strings", "Use production"], 1, ["You can.", "Correct.", "Fragile.", "Never."]),
  Q("q-133-4", "Identify the bug", "A caller changes an object from findById and the database row changes without save. Why?", ["Auto-save", "The repository returned its stored object, not a copy", "SQL triggers", "Caching is off"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-133-5", "Compare two solutions", "A repository method query(sql) or findUpcomingByMember(id)?", ["query(sql)", "findUpcomingByMember(id)", "Both are equal", "Neither"], 1, ["Leaks storage details.", "Correct: purposeful interface.", "No.", "No."]),
  Q("q-133-6", "Concept", "A unique-constraint failure in the repository should reach the user as…", ["The raw SQL error", "A domain error such as AlreadyBooked mapped to a clear response", "A 200", "Nothing"], 1, ["Leaks internals.", "Correct.", "Wrong.", "Hides failure."])
 ],
 "summary": ["Repositories hide storage behind purposeful methods.", "Services hold business rules and workflows.", "Handlers stay thin and map errors to responses.", "Test services with fake repositories; test repositories against storage."],
 "relatedProject": "project-56", "next": "lesson-134",
 "prompts": PR("repository and service layers", "Explain repositories and services using a library (librarian, catalogue, shelves) as the analogy.", "Give me four snippets and ask which layer each line belongs in.", "My route handlers are 200 lines of SQL and rules.", "Give me three features to split into handler, service and repository.", "Review my layers for SQL in services, rules in handlers and repositories that leak stored objects.")
}
D133 = {"id": "debug-133", "slug": "half-saved", "lesson": "lesson-133", "level": 6, "category": "Patterns", "title": "Points vanish when a transfer fails", "env": "worker",
 "problem": "A transfer to an unknown account fails as expected, but the sender has lost the points anyway.",
 "reproduce": ["Press **Run Code**.", "Compare Ada's balance before and after the failed transfer.", "Find when the service saves."],
 "expected": "Unknown account zoe\nada 100", "actual": "Unknown account zoe\nada 70",
 "broken": """
  const rows = new Map([["ada", { id: "ada", points: 100 }]]);
  const repo = { get: (id) => (rows.has(id) ? { ...rows.get(id) } : null), save: (a) => rows.set(a.id, { ...a }) };
  function transfer(fromId, toId, points) {
    const from = repo.get(fromId);
    from.points -= points;
    repo.save(from);
    const to = repo.get(toId);
    if (!to) throw new Error("Unknown account " + toId);
    to.points += points;
    repo.save(to);
  }
  try { transfer("ada", "zoe", 30); } catch (e) { console.log(e.message); }
  console.log("ada", repo.get("ada").points);
 """,
 "fixed": """
  const rows = new Map([["ada", { id: "ada", points: 100 }]]);
  const repo = { get: (id) => (rows.has(id) ? { ...rows.get(id) } : null), save: (a) => rows.set(a.id, { ...a }) };
  function transfer(fromId, toId, points) {
    const from = repo.get(fromId);
    const to = repo.get(toId);
    if (!to) throw new Error("Unknown account " + toId);
    from.points -= points;
    to.points += points;
    repo.save(from);
    repo.save(to);
  }
  try { transfer("ada", "zoe", 30); } catch (e) { console.log(e.message); }
  console.log("ada", repo.get("ada").points);
 """,
 "hints": ["When is Ada's new balance saved, compared with the check for zoe?", "The save happens before validation finishes.", "Validate everything first, then save (or use a transaction)."],
 "tests": [{"name": "Failed transfer changes nothing", "kind": "output", "expect": ["Unknown account zoe", "ada 100"]}],
 "rootCause": "The service saved the sender's new balance before checking that the receiver existed, so a failed transfer left half its changes behind.",
 "prevention": ["Check all rules before writing anything.", "Use database transactions for multi-step writes.", "Test failure paths and assert that data is unchanged."]}

# ------------------------------------------------------------------ Lesson 134
L134 = {
 "number": 134,
 "openingQuestion": "A function that creates its own database connection, clock and email client is hard to test and impossible to reuse. What if it received them instead?",
 "objective": "Apply dependency injection: pass collaborators in through parameters or constructors, compose the application in one place, swap real implementations for fakes in tests, and avoid hidden globals.",
 "prerequisites": ["lesson-133", "lesson-119"], "estimatedMinutes": 50, "skills": ["engineering-patterns", "dependency-injection"],
 "starter": {"code": "function createGreeter({ clock }) {\n  return { greet: (name) => (clock().getHours() < 12 ? \"Good morning, \" : \"Good afternoon, \") + name };\n}\nconst fixedMorning = () => new Date(2026, 0, 5, 9, 0);\nconst fixedAfternoon = () => new Date(2026, 0, 5, 15, 0);\nconsole.log(createGreeter({ clock: fixedMorning }).greet(\"Ada\"));\nconsole.log(createGreeter({ clock: fixedAfternoon }).greet(\"Ada\"));\n",
  "note": PAT_NOTE},
 "beginner": [
  "A **dependency** is anything your code needs to do its job: a repository, a clock, a random number source, an HTTP client.",
  "**Dependency injection** means your code receives its dependencies instead of creating or importing them itself: `createService({ repo, clock })`.",
  "Injected dependencies can be swapped: the real database in production, an in-memory one in tests; the real clock in production, a fixed date in tests.",
  "The **composition root** is the one place (often `main.js` or `app.js`) where real objects are created and wired together."
 ],
 "professional": [
  "Prefer injecting through factory parameters or constructors. Avoid service locators and global singletons, which hide what a module needs.",
  "Inject *time*, *randomness*, *ids* and *environment* too: they are the most common reasons tests are flaky.",
  "Depend on the smallest interface you need (`{ send }`), not a whole SDK. That keeps fakes tiny and makes replacements easy.",
  "You rarely need a DI container in JavaScript. Plain functions and objects are enough until the wiring itself becomes large."
 ],
 "definitions": [
  {"term": "Dependency", "definition": "Something a piece of code needs from outside to do its work."},
  {"term": "Dependency injection", "definition": "Passing dependencies into code instead of having the code create or look them up."},
  {"term": "Composition root", "definition": "The single place where the application's real objects are created and connected."},
  {"term": "Fake", "definition": "A simple working implementation used in tests in place of a real dependency."},
  {"term": "Hidden dependency", "definition": "A dependency used through a global or import that the caller cannot see or replace."}
 ],
 "visual": {"object": "object-091", "title": "Mock and fixture laboratory", "caption": "Replace a real dependency with a fake and see which calls the code makes."},
 "examples": [
  EX("hidden", "Hidden dependencies make tests flaky", "A function that reads the real clock gives different answers on different days.", """
    function isLateHidden(deadline) {
      return new Date() > new Date(deadline);          // hidden dependency: the real clock
    }
    function isLate(deadline, now = () => new Date()) {
      return now() > new Date(deadline);               // injected, with a sensible default
    }
    const fixed = () => new Date("2026-03-10T12:00:00Z");
    console.log("injected, before:", isLate("2026-03-11T00:00:00Z", fixed));
    console.log("injected, after:", isLate("2026-03-09T00:00:00Z", fixed));
    console.log("hidden result depends on today:", typeof isLateHidden("2026-03-11T00:00:00Z"));
   """, ["injected, before: false", "injected, after: true", "hidden result depends on today: boolean"], ["Writing a test that passes until the date in it is reached."], "Inject the clock into a function that formats 'x days ago'.", ["dependency injection", "clocks"], "patterns", "deadlines", difficulty="intermediate"),
  EX("constructor", "Injecting through a factory", "The service lists its needs in its parameter list.", """
    function createSignupService({ users, mailer, ids }) {
      return {
        signUp(email) {
          if (users.has(email)) return { ok: false, error: "already registered" };
          const id = ids();
          users.set(email, { id, email });
          mailer.send(email, "Welcome! Your id is " + id);
          return { ok: true, id };
        }
      };
    }
    const sent = [];
    const service = createSignupService({
      users: new Map(),
      mailer: { send: (to, text) => sent.push(to + " | " + text) },
      ids: (() => { let n = 100; return () => "u" + ++n; })()
    });
    console.log(service.signUp("ada@example.com"));
    console.log(service.signUp("ada@example.com"));
    console.log(sent);
   """, ["{ok: true, id: \"u101\"}", "{ok: false, error: \"already registered\"}", "[\"ada@example.com | Welcome! Your id is u101\"]"], ["Calling crypto.randomUUID() inside the service, so ids cannot be predicted in tests."], "Add a clock dependency and store a createdAt date.", ["dependency injection", "fakes"], "patterns", "sign-up", difficulty="intermediate"),
  EX("root", "A composition root", "All real wiring happens in one function.", """
    async function createApp(env) {
      const db = academy.db();
      await db.exec("CREATE TABLE notes (id INTEGER PRIMARY KEY, text TEXT)");
      const notesRepo = {
        add: async (text) => (await db.run("INSERT INTO notes (text) VALUES (?)", [text])).lastID,
        all: async () => (await db.all("SELECT text FROM notes")).map((r) => r.text)
      };
      const logger = env.quiet ? { info() {} } : { info: (m) => console.log("[info]", m) };
      const notesService = {
        async add(text) { if (!text.trim()) throw new Error("Empty note"); const id = await notesRepo.add(text.trim()); logger.info("note " + id + " added"); return id; },
        list: () => notesRepo.all()
      };
      return { notesService };
    }
    (async () => {
      const app = await createApp({ quiet: false });
      await app.notesService.add("Buy chalk");
      await app.notesService.add("  Book room ");
      console.log(await app.notesService.list());
      const quietApp = await createApp({ quiet: true });
      await quietApp.notesService.add("silent");
      console.log(await quietApp.notesService.list());
    })();
   """, ["[info] note 1 added", "[info] note 2 added", "[\"Buy chalk\", \"Book room\"]", "[\"silent\"]"], ["Creating a database connection at import time in every module."], "Move notesService into its own factory that receives notesRepo and logger.", ["composition root", "wiring"], "patterns", "notes app", difficulty="advanced"),
  EX("fake-vs-mock", "Fakes and mocks from the academy runtime", "Use academy.fn to record calls to an injected dependency.", """
    function createReminder({ mailer, clock }) {
      return {
        remind(bookings) {
          const soon = bookings.filter((b) => b.startsAt - clock() <= 60 * 60 * 1000 && b.startsAt > clock());
          soon.forEach((b) => mailer.send(b.email, "Starts soon: " + b.cls));
          return soon.length;
        }
      };
    }
    const send = academy.fn();
    const now = 1_000_000;
    const r = createReminder({ mailer: { send }, clock: () => now });
    const count = r.remind([
      { email: "ada@example.com", cls: "Yoga", startsAt: now + 30 * 60 * 1000 },
      { email: "sam@example.com", cls: "Spin", startsAt: now + 3 * 60 * 60 * 1000 },
      { email: "zoe@example.com", cls: "Core", startsAt: now - 1 }
    ]);
    console.log("reminded", count);
    console.log(send.calls);
   """, ["reminded 1", "[[\"ada@example.com\", \"Starts soon: Yoga\"]]"], ["Sending real emails from a test because the mailer was imported, not injected."], "Add a test that no email is sent when the list is empty.", ["mocks", "fakes", "dependency injection"], "patterns", "reminders", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "random-coupon", "title": "The untestable coupon", "objective": "Inject randomness so a test can predict the result.",
   "starter": """
    function makeCoupon(prefix, random = Math.random) {
      return prefix + "-" + Math.floor(random() * 9000 + 1000);
    }
    const coupon = makeCoupon("SPRING");
    console.log(coupon.length, coupon.startsWith("SPRING-"));
   """,
   "prediction": {"question": "What is printed?", "options": ["11 true", "10 true", "A different number each run", "11 false"], "answer": 0, "explanation": "The number is always four digits (1000–9999), so the length is always 11 even though the digits change."},
   "instructions": ["Predict, then run.", "Pass a fake random function that returns 0.5, and print the coupon itself.", "Press **Run Tests**."],
   "sampleInput": "random = 0.5", "expectedOutput": "SPRING-5500",
   "hints": ["makeCoupon already accepts random.", "makeCoupon(\"SPRING\", () => 0.5)", "0.5 * 9000 + 1000 = 5500."],
   "solution": """
    function makeCoupon(prefix, random = Math.random) {
      return prefix + "-" + Math.floor(random() * 9000 + 1000);
    }
    const coupon = makeCoupon("SPRING", () => 0.5);
    console.log(coupon);
   """,
   "tests": [{"name": "Predictable coupon", "kind": "output", "expect": ["SPRING-5500"]}, {"name": "Lowest value", "kind": "value", "expr": "makeCoupon(\"X\", () => 0)", "expect": "X-1000"}]},
  {"type": "B", "slug": "inject-repo", "title": "Inject the storage", "objective": "Refactor a service that creates its own storage so the storage is injected.",
   "starter": """
    // Refactor createCounterService so it receives { store } where store has get(key) and set(key, value).
    // increment(key) adds 1 (missing keys start at 0) and returns the new value.
    function createCounterService() {
      const store = new Map();        // hidden dependency
      return { increment: (key) => { const n = (store.get(key) ?? 0) + 1; store.set(key, n); return n; } };
    }
    const shared = new Map([["visits", 41]]);
    const service = createCounterService({ store: shared });
    console.log(service.increment("visits"));
    console.log(service.increment("signups"));
    console.log(shared.get("visits"), shared.get("signups"));
   """,
   "instructions": ["Change `createCounterService` to use the injected store.", "Press **Run Tests**."],
   "sampleInput": "a shared Map", "expectedOutput": "42\n1\n42 1",
   "hints": ["Destructure { store } from the parameter.", "Remove the new Map() line.", "function createCounterService({ store }) { ... }"],
   "solution": """
    function createCounterService({ store }) {
      return { increment: (key) => { const n = (store.get(key) ?? 0) + 1; store.set(key, n); return n; } };
    }
    const shared = new Map([["visits", 41]]);
    const service = createCounterService({ store: shared });
    console.log(service.increment("visits"));
    console.log(service.increment("signups"));
    console.log(shared.get("visits"), shared.get("signups"));
   """,
   "tests": [{"name": "Uses the injected store", "kind": "output", "expect": ["42", "1", "42 1"]},
             {"name": "Works with any get/set object", "kind": "value", "expr": "(() => { const o = {}; const s = { get: (k) => o[k], set: (k, v) => { o[k] = v; } }; createCounterService({ store: s }).increment(\"a\"); return o.a; })()", "expect": 1}]},
  {"type": "C", "slug": "subscription-renewal", "title": "A renewal job with injected dependencies", "objective": "Write a job that depends only on injected repository, billing, mailer and clock, and test it with fakes.",
   "starter": """
    // createRenewalJob({ subscriptions, billing, mailer, clock }) returns run() which, for every subscription
    // returned by subscriptions.dueBefore(clock()):
    //   calls billing.charge(sub.customer, sub.priceCents) -> { ok: true } or { ok: false, reason }
    //   on success: subscriptions.extend(sub.id) and mailer.send(sub.customer, "Renewed")
    //   on failure: mailer.send(sub.customer, "Payment failed: " + reason)
    // run() returns { renewed: <count>, failed: <count> }.
    const now = Date.UTC(2026, 5, 1);
    const subs = [{ id: 1, customer: "ada", priceCents: 900, renewsAt: now - 1 }, { id: 2, customer: "sam", priceCents: 900, renewsAt: now - 1 }, { id: 3, customer: "zoe", priceCents: 900, renewsAt: now + 1 }];
    const extended = [], mail = [];
    const job = createRenewalJob({
      subscriptions: { dueBefore: (t) => subs.filter((s) => s.renewsAt <= t), extend: (id) => extended.push(id) },
      billing: { charge: (c) => (c === "sam" ? { ok: false, reason: "card expired" } : { ok: true }) },
      mailer: { send: (to, text) => mail.push(to + ": " + text) },
      clock: () => now
    });
    console.log(job.run());
    console.log(extended, mail);
   """,
   "instructions": ["Write `createRenewalJob`.", "Do not use Date.now() or any global inside it.", "Press **Run Tests**."],
   "sampleInput": "three subscriptions", "expectedOutput": "{renewed: 1, failed: 1}\n[1] [\"ada: Renewed\", \"sam: Payment failed: card expired\"]",
   "hints": ["Destructure all four dependencies.", "Loop over subscriptions.dueBefore(clock()).", "Count renewed and failed in two variables."],
   "solution": """
    function createRenewalJob({ subscriptions, billing, mailer, clock }) {
      return {
        run() {
          let renewed = 0, failed = 0;
          for (const sub of subscriptions.dueBefore(clock())) {
            const result = billing.charge(sub.customer, sub.priceCents);
            if (result.ok) { subscriptions.extend(sub.id); mailer.send(sub.customer, "Renewed"); renewed++; }
            else { mailer.send(sub.customer, "Payment failed: " + result.reason); failed++; }
          }
          return { renewed, failed };
        }
      };
    }
    const now = Date.UTC(2026, 5, 1);
    const subs = [{ id: 1, customer: "ada", priceCents: 900, renewsAt: now - 1 }, { id: 2, customer: "sam", priceCents: 900, renewsAt: now - 1 }, { id: 3, customer: "zoe", priceCents: 900, renewsAt: now + 1 }];
    const extended = [], mail = [];
    const job = createRenewalJob({
      subscriptions: { dueBefore: (t) => subs.filter((s) => s.renewsAt <= t), extend: (id) => extended.push(id) },
      billing: { charge: (c) => (c === "sam" ? { ok: false, reason: "card expired" } : { ok: true }) },
      mailer: { send: (to, text) => mail.push(to + ": " + text) },
      clock: () => now
    });
    console.log(job.run());
    console.log(extended, mail);
   """,
   "tests": [{"name": "Renews and reports", "kind": "output", "expect": ["{renewed: 1, failed: 1}", "[1] [\"ada: Renewed\", \"sam: Payment failed: card expired\"]"]},
             {"name": "Uses the injected clock", "kind": "value", "expr": "(() => { let asked; const j = createRenewalJob({ subscriptions: { dueBefore: (t) => { asked = t; return []; }, extend() {} }, billing: {}, mailer: {}, clock: () => 42 }); j.run(); return asked; })()", "expect": 42},
             {"name": "No global clock", "kind": "check", "code": "return !/Date\\.now\\(\\)/.test(__jspa.source);"}]}
 ],
 "prediction": {"code": "const make = ({ now }) => () => now() + 1;\nconst f = make({ now: () => 10 });\nconsole.log(f(), f());\n", "question": "What is printed?", "options": ["11 12", "11 11", "10 11", "NaN NaN"], "answer": 1, "explanation": "The injected clock always returns 10, so both calls give 11."},
 "debugging": "debug-134",
 "scenario": {"title": "A test suite that failed every January", "text": "A team's invoice tests failed every new year because the code called new Date() inside the due-date function. After injecting a clock, each test sets the exact date it needs, including leap years and the 31st of the month, and the suite has not failed on a date change since.", "code": "const datesTested = [\"2028-02-29\", \"2026-01-31\", \"2026-12-31\"];\nconsole.log(datesTested.length + \" fixed dates under test\");\n"},
 "quiz": [
  Q("q-134-1", "Concept", "What is dependency injection?", ["Importing every module", "Passing a piece of code the things it needs instead of having it create them", "Adding packages with npm", "Using eval"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-134-2", "Concept", "Which is most often a hidden dependency that makes tests flaky?", ["A constant", "The current time", "A pure function", "A string"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-134-3", "Concept", "What is the composition root?", ["The first file in node_modules", "The one place where real objects are created and wired together", "The root DOM node", "The database"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-134-4", "Compare two solutions", "createMailer() inside the service, or { mailer } passed to it?", ["Inside", "Passed in", "A global variable", "Both"], 1, ["Hard to replace.", "Correct.", "Hidden.", "No."]),
  Q("q-134-5", "Concept", "Why depend on { send } instead of a full email SDK?", ["Fewer imports", "The fake is tiny and the real implementation can change", "It is faster", "SDKs are insecure"], 1, ["Not the reason.", "Correct.", "No.", "No."]),
  Q("q-134-6", "Identify the bug", "A test sends real emails. The most likely cause?", ["Wrong assertion", "The service imports the real mailer instead of receiving one", "Network is fast", "The test is async"], 1, ["No.", "Correct.", "No.", "No."])
 ],
 "summary": ["Pass dependencies in; do not create them inside.", "Inject time, randomness and ids too.", "Wire real objects in one composition root.", "Swap in fakes and mocks for tests."],
 "relatedProject": "project-58", "next": "lesson-135",
 "prompts": PR("dependency injection", "Explain dependency injection using a chef who is handed ingredients versus one who goes shopping, as the analogy.", "Give me four functions and ask which hidden dependencies they have.", "My tests break depending on the date and time.", "Give me three services to refactor so their dependencies are injected.", "Review my modules for hidden dependencies, globals and wiring scattered across files.")
}
D134 = {"id": "debug-134", "slug": "default-ignored", "lesson": "lesson-134", "level": 6, "category": "Patterns", "title": "The test clock is ignored", "env": "worker",
 "problem": "The test passes a fixed clock for 1 March, but the invoice is dated from a different clock and the due date is wrong.",
 "reproduce": ["Press **Run Code**.", "Print the date the service uses.", "Check which clock createInvoices reads."],
 "expected": "due 2026-03-31", "actual": "due 2026-01-31",
 "broken": """
  const defaultClock = () => new Date("2026-01-01T00:00:00Z");
  function createInvoices(deps = {}) {
    const clock = defaultClock;
    return { dueDate: () => { const d = clock(); d.setUTCDate(d.getUTCDate() + 30); return d.toISOString().slice(0, 10); } };
  }
  const invoices = createInvoices({ clock: () => new Date("2026-03-01T00:00:00Z") });
  console.log("due " + invoices.dueDate());
 """,
 "fixed": """
  const defaultClock = () => new Date("2026-01-01T00:00:00Z");
  function createInvoices(deps = {}) {
    const clock = deps.clock ?? defaultClock;
    return { dueDate: () => { const d = clock(); d.setUTCDate(d.getUTCDate() + 30); return d.toISOString().slice(0, 10); } };
  }
  const invoices = createInvoices({ clock: () => new Date("2026-03-01T00:00:00Z") });
  console.log("due " + invoices.dueDate());
 """,
 "hints": ["Does createInvoices read deps at all?", "It always uses defaultClock.", "Use deps.clock ?? defaultClock."],
 "tests": [{"name": "Uses the injected clock", "kind": "output", "expect": ["due 2026-03-31"]}],
 "rootCause": "The factory accepted dependencies but never read them, so the default clock was always used.",
 "prevention": ["Destructure dependencies with defaults in the parameter list.", "Test that each injected dependency is actually used.", "Avoid module-level defaults that hide what is used."]}

# ------------------------------------------------------------------ Lesson 135
L135 = {
 "number": 135,
 "openingQuestion": "In production something always fails: a network call, a bad record, a full disk. How do you stop one failure from taking down the whole application, and recover gracefully?",
 "objective": "Design for failure: draw error boundaries around features, classify errors as expected or unexpected, recover with retries, fallbacks and circuit breakers, and report errors with useful context.",
 "prerequisites": ["lesson-134", "lesson-085"], "estimatedMinutes": 55, "skills": ["engineering-patterns", "failure-recovery"],
 "starter": {"code": "const widgets = [\n  { name: \"schedule\", render: () => \"6 classes today\" },\n  { name: \"weather\", render: () => { throw new Error(\"API timeout\"); } },\n  { name: \"news\", render: () => \"Studio closed on Monday\" }\n];\nfor (const w of widgets) {\n  try { console.log(w.name + \": \" + w.render()); }\n  catch (e) { console.log(w.name + \": unavailable (\" + e.message + \")\"); }\n}\n",
  "note": PAT_NOTE},
 "beginner": [
  "An **error boundary** is a place where you catch errors from one part of the application so the rest keeps working. One broken widget should not blank the whole dashboard.",
  "Some errors are **expected** (invalid input, not found, network timeout) and should be handled with a clear message. Others are **unexpected** (bugs) and should be reported and fixed.",
  "**Recovery** options include trying again (retry), using a sensible default or cached value (fallback), and showing the user what still works.",
  "Never hide errors silently. Even when you recover, record what happened so someone can investigate."
 ],
 "professional": [
  "Retry only **transient** failures (timeouts, 503) and only **idempotent** operations, with backoff and a limit. Retrying a 400 or a payment can make things worse.",
  "A **circuit breaker** stops calling a dependency that keeps failing, fails fast for a cool-down period, then lets a test request through. It protects both sides.",
  "Use timeouts on every external call; a call that never answers is worse than one that fails.",
  "Report errors with context (operation, ids, attempt, user-safe message) to logging or monitoring, and show users a calm message with a next step, never a stack trace."
 ],
 "definitions": [
  {"term": "Error boundary", "definition": "A point where errors from one part of a system are caught so other parts keep working."},
  {"term": "Transient failure", "definition": "A failure likely to succeed if tried again later, such as a timeout."},
  {"term": "Fallback", "definition": "A safe alternative result used when the normal one fails."},
  {"term": "Circuit breaker", "definition": "A wrapper that stops calling a failing dependency for a while and fails fast instead."},
  {"term": "Graceful degradation", "definition": "Keeping core features working while optional ones are unavailable."}
 ],
 "visual": {"object": "object-069", "title": "Retry and backoff explorer", "caption": "Watch retries, backoff and give-up limits handle transient failures."},
 "examples": [
  EX("boundary", "A boundary per feature", "Wrap each feature so its failure becomes a fallback and a report.", """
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
   """, ["[\"Ada Park\", \"Bookings are unavailable right now\", \"\"]", "[\"bookings: Error\", \"offers: SyntaxError\"]"], ["Wrapping the whole page in one try/catch, so any failure blanks everything."], "Make the boundary async so it also catches rejected promises.", ["error boundaries", "graceful degradation"], "patterns", "dashboard", difficulty="intermediate"),
  EX("classify", "Expected versus unexpected errors", "Expected errors become clear messages; unexpected ones are reported as bugs.", """
    class AppError extends Error { constructor(message, status) { super(message); this.status = status; } }
    function respond(fn) {
      try { return { status: 200, body: fn() }; }
      catch (e) {
        if (e instanceof AppError) return { status: e.status, body: { error: e.message } };
        console.log("REPORT bug:", e.constructor.name);
        return { status: 500, body: { error: "Something went wrong. Please try again." } };
      }
    }
    console.log(respond(() => "ok"));
    console.log(respond(() => { throw new AppError("Class is full", 409); }));
    console.log(respond(() => null.name));
   """, ["{status: 200, body: \"ok\"}", "{status: 409, body: {error: \"Class is full\"}}", "REPORT bug: TypeError", "{status: 500, body: {error: \"Something went wrong. Please try again.\"}}"], ["Showing users the raw TypeError message from a bug."], "Add a NotFound subclass with status 404.", ["error classification", "AppError"], "patterns", "REST API", difficulty="intermediate"),
  EX("retry", "Retry transient failures with backoff", "The practice API's flaky endpoint fails twice, then succeeds.", """
    const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
    async function withRetry(fn, { attempts = 3, baseMs = 20 } = {}) {
      for (let i = 1; ; i++) {
        try { return await fn(i); }
        catch (e) {
          const transient = e.status === 503 || e.name === "TypeError";
          if (!transient || i >= attempts) throw e;
          console.log("attempt " + i + " failed (" + e.status + "), waiting " + baseMs * 2 ** (i - 1) + " ms");
          await sleep(baseMs * 2 ** (i - 1));
        }
      }
    }
    async function getFlaky() {
      const res = await fetch("https://api.example.com/flaky?key=lesson135&fails=2");
      if (!res.ok) throw Object.assign(new Error("HTTP " + res.status), { status: res.status });
      return res.json();
    }
    withRetry(getFlaky).then((data) => console.log("ok on attempt", data.attempt)).catch((e) => console.log("gave up:", e.message));
   """, ["attempt 1 failed (503), waiting 20 ms", "attempt 2 failed (503), waiting 40 ms", "ok on attempt 3"], ["Retrying every error, including 400 Bad Request, and never giving up."], "Set fails=5 and see the retry give up after three attempts.", ["retry", "backoff", "transient failures"], "patterns", "network client", difficulty="advanced"),
  EX("breaker", "A circuit breaker", "After three failures the breaker opens and fails fast until the cool-down ends.", """
    function createBreaker(fn, { threshold = 3, coolDown = 1000, clock = Date.now } = {}) {
      let failures = 0, openedAt = null;
      return function call(...args) {
        if (openedAt !== null) {
          if (clock() - openedAt < coolDown) return "fast fail (open)";
          openedAt = null;                       // half-open: let one try through
        }
        try { const r = fn(...args); failures = 0; return r; }
        catch (e) { failures++; if (failures >= threshold) openedAt = clock(); return "failed: " + e.message; }
      };
    }
    let t = 0, healthy = false;
    const service = () => { if (!healthy) throw new Error("503"); return "ok"; };
    const call = createBreaker(service, { clock: () => t });
    for (let i = 0; i < 5; i++) console.log("t=" + t, call());
    t = 1500; healthy = true;
    console.log("t=" + t, call());
   """, ["t=0 failed: 503", "t=0 failed: 503", "t=0 failed: 503", "t=0 fast fail (open)", "t=0 fast fail (open)", "t=1500 ok"], ["Hammering a struggling service with retries from every user at once."], "Add a state() method that returns closed, open or half-open.", ["circuit breaker", "resilience"], "patterns", "service client", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "one-bad-row", "title": "One bad row stops the import", "objective": "Move the try/catch so one bad record does not stop the rest.",
   "starter": """
    const lines = ["{\\"name\\":\\"Ada\\"}", "{oops}", "{\\"name\\":\\"Sam\\"}"];
    const imported = [];
    try {
      for (const line of lines) imported.push(JSON.parse(line).name);
    } catch (e) {
      console.log("import failed");
    }
    console.log(imported);
   """,
   "prediction": {"question": "What is printed?", "options": ["[\"Ada\", \"Sam\"]", "import failed, then [\"Ada\"]", "[\"Ada\"]", "import failed, then []"], "answer": 1, "explanation": "The error on line 2 leaves the loop, so Sam is never imported."},
   "instructions": ["Predict, then run.", "Put the try/catch inside the loop and print `skipped line <n>` (1-based) for each bad line.", "Press **Run Tests**."],
   "sampleInput": "three lines", "expectedOutput": "skipped line 2\n[\"Ada\", \"Sam\"]",
   "hints": ["The boundary should be around one line, not the whole loop.", "Use lines.forEach((line, i) => ...) to know the number.", "console.log(\"skipped line \" + (i + 1))"],
   "solution": """
    const lines = ["{\\"name\\":\\"Ada\\"}", "{oops}", "{\\"name\\":\\"Sam\\"}"];
    const imported = [];
    lines.forEach((line, i) => {
      try { imported.push(JSON.parse(line).name); }
      catch (e) { console.log("skipped line " + (i + 1)); }
    });
    console.log(imported);
   """,
   "tests": [{"name": "Bad line skipped", "kind": "output", "expect": ["skipped line 2", "[\"Ada\", \"Sam\"]"]}]},
  {"type": "B", "slug": "fallback-cache", "title": "Fall back to the last good value", "objective": "Return cached data with a stale flag when a fetch fails.",
   "starter": """
    // createPriceClient(fetchPrice) returns async get(sku):
    //   on success: remember the price and return { price, stale: false }
    //   on failure: if a price was remembered, return { price: <remembered>, stale: true }; otherwise rethrow the error
    let up = true;
    const fetchPrice = async (sku) => { if (!up) throw new Error("timeout"); return sku === "lamp" ? 30 : 99; };
    const client = createPriceClient(fetchPrice);
    (async () => {
      console.log(await client.get("lamp"));
      up = false;
      console.log(await client.get("lamp"));
      try { await client.get("desk"); } catch (e) { console.log("error:", e.message); }
    })().catch((e) => console.log(e.message));
   """,
   "instructions": ["Write `createPriceClient(fetchPrice)`.", "Press **Run Tests**."],
   "sampleInput": "one success, then failures", "expectedOutput": "{price: 30, stale: false}\n{price: 30, stale: true}\nerror: timeout",
   "hints": ["Keep a Map of sku -> last price.", "try { const price = await fetchPrice(sku); ... } catch (e) { ... }", "if (cache.has(sku)) return { price: cache.get(sku), stale: true }; throw e;"],
   "solution": """
    function createPriceClient(fetchPrice) {
      const cache = new Map();
      return {
        async get(sku) {
          try { const price = await fetchPrice(sku); cache.set(sku, price); return { price, stale: false }; }
          catch (e) { if (cache.has(sku)) return { price: cache.get(sku), stale: true }; throw e; }
        }
      };
    }
    let up = true;
    const fetchPrice = async (sku) => { if (!up) throw new Error("timeout"); return sku === "lamp" ? 30 : 99; };
    const client = createPriceClient(fetchPrice);
    (async () => {
      console.log(await client.get("lamp"));
      up = false;
      console.log(await client.get("lamp"));
      try { await client.get("desk"); } catch (e) { console.log("error:", e.message); }
    })();
   """,
   "tests": [{"name": "Fresh, stale and error", "kind": "output", "expect": ["{price: 30, stale: false}", "{price: 30, stale: true}", "error: timeout"]}]},
  {"type": "C", "slug": "resilient-call", "title": "A resilient call helper", "objective": "Combine a timeout, limited retries for transient errors and a fallback in one helper.",
   "starter": """
    // resilientCall(fn, { attempts, timeoutMs, fallback, isTransient }) -> Promise
    //   Each attempt calls fn() and races it against a timeout that rejects with Error("timeout").
    //   If an attempt fails with an error for which isTransient(err) is true and attempts remain, try again.
    //   If all attempts fail, or a non-transient error happens: resolve with fallback when it is not undefined,
    //   otherwise reject with the last error.
    //   Resolves with { value, attempts: <number of attempts used>, fallback: <true if fallback used> }.
    const isTransient = (e) => e.message === "timeout" || e.message === "503";
    let n = 0;
    const sometimes = () => (++n < 3 ? Promise.reject(new Error("503")) : Promise.resolve("data"));
    const never = () => new Promise(() => {});
    const bad = () => Promise.reject(new Error("400"));
    (async () => {
      console.log(await resilientCall(sometimes, { attempts: 3, timeoutMs: 50, isTransient }));
      console.log(await resilientCall(never, { attempts: 2, timeoutMs: 20, fallback: [], isTransient }));
      console.log(await resilientCall(bad, { attempts: 3, timeoutMs: 50, fallback: "cached", isTransient }));
      try { await resilientCall(bad, { attempts: 3, timeoutMs: 50, isTransient }); } catch (e) { console.log("rejected:", e.message); }
    })().catch((e) => console.log(e.message));
   """,
   "instructions": ["Write `resilientCall`.", "Clear each timeout timer when the attempt settles.", "Press **Run Tests**."],
   "sampleInput": "four calls", "expectedOutput": "{value: \"data\", attempts: 3, fallback: false}\n{value: [], attempts: 2, fallback: true}\n{value: \"cached\", attempts: 1, fallback: true}\nrejected: 400",
   "hints": ["Write a withTimeout(promise, ms) helper using Promise.race and clearTimeout in finally.", "Loop i from 1 to attempts; break out on non-transient errors.", "After the loop, use the fallback or throw the last error."],
   "solution": """
    function withTimeout(promise, ms) {
      let timer;
      const timeout = new Promise((_, reject) => { timer = setTimeout(() => reject(new Error("timeout")), ms); });
      return Promise.race([promise, timeout]).finally(() => clearTimeout(timer));
    }
    async function resilientCall(fn, { attempts = 1, timeoutMs = 1000, fallback, isTransient = () => false } = {}) {
      let lastError, used = 0;
      for (let i = 1; i <= attempts; i++) {
        used = i;
        try { return { value: await withTimeout(fn(), timeoutMs), attempts: i, fallback: false }; }
        catch (e) { lastError = e; if (!isTransient(e)) break; }
      }
      if (fallback !== undefined) return { value: fallback, attempts: used, fallback: true };
      throw lastError;
    }
    const isTransient = (e) => e.message === "timeout" || e.message === "503";
    let n = 0;
    const sometimes = () => (++n < 3 ? Promise.reject(new Error("503")) : Promise.resolve("data"));
    const never = () => new Promise(() => {});
    const bad = () => Promise.reject(new Error("400"));
    (async () => {
      console.log(await resilientCall(sometimes, { attempts: 3, timeoutMs: 50, isTransient }));
      console.log(await resilientCall(never, { attempts: 2, timeoutMs: 20, fallback: [], isTransient }));
      console.log(await resilientCall(bad, { attempts: 3, timeoutMs: 50, fallback: "cached", isTransient }));
      try { await resilientCall(bad, { attempts: 3, timeoutMs: 50, isTransient }); } catch (e) { console.log("rejected:", e.message); }
    })();
   """,
   "tests": [{"name": "Retries, times out and falls back", "kind": "output", "expect": ["{value: \"data\", attempts: 3, fallback: false}", "{value: [], attempts: 2, fallback: true}", "{value: \"cached\", attempts: 1, fallback: true}", "rejected: 400"]}]}
 ],
 "prediction": {"code": "function safe(fn, fallback) { try { return fn(); } catch { return fallback; } }\nconsole.log(safe(() => JSON.parse(\"[1,2]\").length, 0), safe(() => JSON.parse(\"oops\"), 0));\n", "question": "What is printed?", "options": ["2 0", "2 undefined", "0 0", "An error"], "answer": 0, "explanation": "The first parse succeeds (length 2); the second throws and the fallback 0 is returned."},
 "debugging": "debug-135",
 "scenario": {"title": "A dashboard that survives an outage", "text": "When a weather provider went down for an hour, a studio's dashboard used to show a blank page. After adding a boundary around each widget, a two-second timeout and a cached fallback, the schedule and bookings stayed usable, the weather card said 'Weather unavailable, last updated 09:00', and the error report named the provider and the time it failed.", "code": "const widgets = 5, failed = 1;\nconsole.log((widgets - failed) + \" of \" + widgets + \" widgets still working\");\n"},
 "quiz": [
  Q("q-135-1", "Concept", "What does an error boundary do?", ["Prevents all errors", "Catches errors from one part so the rest keeps working", "Logs to the console only", "Retries forever"], 1, ["Impossible.", "Correct.", "Not only.", "No."]),
  Q("q-135-2", "Concept", "Which failure should you retry?", ["400 Bad Request", "A timeout on an idempotent GET", "A validation error", "A 401"], 1, ["Will fail again.", "Correct.", "Will fail again.", "Needs sign-in, not retry."]),
  Q("q-135-3", "Concept", "What does a circuit breaker do when open?", ["Calls more often", "Fails fast without calling the dependency", "Restarts the server", "Caches forever"], 1, ["Opposite.", "Correct.", "No.", "No."]),
  Q("q-135-4", "Identify the bug", "One bad CSV line stops a 10,000-line import. Fix?", ["Bigger server", "Move the try/catch inside the loop and record skipped lines", "Remove the try/catch", "Retry the whole import"], 1, ["No.", "Correct.", "Worse.", "Same result."]),
  Q("q-135-5", "Compare two solutions", "Show users the stack trace, or a calm message plus a reported error with context?", ["Stack trace", "Calm message plus report", "Nothing", "An alert()"], 1, ["Leaks internals.", "Correct.", "Hides the failure.", "Poor UX."]),
  Q("q-135-6", "Concept", "Why add a timeout to external calls?", ["Speed", "A call that never answers blocks the feature forever", "To use less memory", "It is required by fetch"], 1, ["Not exactly.", "Correct.", "No.", "No."])
 ],
 "summary": ["Draw error boundaries around features.", "Handle expected errors clearly; report unexpected ones.", "Retry only transient failures, with backoff and limits.", "Use timeouts, fallbacks and circuit breakers to degrade gracefully."],
 "relatedProject": "project-57", "next": "lesson-136",
 "prompts": PR("error boundaries and failure recovery", "Explain error boundaries and circuit breakers using the fuses in a house as the analogy.", "Give me four failure scenarios and ask which need retry, fallback or a report.", "One failing API call makes my whole page blank.", "Give me three features to make resilient with boundaries and fallbacks.", "Review my error handling for silent catches, unbounded retries and leaked internals.")
}
D135 = {"id": "debug-135", "slug": "retry-everything", "lesson": "lesson-135", "level": 6, "category": "Resilience", "title": "A bad request is retried three times", "env": "worker",
 "problem": "Sending an invalid order is retried three times and takes far longer to fail than it should. Invalid input will never succeed.",
 "reproduce": ["Press **Run Code**.", "Count the attempts for the invalid order.", "Look at which errors the retry loop treats as retryable."],
 "expected": "attempts: 1\nfailed: 400", "actual": "attempts: 3\nfailed: 400",
 "broken": """
  let attempts = 0;
  const send = async () => { attempts++; throw Object.assign(new Error("400"), { status: 400 }); };
  async function withRetry(fn, max = 3) {
    for (let i = 1; ; i++) {
      try { return await fn(); }
      catch (e) { if (i >= max) throw e; }
    }
  }
  withRetry(send).catch((e) => { console.log("attempts: " + attempts); console.log("failed: " + e.message); });
 """,
 "fixed": """
  let attempts = 0;
  const send = async () => { attempts++; throw Object.assign(new Error("400"), { status: 400 }); };
  const transient = (e) => e.status === 503 || e.status === 429 || e.message === "timeout";
  async function withRetry(fn, max = 3) {
    for (let i = 1; ; i++) {
      try { return await fn(); }
      catch (e) { if (!transient(e) || i >= max) throw e; }
    }
  }
  withRetry(send).catch((e) => { console.log("attempts: " + attempts); console.log("failed: " + e.message); });
 """,
 "hints": ["Will a 400 ever succeed on a retry?", "The loop retries every error.", "Only retry transient errors (503, 429, timeouts)."],
 "tests": [{"name": "No retry for client errors", "kind": "output", "expect": ["attempts: 1", "failed: 400"]}],
 "rootCause": "The retry loop treated every error as retryable, including a 400 that can never succeed, wasting time and load.",
 "prevention": ["Classify errors as transient or permanent.", "Retry only transient failures of idempotent operations.", "Test the retry policy with both kinds of error."]}

if __name__ == "__main__":
    for L in (L131, L132, L133, L134, L135): write_lesson(L)
    for D in (D131, D132, D133, D134, D135): write_debug(D)
    print("module 27 written")
