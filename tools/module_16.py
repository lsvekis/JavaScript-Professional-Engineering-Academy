"""Module 16 · Asynchronous Programming (Lessons 76–80)."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR

# ------------------------------------------------------------------ Lesson 76
L76 = {
 "number": 76,
 "openingQuestion": "A page asks a server for your profile and the answer takes half a second. Should everything on the page freeze while it waits?",
 "objective": "Explain the difference between synchronous and asynchronous code, predict the order of output when work is scheduled for later, and recognise code that blocks the page.",
 "prerequisites": ["lesson-050", "lesson-056"], "estimatedMinutes": 40, "skills": ["async", "execution-order"],
 "starter": {"code": "console.log(\"1. Order placed\");\nsetTimeout(() => console.log(\"3. Confirmation email sent\"), 100);\nconsole.log(\"2. Thank-you page shown\");\n",
  "note": "Run it. The timer is set second but its message prints last: setTimeout schedules work for later and the program carries on."},
 "beginner": [
  "**Synchronous** code runs one line after another. Each line finishes before the next one starts, so the output follows the order of the code.",
  "Some work takes time: waiting for a server, a timer or a file. **Asynchronous** code starts that work, carries on with the next lines, and handles the result later.",
  "`setTimeout(fn, ms)` is the simplest asynchronous tool: it asks JavaScript to call `fn` after at least `ms` milliseconds. The code after it runs straight away.",
  "JavaScript runs your code on **one thread**. While a long loop runs, nothing else can happen: no clicks, no timers, no screen updates. That is called **blocking**."
 ],
 "professional": [
  "The runtime (browser or Node.js) does the waiting: timers, network and disk run outside your JavaScript, and when they finish a callback is queued. Lesson 80 shows the queues in detail.",
  "A delay is a minimum, not a promise: a 0 ms timer still waits until the current code has finished, and a busy thread delays every timer.",
  "Values produced asynchronously are not available on the next line. Code that needs them must run inside the callback, after an `await`, or in a `.then` handler (Lessons 77 to 79).",
  "Long synchronous work (big loops, heavy parsing) should be split into chunks, moved to a Web Worker (Lesson 97) or avoided, because it freezes the interface for every user."
 ],
 "definitions": [
  {"term": "Synchronous code", "definition": "Code that runs in order, each statement finishing before the next starts."},
  {"term": "Asynchronous code", "definition": "Code that starts work now and handles its result later, letting other code run in the meantime."},
  {"term": "Blocking", "definition": "Synchronous work that keeps the single JavaScript thread busy, so nothing else can run until it ends."},
  {"term": "setTimeout", "definition": "A function that schedules a callback to run after at least the given number of milliseconds."},
  {"term": "Single-threaded", "definition": "Running one piece of JavaScript at a time on one call stack."}
 ],
 "visual": {"object": "object-056", "title": "Call stack visualizer", "caption": "Watch functions being pushed onto and popped off the call stack, and see that a timer's callback only runs once the stack is empty."},
 "examples": [
  EX("order", "Sync and async output order", "Synchronous lines run first; the timer callback runs afterwards.", """
    console.log("A: start");
    setTimeout(() => console.log("C: timer finished"), 0);
    console.log("B: end of the script");
   """, ["A: start", "B: end of the script", "C: timer finished"], ["Expecting a 0 ms timer to run immediately. It still waits until the current code is finished."], "Add a second timer with 50 ms and predict where it prints.", ["setTimeout", "execution order"], "asynchronous basics", "checkout"),
  EX("not-ready", "A value that is not ready yet", "The variable is only filled in when the timer fires, so reading it straight away gives the old value.", """
    let profile = null;
    setTimeout(() => {
      profile = { name: "Ada" };
      console.log("inside the timer:", profile.name);
    }, 50);
    console.log("right after scheduling:", profile);
   """, ["right after scheduling: null", "inside the timer: Ada"], ["Using a value on the next line when it is produced asynchronously."], "Move the second console.log into the timer.", ["timing", "callbacks"], "asynchronous basics", "profile page"),
  EX("blocking", "Blocking work delays everything", "A long loop keeps the thread busy, so the 0 ms timer has to wait for it.", """
    const started = Date.now();
    setTimeout(() => console.log("timer ran after the loop:", Date.now() - started >= 30), 0);
    let total = 0;
    while (Date.now() - started < 30) total++; // about 30 ms of busy work
    console.log("loop finished:", total > 0);
   """, ["loop finished: true", "timer ran after the loop: true"], ["Running heavy loops in response to clicks, which freezes the page."], "Change 30 to 100. Does the timer order change?", ["blocking", "single thread"], "asynchronous basics", "report generator", difficulty="intermediate"),
  EX("fetch-preview", "A first network request", "fetch starts a request and the program continues; await pauses this code until the answer arrives. The academy answers requests to api.example.com with practice data.", """
    console.log("requesting user 1");
    const response = await fetch("https://api.example.com/users/1");
    const user = await response.json();
    console.log("received:", user.name, "(" + user.role + ")");
   """, ["requesting user 1", "received: Ada Park (admin)"], ["Forgetting await, which gives a Promise instead of the data."], "Request user 2 instead.", ["fetch", "await"], "asynchronous basics", "user directory", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "use-too-early", "title": "The total is always zero", "objective": "Use an asynchronously produced value at the right time.",
   "starter": """
    let total = 0;
    setTimeout(() => {
      total = 42;
    }, 20);
    console.log("Total: " + total);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Total: 42", "Total: 0", "Nothing", "It throws"], "answer": 1, "explanation": "The log runs straight away; the timer sets total 20 ms later."},
   "instructions": ["Predict, then run.", "Change the code so it prints `Total: 42`, using the value once it exists.", "Press **Run Tests**."],
   "sampleInput": "None", "expectedOutput": "Total: 42",
   "hints": ["Where is total set?", "Code that needs total must run after it is set.", "Move the console.log inside the timer callback."],
   "solution": """
    let total = 0;
    setTimeout(() => {
      total = 42;
      console.log("Total: " + total);
    }, 20);
   """,
   "tests": [{"name": "Prints Total: 42", "kind": "output", "expect": ["Total: 42"]}]},
  {"type": "B", "slug": "countdown", "title": "A three-step countdown", "objective": "Schedule several timers and predict their order.",
   "starter": """
    // Print "3", "2", "1" and then "Lift off!" with timers.
    // "3" straight away, then one line every 30 ms.
    function countdown() {
      // TODO
    }
    countdown();
   """,
   "instructions": ["Complete `countdown()` so it prints `3`, `2`, `1`, `Lift off!` in that order.", "Use setTimeout with growing delays (0, 30, 60, 90 ms) or a loop that computes them.", "Press **Run Tests**."],
   "sampleInput": "None", "expectedOutput": "3\n2\n1\nLift off!",
   "hints": ["setTimeout(() => console.log(\"2\"), 30);", "A loop: for (let i = 3; i >= 1; i--) setTimeout(() => console.log(String(i)), (3 - i) * 30);", "The last timer prints Lift off! at 90 ms."],
   "solution": """
    function countdown() {
      for (let i = 3; i >= 1; i--) {
        setTimeout(() => console.log(String(i)), (3 - i) * 30);
      }
      setTimeout(() => console.log("Lift off!"), 90);
    }
    countdown();
   """,
   "tests": [{"name": "Prints the countdown in order", "kind": "output", "expect": ["3", "2", "1", "Lift off!"]}, {"name": "Uses setTimeout", "kind": "check", "code": "return /setTimeout/.test(__jspa.source)", "expectText": "setTimeout is used"}]},
  {"type": "C", "slug": "loading-message", "title": "Loading, then the result", "objective": "Show a loading state while waiting for asynchronous data.",
   "starter": """
    // loadScore(callback) is provided: it calls callback(87) after 40 ms.
    function loadScore(callback) {
      setTimeout(() => callback(87), 40);
    }
    // Print "Loading score..." first, then "Score: 87 (pass)" when it arrives.
    // A score of 50 or more is a pass, otherwise "fail".
   """,
   "instructions": ["Call `loadScore` with a callback.", "Print `Loading score...` immediately and `Score: 87 (pass)` when the score arrives (`fail` below 50).", "Write the pass/fail rule as a function `verdict(score)` and press **Run Tests**."],
   "sampleInput": "87", "expectedOutput": "Loading score...\nScore: 87 (pass)",
   "hints": ["console.log(\"Loading score...\") goes before or after the call; either way it prints first.", "loadScore((score) => console.log(\"Score: \" + score + \" (\" + verdict(score) + \")\"));", "const verdict = (s) => (s >= 50 ? \"pass\" : \"fail\");"],
   "solution": """
    function loadScore(callback) {
      setTimeout(() => callback(87), 40);
    }
    const verdict = (score) => (score >= 50 ? "pass" : "fail");
    console.log("Loading score...");
    loadScore((score) => console.log("Score: " + score + " (" + verdict(score) + ")"));
   """,
   "tests": [{"name": "Prints loading, then the score", "kind": "output", "expect": ["Loading score...", "Score: 87 (pass)"]}, {"name": "verdict rule", "kind": "value", "expr": "[verdict(50), verdict(49)]", "expect": ["pass", "fail"]}]}
 ],
 "prediction": {"code": "console.log(\"one\");\nsetTimeout(() => console.log(\"two\"), 0);\nsetTimeout(() => console.log(\"three\"), 0);\nconsole.log(\"four\");\n", "question": "In what order are the lines printed?", "options": ["one two three four", "one four two three", "one four three two", "four one two three"], "answer": 1, "explanation": "The synchronous lines run first. Timers with the same delay run in the order they were scheduled."},
 "debugging": "debug-076",
 "scenario": {"title": "Keeping a checkout responsive", "text": "An online shop calculates shipping options from a remote service. Instead of freezing the page while waiting, it shows a loading message, lets the shopper keep editing the cart, and fills in the options when the answer arrives.", "code": "console.log(\"Calculating shipping...\");\nsetTimeout(() => console.log(\"Standard $4.99 | Express $12.50\"), 60);\nconsole.log(\"Cart is still editable\");\n"},
 "quiz": [
  Q("q-076-1", "Concept", "What does synchronous mean?", ["Code that runs later", "Each statement finishes before the next starts", "Code that runs in parallel", "Code inside a timer"], 1, ["That is asynchronous.", "Correct.", "JavaScript runs one thing at a time.", "Timer callbacks are asynchronous."]),
  Q("q-076-2", "Predict the output", "What is printed?", ["A B C", "A C B", "B A C", "C A B"], 1, ["The timer waits.", "Correct.", "A prints first.", "The timer runs last."], "console.log(\"A\");\nsetTimeout(() => console.log(\"B\"), 0);\nconsole.log(\"C\");"),
  Q("q-076-3", "Concept", "Why does a long loop freeze a page?", ["Loops are slow by design", "JavaScript runs one thing at a time on one thread", "The browser crashes", "Timers stop working forever"], 1, ["Not the reason.", "Correct.", "It does not crash.", "They run once the loop ends."]),
  Q("q-076-4", "Identify the bug", "Why does this print undefined?", ["setTimeout is misspelled", "The log runs before the timer sets data", "data is a const", "Arrow functions cannot set variables"], 1, ["It is spelled correctly.", "Correct.", "It is a let.", "They can."], "let data;\nsetTimeout(() => { data = 5; }, 10);\nconsole.log(data);"),
  Q("q-076-5", "Concept", "What does the delay in setTimeout(fn, 100) guarantee?", ["fn runs exactly 100 ms later", "fn runs at least 100 ms later", "fn runs at most 100 ms later", "fn runs 100 times"], 1, ["It can be later if the thread is busy.", "Correct.", "Never earlier.", "It runs once."]),
  Q("q-076-6", "Compare two solutions", "A button starts a heavy calculation. Which approach keeps the page responsive?", ["A bigger while loop", "Moving the work to a Web Worker or splitting it into chunks", "Calling it twice", "Using var instead of let"], 1, ["That blocks longer.", "Correct.", "Twice the blocking.", "Unrelated."])
 ],
 "summary": ["Synchronous code runs line by line; asynchronous work finishes later.", "setTimeout schedules a callback and the program continues.", "Values produced later are not available on the next line.", "Long synchronous work blocks the single JavaScript thread."],
 "relatedProject": "project-31", "next": "lesson-077",
 "prompts": PR("synchronous and asynchronous code", "Explain synchronous versus asynchronous code using a restaurant order as the analogy.", "Give me five short programs mixing console.log and setTimeout and ask me for the output order.", "My variable is still empty when I log it, although a timer sets it.", "Create three exercises about predicting the order of timers and logs.", "Review my code and point out places where I use asynchronous results too early or block the page.")
}
D76 = {"id": "debug-076", "slug": "greeting-too-early", "lesson": "lesson-076", "level": 4, "category": "Async timing", "title": "The greeting says Hello, guest", "env": "worker",
 "problem": "A page loads the user's name asynchronously and should greet them by name, but it always says \"Hello, guest\".",
 "reproduce": ["Press **Run Code**.", "Note when the greeting prints compared with when the name arrives.", "Log inside the callback."],
 "expected": "Hello, Lin", "actual": "Hello, guest",
 "broken": """
  function loadName(callback) {
    setTimeout(() => callback("Lin"), 30);
  }
  let name = "guest";
  loadName((value) => {
    name = value;
  });
  console.log("Hello, " + name);
 """,
 "fixed": """
  function loadName(callback) {
    setTimeout(() => callback("Lin"), 30);
  }
  loadName((name) => {
    console.log("Hello, " + name);
  });
 """,
 "hints": ["When does the callback run?", "The greeting is printed before the 30 ms timer fires.", "Greet inside the callback, where the name exists."],
 "tests": [{"name": "Prints Hello, Lin", "kind": "output", "expect": ["Hello, Lin"]}],
 "rootCause": "The greeting ran synchronously, before the asynchronous callback had replaced the default name.",
 "prevention": ["Use asynchronous results inside the callback, after await, or in then.", "Do not rely on a variable being updated by code that has not run yet.", "Log inside and outside callbacks to see the real order."]}

# ------------------------------------------------------------------ Lesson 77
L77 = {
 "number": 77,
 "openingQuestion": "You want the page to save a draft every few seconds, stop when the user leaves, and react once a file has finished loading. How do you tell JavaScript what to do later?",
 "objective": "Pass callbacks to timers and asynchronous functions, cancel timers with clearTimeout and clearInterval, handle errors with error-first callbacks, and recognise callback nesting problems.",
 "prerequisites": ["lesson-076", "lesson-023"], "estimatedMinutes": 45, "skills": ["async", "callbacks"],
 "starter": {"code": "let ticks = 0;\nconst id = setInterval(() => {\n  ticks++;\n  console.log(\"autosave #\" + ticks);\n  if (ticks === 3) {\n    clearInterval(id);\n    console.log(\"autosave stopped\");\n  }\n}, 20);\n",
  "note": "setInterval repeats a callback; keeping its id lets you stop it with clearInterval."},
 "beginner": [
  "A **callback** is a function you pass to other code so it can call you back later: `setTimeout(save, 1000)` calls `save` after a second.",
  "`setTimeout` and `setInterval` return an **id**. Pass it to `clearTimeout` or `clearInterval` to cancel the timer.",
  "`setInterval(fn, ms)` calls `fn` again and again until you clear it. Always plan how an interval stops.",
  "Many asynchronous functions take a callback that receives the result. A common Node.js style is **error-first**: `callback(error, result)`, with `error` null when things went well."
 ],
 "professional": [
  "Passing `save()` instead of `save` runs the function immediately and schedules its return value. Pass the function itself, or wrap it: `() => save(draft)`.",
  "Nested callbacks for steps that depend on each other drift to the right and duplicate error handling (\"callback hell\"). Named functions help; promises (Lesson 78) fix the structure.",
  "Debouncing (restart a timer on every event) and throttling (allow at most one call per period) are timer patterns used for search boxes, resize handlers and autosave.",
  "A callback API should call back exactly once, always asynchronously (never sometimes sync, sometimes async), and report errors through the callback rather than throwing."
 ],
 "definitions": [
  {"term": "Callback", "definition": "A function passed to other code to be called later, often with a result."},
  {"term": "setInterval", "definition": "Calls a function repeatedly with a fixed delay until it is cleared."},
  {"term": "clearTimeout / clearInterval", "definition": "Cancel a scheduled timer using the id it returned."},
  {"term": "Error-first callback", "definition": "A callback whose first argument is an error (or null) and second is the result."},
  {"term": "Debounce", "definition": "Delay running a function until events have stopped arriving for a set time."}
 ],
 "visual": {"object": "object-057", "title": "Callback execution explorer", "caption": "Schedule callbacks with different delays, cancel some, and see when each one runs."},
 "examples": [
  EX("pass-function", "Pass the function, do not call it", "Writing greet() runs it now; writing greet or an arrow function hands it over for later.", """
    function greet(name) {
      console.log("Hello, " + name);
      return "done";
    }
    setTimeout(() => greet("timer"), 10);
    const id = setTimeout(greet("now"), 10); // runs immediately, schedules "done"
    clearTimeout(id);
    console.log("scheduled");
   """, ["Hello, now", "scheduled", "Hello, timer"], ["Writing setTimeout(save(), 1000), which saves immediately."], "Pass an argument through setTimeout's third parameter instead of an arrow function.", ["callbacks", "function references"], "callbacks and timers", "notifications"),
  EX("cancel", "Cancelling a timer", "clearTimeout stops a scheduled callback that has not run yet.", """
    const reminder = setTimeout(() => console.log("Reminder: meeting in 5 minutes"), 30);
    const cancelled = setTimeout(() => console.log("This never prints"), 30);
    clearTimeout(cancelled);
    console.log("one reminder scheduled, one cancelled");
   """, ["one reminder scheduled, one cancelled", "Reminder: meeting in 5 minutes"], ["Losing the timer id, which makes cancelling impossible."], "Cancel the reminder as well when a flag is true.", ["clearTimeout", "timer ids"], "callbacks and timers", "calendar"),
  EX("error-first", "Error-first callbacks", "The callback receives an error or a result, never both.", """
    function findUser(id, callback) {
      setTimeout(() => {
        const users = { 1: "Ada", 2: "Ben" };
        if (!users[id]) callback(new Error("No user " + id), null);
        else callback(null, users[id]);
      }, 10);
    }
    function show(err, name) {
      if (err) console.log("Error:", err.message);
      else console.log("Found:", name);
    }
    findUser(2, show);
    findUser(9, show);
   """, ["Found: Ben", "Error: No user 9"], ["Ignoring the error argument and using a null result."], "Add a check that id is a number and report a TypeError through the callback.", ["error-first", "callback contracts"], "callbacks and timers", "user lookup", difficulty="intermediate"),
  EX("debounce", "Debouncing a search box", "Each keystroke restarts the timer, so only the last one triggers a search.", """
    function debounce(fn, ms) {
      let timer = null;
      return (...args) => {
        clearTimeout(timer);
        timer = setTimeout(() => fn(...args), ms);
      };
    }
    const search = debounce((text) => console.log("Searching for: " + text), 40);
    search("j");
    search("ja");
    search("jav");
    setTimeout(() => search("java"), 10);
   """, ["Searching for: java"], ["Sending a request on every keystroke, which floods the server."], "Add a leading option that also searches on the first keystroke.", ["debounce", "closures", "clearTimeout"], "callbacks and timers", "search box", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "interval-never-stops", "title": "The poll never stops", "objective": "Stop an interval at the right time.",
   "starter": """
    let checks = 0;
    const id = setInterval(() => {
      checks++;
      console.log("checking messages (" + checks + ")");
    }, 15);
    if (checks === 3) clearInterval(id);
   """,
   "prediction": {"question": "Why does the starter keep printing until the academy stops it?", "options": ["clearInterval is misspelled", "The if runs once, before any check has happened", "15 ms is too short", "checks is a const"], "answer": 1, "explanation": "The if statement is synchronous: it runs once when checks is still 0, so clearInterval is never called."},
   "instructions": ["Predict, then run.", "Stop the interval after exactly 3 checks.", "Press **Run Tests**."],
   "sampleInput": "None", "expectedOutput": "checking messages (1)\nchecking messages (2)\nchecking messages (3)",
   "hints": ["Where should the condition be checked?", "Inside the callback, after checks++.", "if (checks === 3) clearInterval(id);"],
   "solution": """
    let checks = 0;
    const id = setInterval(() => {
      checks++;
      console.log("checking messages (" + checks + ")");
      if (checks === 3) clearInterval(id);
    }, 15);
   """,
   "tests": [{"name": "Exactly three checks", "kind": "output", "expect": ["checking messages (1)", "checking messages (2)", "checking messages (3)"]}]},
  {"type": "B", "slug": "repeat-times", "title": "Repeat a callback n times", "objective": "Write a reusable timer helper that takes a callback.",
   "starter": """
    // repeat(fn, times, ms, done): call fn(i) for i = 1..times, one call every ms,
    // then call done() once. Use setInterval and clearInterval.
    function repeat(fn, times, ms, done) {
      // TODO
    }
    repeat((i) => console.log("step " + i), 3, 10, () => console.log("finished"));
   """,
   "instructions": ["Complete `repeat(fn, times, ms, done)` with setInterval.", "It calls `fn(1)`, `fn(2)` ... `fn(times)` and then `done()`, and stops the interval.", "Press **Run Tests**."],
   "sampleInput": "times = 3", "expectedOutput": "step 1\nstep 2\nstep 3\nfinished",
   "hints": ["let i = 0; const id = setInterval(() => { ... }, ms);", "i++; fn(i); if (i === times) { clearInterval(id); done(); }", "Use clearInterval before calling done."],
   "solution": """
    function repeat(fn, times, ms, done) {
      let i = 0;
      const id = setInterval(() => {
        i++;
        fn(i);
        if (i === times) {
          clearInterval(id);
          done();
        }
      }, ms);
    }
    repeat((i) => console.log("step " + i), 3, 10, () => console.log("finished"));
   """,
   "tests": [{"name": "Three steps and finished", "kind": "output", "expect": ["step 1", "step 2", "step 3", "finished"]}, {"name": "Uses setInterval and clearInterval", "kind": "check", "code": "return /setInterval/.test(__jspa.source) && /clearInterval/.test(__jspa.source)", "expectText": "both are used"}]},
  {"type": "C", "slug": "callback-steps", "title": "Three dependent steps", "objective": "Chain error-first callbacks and stop at the first error.",
   "starter": """
    // Provided: each step calls back with (error, result) after a short delay.
    function getCart(cb) { setTimeout(() => cb(null, [{ price: 20 }, { price: 15 }]), 10); }
    function total(cart, cb) { setTimeout(() => cb(null, cart.reduce((s, i) => s + i.price, 0)), 10); }
    function pay(amount, cb) { setTimeout(() => (amount > 30 ? cb(new Error("Card limit is $30")) : cb(null, "paid $" + amount)), 10); }
    // Write checkout(done): getCart -> total -> pay, calling done(error) or done(null, receipt).
    // Then call checkout and print "Receipt: ..." or "Failed: <message>".
   """,
   "instructions": ["Write `checkout(done)` that runs the three steps in order with callbacks.", "If any step reports an error, call `done(error)` and stop.", "Call it and print `Failed: Card limit is $30` (the cart totals $35). Press **Run Tests**."],
   "sampleInput": "cart totals 35", "expectedOutput": "Failed: Card limit is $30",
   "hints": ["getCart((err, cart) => { if (err) return done(err); total(cart, ...) })", "Each level checks err first and returns done(err).", "checkout((err, receipt) => console.log(err ? \"Failed: \" + err.message : \"Receipt: \" + receipt));"],
   "solution": """
    function getCart(cb) { setTimeout(() => cb(null, [{ price: 20 }, { price: 15 }]), 10); }
    function total(cart, cb) { setTimeout(() => cb(null, cart.reduce((s, i) => s + i.price, 0)), 10); }
    function pay(amount, cb) { setTimeout(() => (amount > 30 ? cb(new Error("Card limit is $30")) : cb(null, "paid $" + amount)), 10); }
    function checkout(done) {
      getCart((err, cart) => {
        if (err) return done(err);
        total(cart, (err2, amount) => {
          if (err2) return done(err2);
          pay(amount, (err3, receipt) => {
            if (err3) return done(err3);
            done(null, receipt);
          });
        });
      });
    }
    checkout((err, receipt) => console.log(err ? "Failed: " + err.message : "Receipt: " + receipt));
   """,
   "tests": [{"name": "Reports the payment error", "kind": "output", "expect": ["Failed: Card limit is $30"]}, {"name": "checkout is a function", "kind": "value", "expr": "typeof checkout", "expect": "function"}]}
 ],
 "prediction": {"code": "const id = setTimeout(() => console.log(\"A\"), 20);\nsetTimeout(() => console.log(\"B\"), 10);\nclearTimeout(id);\nconsole.log(\"C\");\n", "question": "What is printed?", "options": ["C B", "C B A", "A B C", "B C"], "answer": 0, "explanation": "C is synchronous. The A timer is cancelled before it fires; B runs after 10 ms."},
 "debugging": "debug-077",
 "scenario": {"title": "Autosave in a writing app", "text": "A writing app saves drafts with a debounced timer: each keystroke restarts a two-second countdown, so the server receives one save after the writer pauses rather than one per letter. Leaving the page clears the timer.", "code": "let timer;\nfunction onType(text) {\n  clearTimeout(timer);\n  timer = setTimeout(() => console.log(\"saved: \" + text), 30);\n}\nonType(\"Hel\"); onType(\"Hello\"); onType(\"Hello!\");\n"},
 "quiz": [
  Q("q-077-1", "Concept", "What is a callback?", ["A function passed to other code to be called later", "A timer id", "An error object", "A loop"], 0, ["Correct.", "Ids identify timers.", "Errors may be passed to callbacks.", "No."]),
  Q("q-077-2", "Identify the bug", "Why is the message saved immediately?", ["setTimeout needs a string", "save(msg) is called now and its result is scheduled", "1000 is too short", "msg is undefined"], 1, ["It takes a function.", "Correct: pass () => save(msg).", "Not the issue.", "It is defined."], "setTimeout(save(msg), 1000);"),
  Q("q-077-3", "Concept", "What do you need to stop a setInterval?", ["The callback", "The id it returned", "The delay", "Nothing, it stops itself"], 1, ["Not enough.", "Correct.", "No.", "It repeats forever."]),
  Q("q-077-4", "Predict the output", "What is printed?", ["error null", "null 5", "5 null", "undefined 5"], 1, ["No error here.", "Correct: error-first.", "Order is (error, result).", "The error is null."], "function load(cb) { setTimeout(() => cb(null, 5), 0); }\nload((err, value) => console.log(err, value));"),
  Q("q-077-5", "Concept", "What does debouncing do?", ["Runs a function on every event", "Waits until events stop for a while, then runs once", "Runs exactly once ever", "Cancels all timers"], 1, ["That is the problem it solves.", "Correct.", "It can run many times.", "Only its own timer."]),
  Q("q-077-6", "Compare two solutions", "Three steps depend on each other. Which is easier to maintain?", ["Deeply nested anonymous callbacks", "Named functions or promises with one place for errors", "Global variables and timers", "One huge function"], 1, ["Hard to follow.", "Correct.", "Fragile.", "Hard to test."])
 ],
 "summary": ["A callback is a function handed over to be called later.", "Keep timer ids to cancel timers with clearTimeout and clearInterval.", "Error-first callbacks report (error, result).", "Debouncing restarts a timer so only the last event acts."],
 "relatedProject": "project-35", "next": "lesson-078",
 "prompts": PR("callbacks and timers", "Explain callbacks, setTimeout and setInterval with a kitchen timer analogy.", "Give me five programs using timers and clearTimeout and ask what they print.", "My setInterval never stops although I call clearInterval.", "Create three exercises on timers, cancelling and error-first callbacks.", "Review my callback code for nesting, missing error checks and timers that never stop.")
}
D77 = {"id": "debug-077", "slug": "wrong-timer-cleared", "lesson": "lesson-077", "level": 4, "category": "Timers", "title": "The toast message never disappears", "env": "worker",
 "problem": "Each notification should disappear after 40 ms, and a newer notification should replace the old one. The second hide timer never seems to run its cleanup correctly and both messages stay visible.",
 "reproduce": ["Press **Run Code**.", "Log the timer ids.", "Check which id clearTimeout receives."],
 "expected": "showing: Saved\nshowing: Sent\nvisible: none", "actual": "showing: Saved\nshowing: Sent\nvisible: Sent",
 "broken": """
  let visible = "none";
  let hideTimer;
  function notify(text) {
    clearTimeout(hideTimer);
    visible = text;
    console.log("showing: " + text);
    setTimeout(() => { visible = "none"; }, 40);
  }
  notify("Saved");
  setTimeout(() => notify("Sent"), 10);
  setTimeout(() => console.log("visible: " + visible), 30);
 """,
 "fixed": """
  let visible = "none";
  let hideTimer;
  function notify(text) {
    clearTimeout(hideTimer);
    visible = text;
    console.log("showing: " + text);
    hideTimer = setTimeout(() => { visible = "none"; }, 40);
  }
  notify("Saved");
  setTimeout(() => notify("Sent"), 10);
  setTimeout(() => console.log("visible: " + visible), 80);
 """,
 "hints": ["What value does hideTimer hold?", "The id returned by setTimeout is never stored, so clearTimeout(undefined) cancels nothing.", "Store the id: hideTimer = setTimeout(...). Then check visibility after the hide delay."],
 "tests": [{"name": "Hidden after the delay", "kind": "output", "expect": ["showing: Saved", "showing: Sent", "visible: none"]}, {"name": "Stores the timer id", "kind": "check", "code": "return /hideTimer\\s*=\\s*setTimeout/.test(__jspa.source)", "expectText": "hideTimer = setTimeout(...)"}],
 "rootCause": "The hide timer's id was never stored, so clearTimeout had nothing to cancel and the status check ran before any hide delay had passed.",
 "prevention": ["Always keep the id when a timer may need cancelling.", "Log ids when cancelling seems not to work.", "Check state after the delay you are reasoning about."]}

# ------------------------------------------------------------------ Lesson 78
L78 = {
 "number": 78,
 "openingQuestion": "Instead of handing over a callback, what if an asynchronous function gave you back an object that stands for the future result?",
 "objective": "Create and consume promises, chain then, catch and finally, convert callback code to promises, and use Promise.all, allSettled, race and any.",
 "prerequisites": ["lesson-077"], "estimatedMinutes": 50, "skills": ["async", "promises"],
 "starter": {"code": "const delay = (ms, value) => new Promise((resolve) => setTimeout(() => resolve(value), ms));\ndelay(30, \"coffee ready\")\n  .then((msg) => console.log(msg))\n  .finally(() => console.log(\"machine off\"));\nconsole.log(\"waiting...\");\n",
  "note": "A promise is returned immediately; then registers what to do when it is fulfilled."},
 "beginner": [
  "A **promise** is an object that represents a value that will be ready later. It starts **pending**, then becomes **fulfilled** with a value or **rejected** with an error. It settles only once.",
  "`promise.then(fn)` runs `fn` with the value when it is fulfilled. `promise.catch(fn)` runs `fn` with the error when it is rejected. `finally` runs in both cases.",
  "You create a promise with `new Promise((resolve, reject) => { ... })`: call `resolve(value)` on success or `reject(error)` on failure.",
  "`then` returns a **new** promise, so steps can be **chained**: whatever a handler returns is passed to the next `then`, and one `catch` at the end handles errors from any step."
 ],
 "professional": [
  "Return from every `then` that starts more async work; a missing `return` breaks the chain, so the next step gets `undefined` and errors escape the catch.",
  "Throwing inside a handler rejects the chain, exactly like calling reject. Always reject with `Error` objects so stack traces and `.message` work.",
  "`Promise.all` runs promises together and fails fast on the first rejection; `allSettled` waits for all and reports each outcome; `race` settles with the first to settle; `any` fulfils with the first success.",
  "Promise handlers always run asynchronously (as microtasks, Lesson 80), even for promises that are already settled, so ordering is predictable."
 ],
 "definitions": [
  {"term": "Promise", "definition": "An object representing the eventual result of an asynchronous operation."},
  {"term": "Pending / fulfilled / rejected", "definition": "The three states of a promise; it settles once, to fulfilled or rejected."},
  {"term": "then / catch / finally", "definition": "Methods that register handlers for success, failure and either outcome, each returning a new promise."},
  {"term": "Promise chain", "definition": "A sequence of then calls where each handler's return value feeds the next."},
  {"term": "Promise.all", "definition": "Waits for all promises and fulfils with an array of values, or rejects on the first failure."}
 ],
 "visual": {"object": "object-058", "title": "Promise state visualizer", "caption": "Create promises that fulfil or reject after a delay and watch them move from pending to settled, and which handlers run."},
 "examples": [
  EX("create", "Creating and using a promise", "resolve fulfils the promise; then receives the value.", """
    function rollDice(seed) {
      return new Promise((resolve, reject) => {
        setTimeout(() => {
          if (seed < 1) reject(new Error("Seed must be positive"));
          else resolve((seed * 7) % 6 + 1);
        }, 10);
      });
    }
    rollDice(3).then((n) => console.log("rolled", n));
    rollDice(0).catch((err) => console.log("failed:", err.message));
   """, ["rolled 4", "failed: Seed must be positive"], ["Calling resolve and reject both; only the first call counts."], "Add a finally that prints \"done\" for both rolls.", ["new Promise", "resolve", "reject"], "promises", "board game"),
  EX("chain", "Chaining steps", "Each then returns a value (or a promise) for the next step; one catch handles any failure.", """
    const delay = (ms, value) => new Promise((resolve) => setTimeout(() => resolve(value), ms));
    delay(10, 4)
      .then((n) => n * 10)
      .then((n) => delay(10, n + 2))
      .then((n) => {
        if (n > 40) throw new Error("Too big: " + n);
        return n;
      })
      .then((n) => console.log("result", n))
      .catch((err) => console.log("caught", err.message))
      .finally(() => console.log("chain finished"));
   """, ["caught Too big: 42", "chain finished"], ["Nesting then inside then instead of returning and chaining."], "Change 4 to 3 and predict the output.", ["chaining", "throw in then"], "promises", "order pipeline", difficulty="intermediate"),
  EX("promisify", "Turning a callback API into a promise", "Wrap the callback function once; everything else uses the promise.", """
    function readSetting(name, callback) {
      setTimeout(() => {
        const settings = { theme: "dark", lang: "en" };
        name in settings ? callback(null, settings[name]) : callback(new Error("Unknown setting " + name));
      }, 10);
    }
    const readSettingAsync = (name) => new Promise((resolve, reject) => {
      readSetting(name, (err, value) => (err ? reject(err) : resolve(value)));
    });
    readSettingAsync("theme").then((v) => console.log("theme =", v));
    readSettingAsync("font").catch((e) => console.log(e.message));
   """, ["theme = dark", "Unknown setting font"], ["Forgetting to reject on error, which leaves the promise pending forever."], "Write a generic promisify(fn) helper.", ["promisify", "callbacks to promises"], "promises", "settings service", difficulty="intermediate"),
  EX("combinators", "Running promises together", "all fails fast; allSettled reports every outcome; race takes the first to settle; any takes the first success.", """
    const ok = (ms, v) => new Promise((r) => setTimeout(() => r(v), ms));
    const fail = (ms, msg) => new Promise((_, j) => setTimeout(() => j(new Error(msg)), ms));
    const values = await Promise.all([ok(20, "A"), ok(10, "B")]);
    console.log("all:", values.join(","));
    await Promise.all([ok(20, "A"), fail(10, "server down")]).catch((e) => console.log("all failed:", e.message));
    const report = await Promise.allSettled([ok(10, "A"), fail(5, "timeout")]);
    console.log("allSettled:", report.map((r) => r.status).join(","));
    console.log("race:", await Promise.race([ok(30, "slow"), ok(5, "fast")]));
    console.log("any:", await Promise.any([fail(5, "x"), ok(15, "backup")]));
   """, ["all: A,B", "all failed: server down", "allSettled: fulfilled,rejected", "race: fast", "any: backup"], ["Using Promise.all when one failure should not hide the other results."], "Use allSettled to print the reason of each rejection.", ["Promise.all", "allSettled", "race", "any"], "promises", "dashboard loader", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "missing-return", "title": "The chain loses its value", "objective": "Return values from then handlers.",
   "starter": """
    const delay = (ms, value) => new Promise((resolve) => setTimeout(() => resolve(value), ms));
    delay(10, 5)
      .then((n) => {
        delay(10, n * 2);
      })
      .then((n) => console.log("doubled:", n));
   """,
   "prediction": {"question": "What does the starter print?", "options": ["doubled: 10", "doubled: undefined", "doubled: 5", "Nothing"], "answer": 1, "explanation": "The first handler has a block body with no return, so the next then receives undefined."},
   "instructions": ["Predict, then run.", "Fix the chain so it prints `doubled: 10`.", "Press **Run Tests**."],
   "sampleInput": "5", "expectedOutput": "doubled: 10",
   "hints": ["What does the first handler return?", "Add return before delay(...).", "Or use a concise arrow: (n) => delay(10, n * 2)."],
   "solution": """
    const delay = (ms, value) => new Promise((resolve) => setTimeout(() => resolve(value), ms));
    delay(10, 5)
      .then((n) => {
        return delay(10, n * 2);
      })
      .then((n) => console.log("doubled:", n));
   """,
   "tests": [{"name": "Prints doubled: 10", "kind": "output", "expect": ["doubled: 10"]}]},
  {"type": "B", "slug": "timeout-promise", "title": "A promise with a time limit", "objective": "Create promises that resolve or reject.",
   "starter": """
    // wait(ms) resolves after ms milliseconds.
    function wait(ms) {
      // TODO
    }
    // withTimeout(promise, ms) settles like promise, but rejects with
    // new Error("Timed out after " + ms + " ms") if it takes longer than ms.
    function withTimeout(promise, ms) {
      // TODO
    }
    withTimeout(wait(10).then(() => "fast"), 50).then((v) => console.log(v));
    withTimeout(wait(80).then(() => "slow"), 30).catch((e) => console.log(e.message));
   """,
   "instructions": ["Complete `wait(ms)` and `withTimeout(promise, ms)`.", "`withTimeout` can use `Promise.race` with a promise that rejects after `ms`.", "Press **Run Tests**."],
   "sampleInput": "fast 10 ms, slow 80 ms", "expectedOutput": "fast\nTimed out after 30 ms",
   "hints": ["return new Promise((resolve) => setTimeout(resolve, ms));", "const timer = new Promise((_, reject) => setTimeout(() => reject(new Error(...)), ms));", "return Promise.race([promise, timer]);"],
   "solution": """
    function wait(ms) {
      return new Promise((resolve) => setTimeout(resolve, ms));
    }
    function withTimeout(promise, ms) {
      const timer = new Promise((_, reject) => setTimeout(() => reject(new Error("Timed out after " + ms + " ms")), ms));
      return Promise.race([promise, timer]);
    }
    withTimeout(wait(10).then(() => "fast"), 50).then((v) => console.log(v));
    withTimeout(wait(80).then(() => "slow"), 30).catch((e) => console.log(e.message));
   """,
   "tests": [{"name": "Prints fast, then the timeout", "kind": "output", "expect": ["fast", "Timed out after 30 ms"]}, {"name": "wait returns a promise", "kind": "value", "expr": "wait(1) instanceof Promise", "expect": True}]},
  {"type": "C", "slug": "load-dashboard", "title": "Load a dashboard in parallel", "objective": "Combine several promises and handle partial failure.",
   "starter": """
    // Provided loaders (fictional data):
    const later = (ms, v, fail) => new Promise((res, rej) => setTimeout(() => (fail ? rej(new Error(v)) : res(v)), ms));
    const loadSales = () => later(20, 1200);
    const loadVisitors = () => later(10, 350);
    const loadAlerts = () => later(15, "alerts service unavailable", true);
    // Write loadDashboard(): run all three at the same time and resolve with
    // { sales, visitors, alerts } where a failed part becomes null.
    // Then print: "sales 1200 | visitors 350 | alerts n/a"
   """,
   "instructions": ["Write `loadDashboard()` using `Promise.allSettled`.", "It resolves with `{ sales, visitors, alerts }`, using `null` for any part that failed.", "Print the summary line (`n/a` for null) and press **Run Tests**."],
   "sampleInput": "alerts fail", "expectedOutput": "sales 1200 | visitors 350 | alerts n/a",
   "hints": ["const [s, v, a] = await Promise.allSettled([loadSales(), loadVisitors(), loadAlerts()]);", "const val = (r) => (r.status === \"fulfilled\" ? r.value : null);", "Use ?? \"n/a\" when printing."],
   "solution": """
    const later = (ms, v, fail) => new Promise((res, rej) => setTimeout(() => (fail ? rej(new Error(v)) : res(v)), ms));
    const loadSales = () => later(20, 1200);
    const loadVisitors = () => later(10, 350);
    const loadAlerts = () => later(15, "alerts service unavailable", true);
    function loadDashboard() {
      const val = (r) => (r.status === "fulfilled" ? r.value : null);
      return Promise.allSettled([loadSales(), loadVisitors(), loadAlerts()])
        .then(([s, v, a]) => ({ sales: val(s), visitors: val(v), alerts: val(a) }));
    }
    const d = await loadDashboard();
    console.log("sales " + d.sales + " | visitors " + d.visitors + " | alerts " + (d.alerts ?? "n/a"));
   """,
   "tests": [{"name": "Prints the summary", "kind": "output", "expect": ["sales 1200 | visitors 350 | alerts n/a"]}, {"name": "Failed part is null", "kind": "value", "expr": "loadDashboard().then((d) => d.alerts)", "expect": None}]}
 ],
 "prediction": {"code": "Promise.resolve(1)\n  .then((x) => x + 1)\n  .then((x) => { throw new Error(\"at \" + x); })\n  .then(() => console.log(\"skipped?\"))\n  .catch((e) => console.log(e.message));\n", "question": "What is printed?", "options": ["skipped?", "at 2", "at 1", "skipped? then at 2"], "answer": 1, "explanation": "The throw rejects the chain, so the next then is skipped and catch receives the error from step 2."},
 "debugging": "debug-078",
 "scenario": {"title": "Loading a product page", "text": "A product page needs the product, its reviews and stock levels. The team starts all three requests at once with Promise.allSettled, renders the product as soon as possible and shows a friendly note if reviews fail, instead of a blank page.", "code": "const later = (ms, v) => new Promise((r) => setTimeout(() => r(v), ms));\nPromise.all([later(10, \"Desk lamp\"), later(20, \"4.6 stars\")]).then(([p, r]) => console.log(p + \" - \" + r));\n"},
 "quiz": [
  Q("q-078-1", "Concept", "Which are the three states of a promise?", ["start, run, end", "pending, fulfilled, rejected", "open, closed, error", "waiting, done, failed forever"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-078-2", "Predict the output", "What is printed?", ["1", "2", "undefined", "Nothing"], 1, ["Incremented.", "Correct.", "It returns x + 1.", "It logs."], "Promise.resolve(1).then((x) => x + 1).then(console.log);"),
  Q("q-078-3", "Identify the bug", "Why is the error not caught?", ["catch is misspelled", "The inner promise is not returned, so its rejection is outside the chain", "Errors cannot be caught", "then needs two arguments"], 1, ["It is fine.", "Correct.", "They can.", "Optional."], "getUser().then((u) => { loadOrders(u.id); }).catch(handle);"),
  Q("q-078-4", "Concept", "Promise.all receives three promises and one rejects. What happens?", ["It fulfils with two values", "It rejects with that error", "It waits forever", "It ignores the failure"], 1, ["That is allSettled-like.", "Correct: fail fast.", "No.", "No."]),
  Q("q-078-5", "Concept", "Which combinator gives the first promise to settle, success or failure?", ["all", "any", "race", "allSettled"], 2, ["Waits for all.", "First success only.", "Correct.", "Waits for all."]),
  Q("q-078-6", "Compare two solutions", "Two independent requests are needed. Which is faster?", ["Await one, then start the other", "Start both and use Promise.all", "Use setTimeout", "Use a while loop"], 1, ["Sequential waiting adds up.", "Correct.", "Unrelated.", "Blocks."])
 ],
 "summary": ["A promise stands for a future value: pending, then fulfilled or rejected.", "then, catch and finally return new promises and can be chained.", "Return from handlers to keep the chain connected; throw to reject.", "Promise.all, allSettled, race and any combine several promises."],
 "relatedProject": "project-34", "next": "lesson-079",
 "prompts": PR("promises", "Explain promises using an order ticket at a cafe as the analogy.", "Give me five promise chains with then, catch and finally and ask what they print.", "My then receives undefined although the previous step loads data.", "Create three exercises on creating promises, chaining and Promise.all.", "Review my promise code for missing returns, swallowed errors and sequential work that could run in parallel.")
}
D78 = {"id": "debug-078", "slug": "swallowed-rejection", "lesson": "lesson-078", "level": 4, "category": "Promises", "title": "A failed save reports success", "env": "worker",
 "problem": "Saving a document fails on the server, but the page still says \"Saved!\" and the error disappears.",
 "reproduce": ["Press **Run Code**.", "Add a catch that logs the error.", "Find the step that does not pass the save's promise along."],
 "expected": "Save failed: Disk quota exceeded", "actual": "Saved!",
 "broken": """
  const save = (doc) => new Promise((resolve, reject) => setTimeout(() => reject(new Error("Disk quota exceeded")), 10));
  function saveAndReport(doc) {
    return Promise.resolve(doc)
      .then((d) => {
        save(d).catch(() => {});
      })
      .then(() => console.log("Saved!"))
      .catch((e) => console.log("Save failed: " + e.message));
  }
  saveAndReport({ title: "Notes" });
 """,
 "fixed": """
  const save = (doc) => new Promise((resolve, reject) => setTimeout(() => reject(new Error("Disk quota exceeded")), 10));
  function saveAndReport(doc) {
    return Promise.resolve(doc)
      .then((d) => save(d))
      .then(() => console.log("Saved!"))
      .catch((e) => console.log("Save failed: " + e.message));
  }
  saveAndReport({ title: "Notes" });
 """,
 "hints": ["What does the first then return?", "The save promise is neither returned nor allowed to reject: an empty catch hides the error.", "Return save(d) and let the chain's catch handle failures."],
 "tests": [{"name": "Reports the failure", "kind": "output", "expect": ["Save failed: Disk quota exceeded"]}],
 "rootCause": "The handler started the save without returning it and attached an empty catch, so the chain continued immediately and the rejection was swallowed.",
 "prevention": ["Return every promise from then handlers.", "Never add empty catch handlers.", "Handle errors once, at the end of the chain or where you can recover."]}

# ------------------------------------------------------------------ Lesson 79
L79 = {
 "number": 79,
 "openingQuestion": "Promise chains work, but could asynchronous code read from top to bottom like normal code, with try/catch for errors?",
 "objective": "Write async functions, await promises, handle errors with try/catch, and choose between sequential and parallel awaiting.",
 "prerequisites": ["lesson-078"], "estimatedMinutes": 50, "skills": ["async", "async-await"],
 "starter": {"code": "const delay = (ms) => new Promise((r) => setTimeout(r, ms));\nasync function brewTea() {\n  console.log(\"boiling water\");\n  await delay(20);\n  console.log(\"steeping\");\n  await delay(20);\n  return \"tea is ready\";\n}\nbrewTea().then(console.log);\nconsole.log(\"setting the table\");\n",
  "note": "await pauses brewTea only; the rest of the program carries on (\"setting the table\" prints second)."},
 "beginner": [
  "An **async function** (`async function load() {}`) always returns a promise. Whatever it returns becomes the promise's value.",
  "Inside it, **`await promise`** pauses that function until the promise settles and gives you its value, so asynchronous steps read top to bottom.",
  "If the awaited promise rejects, `await` **throws**. Use `try { ... } catch (error) { ... }` around awaits to handle failures.",
  "Pausing with await does not freeze the page: only that function waits, and other code keeps running."
 ],
 "professional": [
  "`await` one after another runs operations sequentially. For independent work, start them first and await together: `const [a, b] = await Promise.all([loadA(), loadB()])`.",
  "`array.forEach(async ...)` does not wait for anything. Use `for...of` with await for sequential work, or `Promise.all(array.map(async ...))` for parallel work.",
  "Modules and the academy's code runner allow **top-level await**; in classic scripts await only works inside async functions.",
  "Forgetting `await` is a classic bug: you get a Promise object instead of the data, and errors become unhandled rejections. Linters can flag floating promises."
 ],
 "definitions": [
  {"term": "async function", "definition": "A function declared with async that always returns a promise."},
  {"term": "await", "definition": "Pauses an async function until a promise settles, then gives its value or throws its error."},
  {"term": "Sequential awaiting", "definition": "Awaiting operations one after another, so each starts after the previous finishes."},
  {"term": "Parallel awaiting", "definition": "Starting several operations first and awaiting them together, usually with Promise.all."},
  {"term": "Top-level await", "definition": "Using await outside any function, allowed in modules."}
 ],
 "visual": {"object": "object-060", "title": "Async/await execution explorer", "caption": "Step through an async function and see where it pauses at each await and what runs elsewhere meanwhile."},
 "examples": [
  EX("basic", "Await reads like normal code", "Each await waits for one promise; the function's return becomes the promise value.", """
    const later = (ms, value) => new Promise((r) => setTimeout(() => r(value), ms));
    async function loadProfile() {
      const name = await later(10, "Ada");
      const plan = await later(10, "Pro");
      return name + " (" + plan + ")";
    }
    const result = loadProfile();
    console.log(result instanceof Promise);
    console.log(await result);
   """, ["true", "Ada (Pro)"], ["Expecting an async function to return a plain value."], "Add a third await for the account's country.", ["async", "await"], "async/await", "account page"),
  EX("try-catch", "Errors with try/catch", "A rejected promise makes await throw, so ordinary try/catch handles it.", """
    async function getJSON(path) {
      const res = await fetch("https://api.example.com" + path);
      if (!res.ok) throw new Error("HTTP " + res.status + " for " + path);
      return res.json();
    }
    async function show(path) {
      try {
        const product = await getJSON(path);
        console.log("product:", product.name);
      } catch (error) {
        console.log("could not load:", error.message);
      } finally {
        console.log("done with " + path);
      }
    }
    await show("/products/2");
    await show("/products/99");
   """, ["product: Notebook", "done with /products/2", "could not load: HTTP 404 for /products/99", "done with /products/99"], ["Wrapping only part of the awaits, so some errors escape."], "Show the server's error message from the JSON body.", ["try/catch", "error handling", "fetch"], "async/await", "product page", difficulty="intermediate"),
  EX("parallel", "Sequential versus parallel", "Independent requests are faster when started together.", """
    const later = (ms, value) => new Promise((r) => setTimeout(() => r(value), ms));
    let t = Date.now();
    const a = await later(40, "weather");
    const b = await later(40, "news");
    const sequential = Date.now() - t;
    t = Date.now();
    const [c, d] = await Promise.all([later(40, "weather"), later(40, "news")]);
    const parallel = Date.now() - t;
    console.log(a, b, c, d);
    console.log("parallel was faster:", parallel < sequential);
   """, ["weather news weather news", "parallel was faster: true"], ["Awaiting independent requests one by one out of habit."], "Add a third request to both versions.", ["Promise.all", "performance"], "async/await", "dashboard", difficulty="intermediate"),
  EX("foreach-trap", "forEach does not wait", "forEach ignores the promises its callback returns; for...of with await runs in order.", """
    const later = (ms, value) => new Promise((r) => setTimeout(() => r(value), ms));
    const ids = [3, 1, 2];
    let total = 0;
    ids.forEach(async (id) => { total += await later(id * 5, id); });
    console.log("after forEach:", total);
    total = 0;
    for (const id of ids) total += await later(id * 5, id);
    console.log("after for...of:", total);
    const all = await Promise.all(ids.map((id) => later(id * 5, id * 10)));
    console.log("parallel map:", all.join(","));
   """, ["after forEach: 0", "after for...of: 6", "parallel map: 30,10,20"], ["Using forEach with async callbacks and expecting it to wait."], "Collect results in input order with for...of.", ["loops with await", "forEach"], "async/await", "batch import", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "forgot-await", "title": "The price is [object Promise]", "objective": "Await the value an async function returns.",
   "starter": """
    async function getPrice(id) {
      const res = await fetch("https://api.example.com/products/" + id);
      const product = await res.json();
      return product.price;
    }
    async function main() {
      const price = getPrice(1);
      console.log("Price: $" + price);
    }
    await main();
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Price: $24.99", "Price: $[object Promise]", "Price: $undefined", "It throws"], "answer": 1, "explanation": "getPrice is async, so calling it gives a Promise; string concatenation turns it into [object Promise]."},
   "instructions": ["Predict, then run.", "Fix main so it prints `Price: $24.99`.", "Press **Run Tests**."],
   "sampleInput": "product 1", "expectedOutput": "Price: $24.99",
   "hints": ["What does an async function return?", "main is async, so it can await.", "const price = await getPrice(1);"],
   "solution": """
    async function getPrice(id) {
      const res = await fetch("https://api.example.com/products/" + id);
      const product = await res.json();
      return product.price;
    }
    async function main() {
      const price = await getPrice(1);
      console.log("Price: $" + price);
    }
    await main();
   """,
   "tests": [{"name": "Prints the price", "kind": "output", "expect": ["Price: $24.99"]}]},
  {"type": "B", "slug": "safe-load", "title": "Load with a fallback", "objective": "Use try/catch with await.",
   "starter": """
    // loadUserName(id): fetch https://api.example.com/users/<id>,
    // return the user's name, or "Unknown user" if the response is not ok
    // or the request fails.
    async function loadUserName(id) {
      // TODO
    }
    console.log(await loadUserName(3));
    console.log(await loadUserName(42));
   """,
   "instructions": ["Complete `loadUserName(id)` with await and try/catch.", "Return the name, or `Unknown user` when the status is not ok or anything throws.", "Press **Run Tests**."],
   "sampleInput": "3, then 42", "expectedOutput": "Cy Moreau\nUnknown user",
   "hints": ["const res = await fetch(\"https://api.example.com/users/\" + id);", "if (!res.ok) throw new Error(\"HTTP \" + res.status);", "catch { return \"Unknown user\"; }"],
   "solution": """
    async function loadUserName(id) {
      try {
        const res = await fetch("https://api.example.com/users/" + id);
        if (!res.ok) throw new Error("HTTP " + res.status);
        const user = await res.json();
        return user.name;
      } catch (error) {
        return "Unknown user";
      }
    }
    console.log(await loadUserName(3));
    console.log(await loadUserName(42));
   """,
   "tests": [{"name": "Prints both results", "kind": "output", "expect": ["Cy Moreau", "Unknown user"]}, {"name": "Returns a promise of a name", "kind": "value", "expr": "loadUserName(1)", "expect": "Ada Park"}]},
  {"type": "C", "slug": "order-summary", "title": "An order summary from three requests", "objective": "Combine parallel requests with await.",
   "starter": """
    // Write orderSummary(ids): fetch every product in ids from
    // https://api.example.com/products/<id> at the same time,
    // and return "3 items, $39.24" (count and total price, 2 decimals).
    // Print orderSummary([1, 2, 5]).
   """,
   "instructions": ["Write `orderSummary(ids)` as an async function.", "Fetch all products in parallel with `Promise.all` and `map`.", "Return `<count> items, $<total>` with two decimals, print it for `[1, 2, 5]`, and press **Run Tests**."],
   "sampleInput": "[1, 2, 5]", "expectedOutput": "3 items, $39.24",
   "hints": ["const products = await Promise.all(ids.map(async (id) => (await fetch(url + id)).json()));", "const total = products.reduce((s, p) => s + p.price, 0);", "return products.length + \" items, $\" + total.toFixed(2);"],
   "solution": """
    async function getProduct(id) {
      const res = await fetch("https://api.example.com/products/" + id);
      return res.json();
    }
    async function orderSummary(ids) {
      const products = await Promise.all(ids.map(getProduct));
      const total = products.reduce((sum, p) => sum + p.price, 0);
      return products.length + " items, $" + total.toFixed(2);
    }
    console.log(await orderSummary([1, 2, 5]));
   """,
   "tests": [{"name": "Prints the summary", "kind": "output", "expect": ["3 items, $39.24"]}, {"name": "Works for one item", "kind": "value", "expr": "orderSummary([4])", "expect": "1 items, $3.25"}, {"name": "Uses Promise.all", "kind": "check", "code": "return /Promise\\.all/.test(__jspa.source)", "expectText": "Promise.all is used"}]}
 ],
 "prediction": {"code": "async function f() {\n  console.log(\"2\");\n  await null;\n  console.log(\"4\");\n}\nconsole.log(\"1\");\nf();\nconsole.log(\"3\");\n", "question": "In what order are the numbers printed?", "options": ["1 2 3 4", "1 2 4 3", "1 3 2 4", "2 1 3 4"], "answer": 0, "explanation": "f runs synchronously until its first await, then pauses; 3 prints, and f resumes afterwards."},
 "debugging": "debug-079",
 "scenario": {"title": "Importing a contact list", "text": "An address-book app imports contacts one by one because the server limits writes, so it uses for...of with await and shows progress. Lookups that are independent, such as checking avatars, run in parallel with Promise.all.", "code": "const save = (c) => new Promise((r) => setTimeout(() => r(c), 5));\nfor (const c of [\"Ada\", \"Ben\", \"Cy\"]) console.log(\"saved \" + await save(c));\n"},
 "quiz": [
  Q("q-079-1", "Concept", "What does an async function return?", ["Its value directly", "Always a promise", "undefined", "A callback"], 1, ["It is wrapped.", "Correct.", "Only if nothing is returned, wrapped in a promise.", "No."]),
  Q("q-079-2", "Concept", "What happens when an awaited promise rejects?", ["await returns undefined", "await throws the error", "The program stops forever", "Nothing"], 1, ["No.", "Correct: use try/catch.", "No.", "It throws."]),
  Q("q-079-3", "Identify the bug", "Why is count still 0 when logged?", ["count is a const", "forEach does not wait for the async callbacks", "await is missing on console.log", "fetch is broken"], 1, ["It is a let.", "Correct.", "Not needed.", "Not the issue."], "let count = 0;\nids.forEach(async (id) => { await save(id); count++; });\nconsole.log(count);"),
  Q("q-079-4", "Predict the output", "What is printed?", ["A B", "B A", "A", "B"], 1, ["g pauses at await.", "Correct.", "Both print.", "Both print."], "async function g() { await null; console.log(\"A\"); }\ng();\nconsole.log(\"B\");"),
  Q("q-079-5", "Concept", "How do you run two independent awaits in parallel?", ["Await them one after another", "Start both, then await Promise.all", "Use two async keywords", "You cannot"], 1, ["That is sequential.", "Correct.", "No.", "You can."]),
  Q("q-079-6", "Compare two solutions", "Ten uploads must happen in order. Which loop fits?", ["forEach(async ...)", "for...of with await", "Promise.race", "setInterval"], 1, ["Does not wait.", "Correct.", "Takes the first only.", "No."])
 ],
 "summary": ["async functions return promises; await pauses only that function.", "A rejected await throws, so use try/catch.", "Await independent work together with Promise.all.", "Use for...of for sequential loops; forEach does not wait."],
 "relatedProject": "project-31", "next": "lesson-080",
 "prompts": PR("async and await", "Explain async and await by rewriting a short promise chain step by step.", "Give me five async functions and ask what order their logs appear in.", "My async function returns [object Promise] where I expected data.", "Create three exercises on await, try/catch and Promise.all.", "Review my async code for missing awaits, unnecessary sequential waits and unhandled errors.")
}
D79 = {"id": "debug-079", "slug": "foreach-async-total", "lesson": "lesson-079", "level": 4, "category": "Async loops", "title": "The cart total is $0.00", "env": "worker",
 "problem": "A cart page fetches each product's price and adds them up, but the total always prints as $0.00.",
 "reproduce": ["Press **Run Code**.", "Log inside the callback to see when each price arrives.", "Compare the time of the total with the time of the prices."],
 "expected": "Total: $43.24", "actual": "Total: $0.00",
 "broken": """
  async function price(id) {
    const res = await fetch("https://api.example.com/products/" + id);
    return (await res.json()).price;
  }
  async function cartTotal(ids) {
    let total = 0;
    ids.forEach(async (id) => {
      total += await price(id);
    });
    return total;
  }
  const total = await cartTotal([1, 4, 6]);
  console.log("Total: $" + total.toFixed(2));
 """,
 "fixed": """
  async function price(id) {
    const res = await fetch("https://api.example.com/products/" + id);
    return (await res.json()).price;
  }
  async function cartTotal(ids) {
    const prices = await Promise.all(ids.map(price));
    return prices.reduce((sum, p) => sum + p, 0);
  }
  const total = await cartTotal([1, 4, 6]);
  console.log("Total: $" + total.toFixed(2));
 """,
 "hints": ["Does forEach wait for promises returned by its callback?", "cartTotal returns before any price has arrived.", "Use Promise.all(ids.map(price)) or a for...of loop with await."],
 "tests": [{"name": "Prints the real total", "kind": "output", "expect": ["Total: $43.24"]}],
 "rootCause": "forEach ignores the promises returned by an async callback, so cartTotal returned 0 before any price was added.",
 "prevention": ["Never use forEach with async callbacks when you need the results.", "Use Promise.all with map for parallel work, or for...of for sequential work.", "Check that the value you return was produced after the awaits."]}

# ------------------------------------------------------------------ Lesson 80
L80 = {
 "number": 80,
 "openingQuestion": "A promise and a 0 ms timer are both ready at the same moment. Which callback runs first, and who decides?",
 "objective": "Describe the event loop, the call stack, the task queue and the microtask queue, and use them to predict the order of synchronous code, promise callbacks and timers.",
 "prerequisites": ["lesson-079"], "estimatedMinutes": 50, "skills": ["async", "event-loop"],
 "starter": {"code": "console.log(\"1 script\");\nsetTimeout(() => console.log(\"4 timer (task)\"), 0);\nPromise.resolve().then(() => console.log(\"3 promise (microtask)\"));\nconsole.log(\"2 script\");\n",
  "note": "Synchronous code first, then every microtask, then the next task such as a timer."},
 "beginner": [
  "The **call stack** holds the functions running right now. JavaScript runs one thing at a time, until the stack is empty.",
  "When a timer fires or an event happens, its callback waits in the **task queue** (also called the macrotask queue).",
  "Promise callbacks (`then`, `catch`, code after `await`) go into the **microtask queue**, which has priority.",
  "The **event loop** repeats: run one task until the stack is empty, then run **all** microtasks, then (in browsers) update the screen, then take the next task."
 ],
 "professional": [
  "Because microtasks run before the next task, a promise callback always beats a 0 ms timer, and code after `await` resumes before pending timers.",
  "Microtasks can starve the page: a loop of promises that keep queueing more microtasks never lets timers, events or rendering run.",
  "`queueMicrotask(fn)` queues a microtask directly. To yield to rendering and input, schedule a task (`setTimeout`) or use `requestAnimationFrame` for drawing (Lesson 96).",
  "Node.js has the same model with extra phases (timers, I/O callbacks, `setImmediate`) and `process.nextTick`, which runs even before promise microtasks."
 ],
 "definitions": [
  {"term": "Event loop", "definition": "The mechanism that takes tasks from queues and runs them when the call stack is empty."},
  {"term": "Call stack", "definition": "The list of function calls currently running, most recent on top."},
  {"term": "Task (macrotask)", "definition": "A queued unit of work such as a timer callback or an event handler."},
  {"term": "Microtask", "definition": "A high-priority queued callback, such as a promise reaction, run right after the current task."},
  {"term": "queueMicrotask", "definition": "A function that adds a callback to the microtask queue."}
 ],
 "visual": {"object": "object-061", "title": "Event loop laboratory", "caption": "Step through a program and watch callbacks move between the call stack, the microtask queue and the task queue."},
 "examples": [
  EX("order", "Script, microtasks, tasks", "All synchronous code, then all microtasks, then the timer.", """
    console.log("A sync");
    setTimeout(() => console.log("E timeout"), 0);
    queueMicrotask(() => console.log("C microtask"));
    Promise.resolve().then(() => console.log("D then"));
    console.log("B sync");
   """, ["A sync", "B sync", "C microtask", "D then", "E timeout"], ["Assuming setTimeout(fn, 0) runs before promise callbacks."], "Add a second setTimeout and a second then and predict.", ["event loop", "microtasks", "tasks"], "event loop", "order processing"),
  EX("nested", "Microtasks queued by microtasks", "New microtasks run before the next task, even if they are queued later.", """
    setTimeout(() => console.log("timer"), 0);
    Promise.resolve()
      .then(() => {
        console.log("then 1");
        queueMicrotask(() => console.log("microtask from then 1"));
      })
      .then(() => console.log("then 2"));
   """, ["then 1", "microtask from then 1", "then 2", "timer"], ["Thinking a timer can slip in between chained thens."], "Add a setTimeout inside then 1 and predict where it prints.", ["microtask queue", "chaining"], "event loop", "checkout", difficulty="intermediate"),
  EX("await-order", "Where await resumes", "Code after await is a microtask: it runs after the current script but before timers.", """
    async function step() {
      console.log("2 step starts");
      await null;
      console.log("4 step resumes");
    }
    setTimeout(() => console.log("5 timer"), 0);
    console.log("1 script");
    step();
    console.log("3 script continues");
   """, ["1 script", "2 step starts", "3 script continues", "4 step resumes", "5 timer"], ["Expecting await null to pause until timers have run."], "Add a second await and a then on step() and predict.", ["await", "microtasks"], "event loop", "background sync", difficulty="intermediate"),
  EX("yield", "Yielding to keep the page responsive", "Splitting work into chunks with setTimeout lets other tasks run in between; awaiting promises does not.", """
    async function processInChunks(name, yieldToTasks) {
      const log = [];
      setTimeout(() => log.push("click handled"), 0); // a click arrives while we work
      for (let i = 0; i < 2; i++) {
        log.push("chunk " + i);
        if (yieldToTasks) await new Promise((r) => setTimeout(r, 0));
        else await Promise.resolve();
      }
      console.log(name + ":", log.join(" | "));
    }
    await processInChunks("microtask chunks", false);
    await processInChunks("task chunks", true);
   """, ["microtask chunks: chunk 0 | chunk 1", "task chunks: chunk 0 | click handled | chunk 1"], ["Thinking await Promise.resolve() lets clicks or rendering happen."], "Process 5 chunks and see where the click lands.", ["yielding", "responsiveness"], "event loop", "large import", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "status-too-soon", "title": "Status checked before the promise", "objective": "Wait for a microtask before reading the result.",
   "starter": """
    let status = "pending";
    Promise.resolve("ok").then((value) => {
      status = value;
    });
    console.log("status:", status);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["status: ok", "status: pending", "status: undefined", "Nothing"], "answer": 1, "explanation": "The then callback is a microtask; it runs after the synchronous console.log."},
   "instructions": ["Predict, then run.", "Make the program print `status: ok` by reading status after the promise has settled (await it, or log inside then).", "Press **Run Tests**."],
   "sampleInput": "None", "expectedOutput": "status: ok",
   "hints": ["When does the then callback run?", "After all synchronous code.", "await the promise before logging."],
   "solution": """
    let status = "pending";
    await Promise.resolve("ok").then((value) => {
      status = value;
    });
    console.log("status:", status);
   """,
   "tests": [{"name": "Prints status: ok", "kind": "output", "expect": ["status: ok"]}]},
  {"type": "B", "slug": "predict-and-log", "title": "Make the order match", "objective": "Use tasks and microtasks deliberately.",
   "starter": """
    // Using only setTimeout, Promise.resolve().then and plain console.log
    // (one call each for "first", "second" and "third"), make the output:
    // first, second, third
    // with "third" printed from a timer and "second" from a promise.
    console.log("third");
    console.log("second");
    console.log("first");
   """,
   "instructions": ["Rewrite the three logs so `third` comes from a `setTimeout` and `second` from a `.then`, while the output order is first, second, third.", "Do not change the order of the three lines in your code: the timer line stays at the top.", "Press **Run Tests**."],
   "sampleInput": "None", "expectedOutput": "first\nsecond\nthird",
   "hints": ["setTimeout(() => console.log(\"third\"), 0);", "Promise.resolve().then(() => console.log(\"second\"));", "console.log(\"first\") stays synchronous."],
   "solution": """
    setTimeout(() => console.log("third"), 0);
    Promise.resolve().then(() => console.log("second"));
    console.log("first");
   """,
   "tests": [{"name": "Prints first, second, third", "kind": "output", "expect": ["first", "second", "third"]}, {"name": "third comes from a timer", "kind": "check", "code": "return /setTimeout\\(\\s*\\(\\)\\s*=>\\s*console\\.log\\(\\\"third\\\"\\)/.test(__jspa.source)", "expectText": "setTimeout(() => console.log(\"third\"), …)"}, {"name": "second comes from a promise", "kind": "check", "code": "return /then\\(\\s*\\(\\)\\s*=>\\s*console\\.log\\(\\\"second\\\"\\)/.test(__jspa.source)", "expectText": ".then(() => console.log(\"second\"))"}]},
  {"type": "C", "slug": "trace-loop", "title": "Record the event loop order", "objective": "Predict and verify a mixed program.",
   "starter": """
    // Build an array called trace by pushing labels in the order they run:
    // a synchronous "sync", a timer "task", a promise then "micro",
    // and an async function that pushes "async start" then awaits and pushes "async end".
    // After everything has run (await a 10 ms timer), print trace.join(", ").
    // Expected: sync, async start, micro, async end, task
    const trace = [];
   """,
   "instructions": ["Add the four pieces of code in any order you like so the trace reads `sync, async start, micro, async end, task`.", "Wait for everything (for example `await new Promise((r) => setTimeout(r, 10))`) before printing.", "Press **Run Tests**."],
   "sampleInput": "None", "expectedOutput": "sync, async start, micro, async end, task",
   "hints": ["setTimeout(() => trace.push(\"task\"), 0);", "Schedule the then before calling the async function, so micro is queued first.", "async function run() { trace.push(\"async start\"); await null; trace.push(\"async end\"); }"],
   "solution": """
    const trace = [];
    setTimeout(() => trace.push("task"), 0);
    trace.push("sync");
    Promise.resolve().then(() => trace.push("micro"));
    async function run() {
      trace.push("async start");
      await null;
      trace.push("async end");
    }
    run();
    await new Promise((r) => setTimeout(r, 10));
    console.log(trace.join(", "));
   """,
   "tests": [{"name": "Prints the trace", "kind": "output", "expect": ["sync, async start, micro, async end, task"]}, {"name": "trace holds five entries", "kind": "value", "expr": "trace.length", "expect": 5}]}
 ],
 "prediction": {"code": "setTimeout(() => console.log(\"T\"), 0);\nPromise.resolve().then(() => {\n  console.log(\"P1\");\n  setTimeout(() => console.log(\"T2\"), 0);\n});\nconsole.log(\"S\");\n", "question": "What is the output order?", "options": ["S P1 T T2", "S T P1 T2", "P1 S T T2", "S P1 T2 T"], "answer": 0, "explanation": "S is synchronous, P1 is a microtask, then the tasks run in the order they were queued: T before T2."},
 "debugging": "debug-080",
 "scenario": {"title": "Why the spinner never appeared", "text": "A developer showed a loading spinner and then processed 50,000 records in a chain of promise callbacks. The spinner never appeared, because microtasks kept the browser from rendering. Splitting the work into setTimeout chunks let the page paint between chunks.", "code": "const log = [];\nsetTimeout(() => log.push(\"paint\"), 0);\nawait new Promise((r) => setTimeout(r, 0));\nlog.push(\"chunk\");\nconsole.log(log.join(\" then \"));\n"},
 "quiz": [
  Q("q-080-1", "Concept", "Which runs first after the current script finishes?", ["setTimeout callbacks", "Promise callbacks (microtasks)", "requestAnimationFrame", "Event listeners for future clicks"], 1, ["Tasks wait for microtasks.", "Correct.", "Rendering comes after microtasks.", "They are tasks."]),
  Q("q-080-2", "Predict the output", "What is printed?", ["1 2 3", "1 3 2", "3 1 2", "2 1 3"], 1, ["The then waits.", "Correct.", "1 is first.", "No."], "console.log(1);\nPromise.resolve().then(() => console.log(2));\nconsole.log(3);"),
  Q("q-080-3", "Concept", "When does the event loop take the next task?", ["Immediately", "When the call stack is empty and the microtask queue is drained", "Every 4 ms", "When the user clicks"], 1, ["No.", "Correct.", "No.", "Clicks are tasks too."]),
  Q("q-080-4", "Identify the bug", "Why does the page never repaint during this loop?", ["setTimeout is missing a delay", "Each step queues a microtask, so the browser never gets to render", "Promises are slow", "The loop has a syntax error"], 1, ["Not used here.", "Correct.", "Not the issue.", "It runs."], "async function work() { for (let i = 0; i < 1e5; i++) { update(i); await Promise.resolve(); } }"),
  Q("q-080-5", "Concept", "Code after await resumes as...", ["a task", "a microtask", "a new thread", "a synchronous call"], 1, ["No.", "Correct.", "No threads.", "Later."]),
  Q("q-080-6", "Compare two solutions", "Which lets user clicks be handled between chunks of work?", ["await Promise.resolve() between chunks", "await new Promise((r) => setTimeout(r, 0)) between chunks", "A while loop", "queueMicrotask"], 1, ["Microtasks do not yield to tasks.", "Correct.", "Blocks.", "Still a microtask."])
 ],
 "summary": ["The call stack runs one thing; queued callbacks wait for it to empty.", "Promise callbacks and code after await are microtasks.", "All microtasks run before the next task such as a timer.", "Yield with a task (setTimeout) to let the page render and respond."],
 "relatedProject": "project-35", "next": "lesson-081",
 "prompts": PR("the event loop", "Explain the call stack, task queue and microtask queue with a restaurant kitchen analogy.", "Give me five programs mixing setTimeout, promises and await, and ask for the output order.", "My loading spinner never shows while a long promise chain runs.", "Create three exercises that ask me to predict and then verify event loop order.", "Review my code for work that blocks rendering or depends on fragile timing.")
}
D80 = {"id": "debug-080", "slug": "timer-before-data", "lesson": "lesson-080", "level": 4, "category": "Event loop", "title": "The report prints before the data arrives", "env": "worker",
 "problem": "A report is printed with setTimeout(..., 0) to \"wait until the data has loaded\", but the data comes from the practice API and is not there yet.",
 "reproduce": ["Press **Run Code**.", "Log when the data arrives and when the report prints.", "Ask what a 0 ms timer actually waits for."],
 "expected": "Report: 3 users", "actual": "Report: 0 users",
 "broken": """
  let users = [];
  fetch("https://api.example.com/users")
    .then((res) => res.json())
    .then((list) => { users = list; });
  setTimeout(() => console.log("Report: " + users.length + " users"), 0);
 """,
 "fixed": """
  let users = [];
  await fetch("https://api.example.com/users")
    .then((res) => res.json())
    .then((list) => { users = list; });
  console.log("Report: " + users.length + " users");
 """,
 "hints": ["What does a 0 ms timer wait for?", "Only for the current script and its microtasks, not for a network response.", "Wait for the promise itself: await it or print inside the last then."],
 "tests": [{"name": "Prints the real count", "kind": "output", "expect": ["Report: 3 users"]}, {"name": "No timer guessing", "kind": "check", "code": "return !/setTimeout/.test(__jspa.source)", "expectText": "setTimeout is not used to wait"}],
 "rootCause": "The code guessed that a 0 ms timer would run after the network request, but the timer runs as soon as the script and microtasks finish, long before the response arrives.",
 "prevention": ["Wait for the promise you depend on, never for an arbitrary delay.", "Remember a 0 ms timer only waits for the current task and microtasks.", "Chain or await dependent steps."]}

if __name__ == "__main__":
    for L in (L76, L77, L78, L79, L80): write_lesson(L)
    for D in (D76, D77, D78, D79, D80): write_debug(D)
    print("module 16 written")
