"""Module 7 · Functional Array Processing (Lessons 31–35)."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR

# ------------------------------------------------------------------ Lesson 31
L31 = {
 "number": 31,
 "openingQuestion": "Instead of writing a loop, can you hand an array a function and say \"do this for every item\"?",
 "objective": "Use forEach with its element, index and array parameters, write callbacks inline or by name, and know when forEach is the wrong tool.",
 "prerequisites": ["lesson-024", "lesson-029"], "estimatedMinutes": 35, "skills": ["functional", "callbacks"],
 "starter": {"code": "const names = [\"Ada\", \"Grace\", \"Linus\"];\nnames.forEach((name, i) => {\n  console.log(i + 1, name);\n});\n", "note": "forEach calls your function once per element, passing the element and its index."},
 "beginner": [
  "`list.forEach(callback)` calls the callback once for every element, in order. The callback receives the element, its index and the whole array.",
  "You can pass an arrow function inline, `list.forEach((x) => console.log(x))`, or a named function, `list.forEach(printItem)`. Do not add brackets when passing a named function: `printItem()` would call it immediately.",
  "forEach always returns `undefined`. It is for **side effects** such as printing, updating a total outside the callback, or changing the page.",
  "You cannot stop forEach early with break. If you need to stop, use for...of, or methods such as find and some."
 ],
 "professional": [
  "forEach skips holes in sparse arrays and reads `length` once at the start; elements appended during iteration are not visited.",
  "async callbacks are not awaited: `list.forEach(async (x) => await save(x))` starts all saves and continues immediately. Use for...of with await, or Promise.all with map.",
  "Prefer map, filter and reduce when the goal is a new value. forEach with an outer accumulator works, but expresses intent less clearly and invites accidental mutation.",
  "The optional second argument `thisArg` sets `this` inside a regular-function callback; arrow callbacks ignore it."
 ],
 "definitions": [
  {"term": "forEach", "definition": "Calls a function once for each element of an array."},
  {"term": "Callback", "definition": "A function you pass to another function, which calls it for you."},
  {"term": "Side effect", "definition": "An effect outside a function, such as printing or changing a variable."},
  {"term": "Inline function", "definition": "A function written directly where it is passed as an argument."},
  {"term": "Higher-order function", "definition": "A function that takes or returns another function."}
 ],
 "visual": {"object": "object-020", "title": "Callback visualizer", "caption": "See each call of the callback with its element, index and result, for forEach, map, filter and reduce."},
 "examples": [
  EX("print-each", "Doing something for each element", "The callback runs once per element.", """
    const items = ["Tea", "Cake"];
    items.forEach((item) => console.log("Serving", item));
    const result = items.forEach((item) => item);
    console.log(result);
   """, ["Serving Tea", "Serving Cake", "undefined"], ["Expecting forEach to return a new array."], "Print each item in capitals.", ["forEach"], "forEach", "café orders"),
  EX("named-callback", "Passing a named function", "Pass the function itself, without brackets.", """
    function announce(name, position) {
      console.log(`Now serving #${position + 1}: ${name}`);
    }
    ["Ada", "Grace"].forEach(announce);
   """, ["Now serving #1: Ada", "Now serving #2: Grace"], ["Writing forEach(announce()), which calls announce once with no arguments."], "Write a second named callback and use it.", ["callbacks"], "named callbacks", "queue display", difficulty="intermediate"),
  EX("outer-total", "Updating an outer variable", "A side effect: the callback adds to a total declared outside.", """
    const prices = [3.5, 4, 2.25];
    let total = 0;
    prices.forEach((p) => {
      total += p;
    });
    console.log("Total:", total);
   """, ["Total: 9.75"], ["Declaring total inside the callback, which resets it each time."], "Also count the prices above 3.", ["side effects", "accumulator"], "accumulating", "receipt"),
  EX("all-three-args", "Element, index and array", "The third argument is the array itself.", """
    const steps = ["cart", "address", "payment"];
    steps.forEach((step, i, all) => {
      const last = i === all.length - 1;
      console.log(step + (last ? " (final)" : " →"));
    });
   """, ["cart →", "address →", "payment (final)"], ["Reading steps.length inside a reusable callback instead of the all parameter."], "Show \"(first)\" on the first step.", ["callback parameters"], "callback arguments", "checkout progress", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "pass-not-call", "title": "Pass the function, do not call it", "objective": "Fix a callback passed with brackets.",
   "starter": """
    function shout(word) {
      console.log(String(word).toUpperCase());
    }
    ["go", "team"].forEach(shout());
   """,
   "prediction": {"question": "What happens when the starter runs?", "options": ["GO and TEAM are printed", "UNDEFINED is printed, then a TypeError", "Nothing", "go team"], "answer": 1, "explanation": "shout() runs once with no argument and returns undefined, which forEach cannot call."},
   "instructions": ["Predict, then run and read the error.", "Pass `shout` itself so the program prints GO and TEAM.", "Press **Run Tests**."],
   "sampleInput": "[\"go\", \"team\"]", "expectedOutput": "GO\nTEAM",
   "hints": ["The brackets call shout straight away.", "forEach needs the function, not its result.", "forEach(shout)"],
   "solution": """
    function shout(word) {
      console.log(String(word).toUpperCase());
    }
    ["go", "team"].forEach(shout);
   """,
   "tests": [{"name": "Prints GO and TEAM", "kind": "output", "expect": ["GO", "TEAM"]}, {"name": "No error", "kind": "noError"}]},
  {"type": "B", "slug": "receipt-lines", "title": "Receipt lines", "objective": "Use forEach with the index to print and total.",
   "starter": """
    const lines = [
      { name: "Soup", price: 6 },
      { name: "Bread", price: 2.5 }
    ];
    let total = 0;
    // TODO: use forEach to print "1. Soup $6.00", "2. Bread $2.50" and add to total
    console.log(`Total $${total.toFixed(2)}`);
   """,
   "instructions": ["Call `lines.forEach((line, i) => { ... })`.", "Print each line with its number and a 2-decimal price, and add the price to `total`.", "Press **Run Tests**."],
   "sampleInput": "two lines", "expectedOutput": "1. Soup $6.00\n2. Bread $2.50\nTotal $8.50",
   "hints": ["i starts at 0.", "Use line.price.toFixed(2).", "console.log(`${i + 1}. ${line.name} $${line.price.toFixed(2)}`); total += line.price;"],
   "solution": """
    const lines = [
      { name: "Soup", price: 6 },
      { name: "Bread", price: 2.5 }
    ];
    let total = 0;
    lines.forEach((line, i) => {
      console.log(`${i + 1}. ${line.name} $${line.price.toFixed(2)}`);
      total += line.price;
    });
    console.log(`Total $${total.toFixed(2)}`);
   """,
   "tests": [{"name": "Prints the receipt", "kind": "output", "expect": ["1. Soup $6.00", "2. Bread $2.50", "Total $8.50"]}, {"name": "Uses forEach", "kind": "check", "code": r"return /\.forEach\(/.test(__jspa.source)", "expectText": "forEach"}]},
  {"type": "C", "slug": "tally-votes", "title": "Tally the votes", "objective": "Count values into an object with forEach.",
   "starter": """
    const votes = ["tea", "coffee", "tea", "juice", "tea", "coffee"];
   """,
   "instructions": ["Create `const tally = {}`.", "Use forEach to add 1 to `tally[vote]` for each vote, starting from 0 when the key is missing.", "Print `tea: 3, coffee: 2, juice: 1` (in that order of first appearance).", "Press **Run Tests**."],
   "sampleInput": "six votes", "expectedOutput": "tea: 3, coffee: 2, juice: 1",
   "hints": ["tally[vote] is undefined the first time.", "tally[vote] = (tally[vote] || 0) + 1;", "Object.entries(tally).map(([k, v]) => `${k}: ${v}`).join(\", \")"],
   "solution": """
    const votes = ["tea", "coffee", "tea", "juice", "tea", "coffee"];
    const tally = {};
    votes.forEach((vote) => {
      tally[vote] = (tally[vote] || 0) + 1;
    });
    console.log(Object.entries(tally).map(([k, v]) => `${k}: ${v}`).join(", "));
   """,
   "tests": [{"name": "Prints the tally", "kind": "output", "expect": ["tea: 3, coffee: 2, juice: 1"]}, {"name": "tally is correct", "kind": "value", "expr": "tally", "expect": {"tea": 3, "coffee": 2, "juice": 1}}]}
 ],
 "prediction": {"code": "let s = 0;\nconst r = [1, 2, 3].forEach((n) => { s += n; return n * 2; });\nconsole.log(s, r);\n", "question": "What is printed?", "options": ["6 undefined", "6 [2, 4, 6]", "0 undefined", "12 undefined"], "answer": 0, "explanation": "The callback's return value is ignored; forEach always returns undefined."},
 "debugging": "debug-031",
 "scenario": {"title": "Sending reminders", "text": "A booking system sends one reminder per appointment. forEach fits: nothing is returned, each appointment just triggers an action.", "code": "const appts = [{ who: \"Ada\", at: \"9:00\" }, { who: \"Linus\", at: \"10:30\" }];\nappts.forEach((a) => console.log(`Reminder to ${a.who}: ${a.at}`));\n"},
 "quiz": [
  Q("q-031-1", "Predict the output", "What is printed?", ["undefined", "[2, 4]", "2 4", "An error"], 0, ["Correct: forEach returns undefined.", "That would be map.", "Nothing is logged in the callback.", "No error."], 'console.log([1, 2].forEach((n) => n * 2));'),
  Q("q-031-2", "Concept", "What arguments does forEach pass to the callback?", ["Only the element", "Element, index, array", "Index only", "Nothing"], 1, ["It passes more.", "Correct.", "It passes more.", "It passes three."]),
  Q("q-031-3", "Identify the bug", "Why does this throw a TypeError?", ["log is wrong", "show() is called instead of passed", "forEach needs an index", "The array is empty"], 1, ["log is fine.", "Correct.", "Not required.", "It has values."], 'function show(x) { console.log(x); }\n[1, 2].forEach(show());'),
  Q("q-031-4", "Concept", "How can you stop a forEach loop early?", ["break", "return", "You cannot; use for...of or find/some", "continue"], 2, ["SyntaxError inside a callback.", "return only ends that one call.", "Correct.", "SyntaxError too."]),
  Q("q-031-5", "Predict the output", "What is printed?", ["1", "3", "0", "6"], 1, ["It runs three times.", "Correct.", "count is incremented.", "It counts calls, not values."], 'let count = 0;\n[5, 6, 7].forEach(() => count++);\nconsole.log(count);'),
  Q("q-031-6", "Compare two solutions", "You need a new array of doubled prices. Which is best?", ["forEach pushing into a new array", "map", "for...in", "sort"], 1, ["Works, but map states the intent directly.", "Correct (next lesson).", "Gives keys.", "Not a transformation."])
 ],
 "summary": ["forEach calls a function for every element.", "The callback receives element, index and array.", "forEach returns undefined: use it for side effects.", "It cannot be stopped early."],
 "relatedProject": "project-09", "next": "lesson-032",
 "prompts": PR("forEach and callbacks", "Explain callbacks and forEach with a reminder-sending example, including what forEach returns.", "Give me six forEach snippets and ask what each prints.", "My forEach throws TypeError: undefined is not a function.", "Create three forEach exercises that print and total data.", "Review my forEach calls and tell me which would be clearer as map, filter or for...of.")
}
D31 = {"id": "debug-031", "slug": "total-resets-each-time", "lesson": "lesson-031", "level": 2, "category": "Scope error", "title": "The basket total stays at zero",
 "problem": "The basket has three items worth $18, but the total shown is 0.",
 "reproduce": ["Press **Run Code**.", "Log total inside the callback.", "Find where total is declared."],
 "expected": "Total: 18", "actual": "Total: 0",
 "broken": """
  const basket = [5, 9, 4];
  let total = 0;
  basket.forEach((price) => {
    let total = 0;
    total += price;
  });
  console.log("Total:", total);
 """,
 "fixed": """
  const basket = [5, 9, 4];
  let total = 0;
  basket.forEach((price) => {
    total += price;
  });
  console.log("Total:", total);
 """,
 "hints": ["How many variables called total are there?", "The let inside the callback creates a new total for each call.", "Remove the inner declaration so the callback updates the outer total."],
 "tests": [{"name": "Prints Total: 18", "kind": "output", "expect": ["Total: 18"]}, {"name": "total is 18", "kind": "value", "expr": "total", "expect": 18}],
 "rootCause": "A second `let total` inside the callback shadowed the outer variable, so each call added to a fresh local variable that was then thrown away.",
 "prevention": ["Do not redeclare accumulator names inside callbacks.", "Prefer reduce, which returns the total instead of updating an outer variable.", "Turn on a linter rule against shadowing."]}

# ------------------------------------------------------------------ Lesson 32
L32 = {
 "number": 32,
 "openingQuestion": "A price list in dollars must be shown in euros, with labels. How do you turn every element of an array into something new without changing the original?",
 "objective": "Use map to transform every element into a new array, return values correctly from callbacks, map arrays of objects to new shapes, and keep the original unchanged.",
 "prerequisites": ["lesson-031"], "estimatedMinutes": 40, "skills": ["functional", "map"],
 "starter": {"code": "const prices = [10, 25, 4];\nconst withTax = prices.map((p) => p * 1.2);\nconsole.log(withTax);\nconsole.log(prices);\n", "note": "map returns a new array of the same length, built from each callback's return value."},
 "beginner": [
  "`list.map(fn)` calls fn for each element and collects the **return values** into a new array of the same length.",
  "The original array is not changed. You get a new array: `const labels = prices.map((p) => \"$\" + p);`.",
  "The callback must return a value. With braces `{ }` you need `return`; without braces the expression is returned automatically.",
  "map is perfect for turning objects into strings for display, or into new objects with a different shape: `users.map((u) => u.name)`."
 ],
 "professional": [
  "map is a pure transformation when its callback is pure; avoid side effects inside map. If you only need side effects, use forEach.",
  "Mapping objects to new objects with spread (`{ ...item, total: item.qty * item.price }`) keeps the original objects untouched; mutating `item.total = ...` inside map changes the source data.",
  "map passes (element, index, array). `[\"1\", \"2\", \"3\"].map(parseInt)` gives [1, NaN, NaN] because parseInt receives the index as its radix. Wrap such functions: `.map((s) => parseInt(s, 10))` or use `.map(Number)`.",
  "`Array.from(iterable, mapFn)` maps while converting, for example `Array.from({ length: 5 }, (_, i) => i * i)`."
 ],
 "definitions": [
  {"term": "map", "definition": "Creates a new array from the return value of a function called on each element."},
  {"term": "Transformation", "definition": "Turning each input value into an output value."},
  {"term": "Pure function", "definition": "A function whose result depends only on its inputs and that changes nothing outside."},
  {"term": "Projection", "definition": "Mapping objects to just the properties you need, such as names."},
  {"term": "Implicit return", "definition": "An arrow function without braces returns its expression."}
 ],
 "visual": {"object": "object-020", "title": "Map transformation visualizer", "caption": "Each input element, the value the callback returns and the new array, side by side."},
 "examples": [
  EX("transform-numbers", "Transform numbers", "One output for every input; the original stays the same.", """
    const celsius = [0, 20, 37];
    const fahrenheit = celsius.map((c) => c * 9 / 5 + 32);
    console.log(fahrenheit);
    console.log(celsius);
   """, ["[32, 68, 98.6]", "[0, 20, 37]"], ["Expecting map to change celsius."], "Round each Fahrenheit value with Math.round.", ["map"], "map", "weather app"),
  EX("objects-to-strings", "Objects to display strings", "map turns data into lines to show.", """
    const products = [
      { name: "Lamp", price: 30 },
      { name: "Rug", price: 12.5 }
    ];
    const labels = products.map((p) => `${p.name}: $${p.price.toFixed(2)}`);
    console.log(labels.join(" | "));
   """, ["Lamp: $30.00 | Rug: $12.50"], ["Forgetting join and printing the array brackets."], "Add the index to each label.", ["map", "template literals"], "display labels", "product list"),
  EX("missing-return", "A block body needs return", "Without return, every element becomes undefined.", """
    const nums = [1, 2, 3];
    const wrong = nums.map((n) => { n * 10; });
    const right = nums.map((n) => { return n * 10; });
    console.log(wrong);
    console.log(right);
   """, ["[undefined, undefined, undefined]", "[10, 20, 30]"], ["Adding braces and forgetting return."], "Rewrite right without braces.", ["return", "arrow functions"], "callback returns", "calculator", difficulty="intermediate"),
  EX("new-objects", "New objects, original untouched", "Spread copies each object and adds a property.", """
    const cart = [
      { item: "Pen", qty: 3, price: 1.5 },
      { item: "Pad", qty: 1, price: 4 }
    ];
    const lines = cart.map((line) => ({ ...line, total: line.qty * line.price }));
    console.log(lines[0].total, lines[1].total);
    console.log("total" in cart[0]);
   """, ["4.5 4", "false"], ["Writing line.total = ... inside map, which changes cart."], "Also add a label property.", ["map", "spread"], "reshaping data", "shopping cart", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "return-from-map", "title": "Return from the callback", "objective": "Fix a map callback that returns nothing.",
   "starter": """
    const names = ["ada", "grace"];
    const capitalised = names.map((n) => {
      n[0].toUpperCase() + n.slice(1);
    });
    console.log(capitalised);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["[\"Ada\", \"Grace\"]", "[undefined, undefined]", "[\"ada\", \"grace\"]", "An error"], "answer": 1, "explanation": "The block body has no return, so each element becomes undefined."},
   "instructions": ["Predict, then run.", "Make the callback return the capitalised name.", "Press **Run Tests**."],
   "sampleInput": "[\"ada\", \"grace\"]", "expectedOutput": "[\"Ada\", \"Grace\"]",
   "hints": ["What does the callback return?", "Braces need an explicit return.", "return n[0].toUpperCase() + n.slice(1);"],
   "solution": """
    const names = ["ada", "grace"];
    const capitalised = names.map((n) => {
      return n[0].toUpperCase() + n.slice(1);
    });
    console.log(capitalised);
   """,
   "tests": [{"name": "Prints the names", "kind": "output", "expect": ["[\"Ada\", \"Grace\"]"]}, {"name": "capitalised is correct", "kind": "value", "expr": "capitalised", "expect": ["Ada", "Grace"]}]},
  {"type": "B", "slug": "convert-currency", "title": "Convert currency", "objective": "Map numbers to formatted strings.",
   "starter": """
    const usd = [10, 45.5, 3];
    const RATE = 0.9;
    // TODO: map to euro strings like "€9.00"
   """,
   "instructions": ["Create `euros` with map: multiply by RATE and format as `€` plus two decimals.", "Print `€9.00, €40.95, €2.70`.", "`usd` must not change.", "Press **Run Tests**."],
   "sampleInput": "[10, 45.5, 3]", "expectedOutput": "€9.00, €40.95, €2.70",
   "hints": ["One callback: number in, string out.", "(x * RATE).toFixed(2)", "const euros = usd.map((x) => \"€\" + (x * RATE).toFixed(2));"],
   "solution": """
    const usd = [10, 45.5, 3];
    const RATE = 0.9;
    const euros = usd.map((x) => "€" + (x * RATE).toFixed(2));
    console.log(euros.join(", "));
   """,
   "tests": [{"name": "Prints euros", "kind": "output", "expect": ["€9.00, €40.95, €2.70"]}, {"name": "usd unchanged", "kind": "value", "expr": "usd", "expect": [10, 45.5, 3]}, {"name": "Uses map", "kind": "check", "code": r"return /\.map\(/.test(__jspa.source)", "expectText": "map"}]},
  {"type": "C", "slug": "student-cards", "title": "Student report cards", "objective": "Map objects to new objects without mutating the source.",
   "starter": """
    const students = [
      { name: "Ada", scores: [90, 85, 95] },
      { name: "Linus", scores: [70, 65, 80] }
    ];
   """,
   "instructions": ["Write `toCard(student)` returning `{ name, average, passed }`: average of the scores rounded to 1 decimal (a number), passed when average >= 75.", "Create `cards = students.map(toCard)` and print each as `Ada: 90 (passed)` / `Linus: 71.7 (not passed)`.", "`students` must keep its original objects unchanged.", "Press **Run Tests**."],
   "sampleInput": "two students", "expectedOutput": "Ada: 90 (passed)\nLinus: 71.7 (not passed)",
   "hints": ["Sum the scores with a loop or reduce, then divide by length.", "Math.round(avg * 10) / 10 keeps one decimal as a number.", "return { name: s.name, average, passed: average >= 75 };"],
   "solution": """
    const students = [
      { name: "Ada", scores: [90, 85, 95] },
      { name: "Linus", scores: [70, 65, 80] }
    ];
    function toCard(student) {
      let sum = 0;
      for (const s of student.scores) sum += s;
      const average = Math.round((sum / student.scores.length) * 10) / 10;
      return { name: student.name, average, passed: average >= 75 };
    }
    const cards = students.map(toCard);
    cards.forEach((c) => console.log(`${c.name}: ${c.average} (${c.passed ? "passed" : "not passed"})`));
   """,
   "tests": [{"name": "Prints the cards", "kind": "output", "expect": ["Ada: 90 (passed)", "Linus: 71.7 (not passed)"]}, {"name": "toCard works alone", "kind": "value", "expr": "toCard({ name: \"X\", scores: [75, 75] })", "expect": {"name": "X", "average": 75, "passed": True}}, {"name": "students unchanged", "kind": "value", "expr": "Object.keys(students[0])", "expect": ["name", "scores"]}]}
 ],
 "prediction": {"code": "const r = [\"10\", \"10\", \"10\"].map(parseInt);\nconsole.log(r);\n", "question": "What is printed?", "options": ["[10, 10, 10]", "[10, NaN, 2]", "[\"10\", \"10\", \"10\"]", "[NaN, NaN, NaN]"], "answer": 1, "explanation": "map passes the index as parseInt's radix: base 0 (default 10), base 1 (invalid) and base 2 (\"10\" is 2)."},
 "debugging": "debug-032",
 "scenario": {"title": "Formatting an order history", "text": "An account page receives order objects from the server and maps them into display rows: date, item count and formatted total. The server data is never modified.", "code": "const orders = [{ id: 7, total: 19.5 }, { id: 8, total: 7 }];\nconsole.log(orders.map((o) => `#${o.id} $${o.total.toFixed(2)}`));\n"},
 "quiz": [
  Q("q-032-1", "Predict the output", "What is printed?", ["[2, 4, 6]", "[1, 2, 3]", "undefined", "12"], 0, ["Correct.", "map returns new values.", "map returns an array.", "That is a sum."], 'console.log([1, 2, 3].map((n) => n * 2));'),
  Q("q-032-2", "Concept", "How long is the array map returns?", ["Shorter", "The same length as the original", "Longer", "It depends on the callback"], 1, ["That is filter.", "Correct.", "Never.", "Always the same."]),
  Q("q-032-3", "Predict the output", "What is printed?", ["[\"a\"]", "[undefined]", "[\"A\"]", "An error"], 1, ["The callback does not return.", "Correct: braces with no return.", "No value is returned.", "No error."], 'console.log(["a"].map((s) => { s.toUpperCase(); }));'),
  Q("q-032-4", "Identify the bug", "Why does the original cart change?", ["map always mutates", "The callback changes each object before returning it", "join mutates", "Spread mutates"], 1, ["It does not.", "Correct: return a new object with spread instead.", "It does not.", "It copies."], 'const out = cart.map((l) => { l.total = l.qty * l.price; return l; });'),
  Q("q-032-5", "Predict the output", "What is printed?", ["[\"Ada\", \"Bo\"]", "[{name: \"Ada\"}, {name: \"Bo\"}]", "Ada,Bo", "undefined"], 0, ["Correct.", "Only the name is returned.", "The array is printed, not joined.", "It returns names."], 'console.log([{ name: "Ada" }, { name: "Bo" }].map((u) => u.name));'),
  Q("q-032-6", "Compare two solutions", "Which converts strings to numbers safely?", ["list.map(parseInt)", "list.map(Number)", "list.forEach(Number)", "list.map(String)"], 1, ["parseInt receives the index as radix.", "Correct.", "forEach returns undefined.", "That makes strings."])
 ],
 "summary": ["map returns a new array of the same length.", "The callback must return the new value.", "map does not change the original, unless the callback mutates objects.", "Use spread to create new objects inside map."],
 "relatedProject": "project-09", "next": "lesson-033",
 "prompts": PR("map transformations", "Explain map with prices and objects, including why the callback must return a value.", "Give me six map calls and ask for the resulting arrays, including one parseInt trap.", "My map returns an array full of undefined.", "Create three map exercises that reshape arrays of objects.", "Review my map callbacks for missing returns and accidental mutation.")
}
D32 = {"id": "debug-032", "slug": "sale-prices-change-catalogue", "lesson": "lesson-032", "level": 2, "category": "Mutation bug", "title": "Showing sale prices changes the catalogue",
 "problem": "After showing a 50% sale view, the normal catalogue also shows half prices.",
 "reproduce": ["Press **Run Code**.", "Log catalogue[0].price after the sale view is built.", "Look at what the map callback does to each object."],
 "expected": "Sale: 10 / Normal: 20", "actual": "Sale: 10 / Normal: 10",
 "broken": """
  const catalogue = [{ name: "Mug", price: 20 }];
  const sale = catalogue.map((p) => {
    p.price = p.price / 2;
    return p;
  });
  console.log("Sale:", sale[0].price);
  console.log("Normal:", catalogue[0].price);
 """,
 "fixed": """
  const catalogue = [{ name: "Mug", price: 20 }];
  const sale = catalogue.map((p) => ({ ...p, price: p.price / 2 }));
  console.log("Sale:", sale[0].price);
  console.log("Normal:", catalogue[0].price);
 """,
 "hints": ["map creates a new array, but are the objects new?", "The callback changes p, which is the same object that catalogue holds.", "Return a new object: ({ ...p, price: p.price / 2 })."],
 "tests": [{"name": "Prices stay separate", "kind": "output", "expect": ["Sale: 10", "Normal: 20"]}, {"name": "catalogue unchanged", "kind": "value", "expr": "catalogue[0].price", "expect": 20}],
 "rootCause": "map creates a new array, but the callback mutated and returned the original objects, so both arrays held the same changed objects.",
 "prevention": ["Never mutate the element inside map; return a new value.", "Use spread to copy objects when changing a property.", "Test that the source data is unchanged after a transformation."]}

# ------------------------------------------------------------------ Lesson 33
L33 = {
 "number": 33,
 "openingQuestion": "A shop has 2,000 products and a customer ticks \"in stock\" and \"under $50\". How does the list shrink to just the matches?",
 "objective": "Use filter to keep the elements that pass a test, write clear predicate functions, combine conditions, and use some and every to answer yes/no questions about a list.",
 "prerequisites": ["lesson-032", "lesson-012"], "estimatedMinutes": 40, "skills": ["functional", "filter"],
 "starter": {"code": "const prices = [12, 75, 30, 120, 8];\nconst affordable = prices.filter((p) => p < 50);\nconsole.log(affordable);\nconsole.log(prices.some((p) => p > 100), prices.every((p) => p > 5));\n", "note": "filter keeps the elements for which the callback returns true."},
 "beginner": [
  "`list.filter(test)` returns a new array containing only the elements for which `test` returns true. The original array is unchanged.",
  "The test function is called a **predicate**: it answers a yes/no question about one element, such as `(p) => p.inStock`.",
  "Combine conditions inside the predicate with && and ||: `(p) => p.inStock && p.price < 50`.",
  "`some(test)` is true if at least one element passes; `every(test)` is true if all of them do. Both stop as soon as they know the answer."
 ],
 "professional": [
  "filter uses the truthiness of the callback's return value, so `list.filter(Boolean)` removes falsy values (0, \"\", null, undefined, NaN, false). Be careful when 0 is valid data.",
  "Named predicates (`const isAffordable = (p) => p.price < 50`) document intent and can be reused and tested. Build complex filters from small predicates.",
  "every on an empty array is true and some is false (vacuous truth). Check the length when \"no data\" must be treated differently.",
  "Filtering then counting (`filter(...).length`) allocates an array; for very large data a loop or reduce counts without allocating."
 ],
 "definitions": [
  {"term": "filter", "definition": "Returns a new array with only the elements that pass a test."},
  {"term": "Predicate", "definition": "A function that returns true or false for one value."},
  {"term": "some", "definition": "True when at least one element passes the test."},
  {"term": "every", "definition": "True when all elements pass the test."},
  {"term": "Falsy", "definition": "A value treated as false: 0, \"\", null, undefined, NaN or false."}
 ],
 "visual": {"object": "object-021", "title": "Filter selection visualizer", "caption": "See which elements the predicate keeps and which it drops, and what some and every answer."},
 "examples": [
  EX("filter-numbers", "Keep what passes", "filter returns a new, shorter (or equal) array.", """
    const temps = [14, 22, 27, 19, 31];
    const warm = temps.filter((t) => t >= 22);
    console.log(warm, warm.length);
    console.log(temps.length);
   """, ["[22, 27, 31] 3", "5"], ["Expecting filter to return true or false."], "Keep the temperatures below 20.", ["filter"], "filter", "weather"),
  EX("filter-objects", "Filtering objects with two conditions", "Combine conditions inside the predicate.", """
    const products = [
      { name: "Lamp", price: 30, inStock: true },
      { name: "Rug", price: 80, inStock: true },
      { name: "Vase", price: 25, inStock: false }
    ];
    const matches = products.filter((p) => p.inStock && p.price < 50);
    console.log(matches.map((p) => p.name));
   """, ["[\"Lamp\"]"], ["Writing p.inStock = true, which assigns instead of comparing."], "Show items under $50 OR on sale.", ["filter", "&&"], "search filters", "online shop"),
  EX("named-predicates", "Named predicates", "Small named tests make filters readable.", """
    const isPaid = (o) => o.status === "paid";
    const isLarge = (o) => o.total >= 100;
    const orders = [
      { id: 1, status: "paid", total: 120 },
      { id: 2, status: "open", total: 300 },
      { id: 3, status: "paid", total: 40 }
    ];
    console.log(orders.filter(isPaid).length);
    console.log(orders.filter(isPaid).filter(isLarge).map((o) => o.id));
   """, ["2", "[1]"], ["Calling the predicate: filter(isPaid()) instead of filter(isPaid)."], "Write isOpen and count open orders.", ["predicates"], "named predicates", "order admin", difficulty="intermediate"),
  EX("some-every", "some and every", "Yes/no questions about the whole list.", """
    const ages = [19, 24, 17, 31];
    console.log(ages.some((a) => a < 18));
    console.log(ages.every((a) => a >= 18));
    console.log([].every((a) => a > 100), [].some((a) => a > 100));
   """, ["true", "false", "true false"], ["Using filter(...).length > 0 where some is clearer."], "Check whether every age is under 65.", ["some", "every"], "validation", "sign-up form", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "compare-not-assign", "title": "Compare, do not assign", "objective": "Fix a predicate that assigns instead of comparing.",
   "starter": """
    const tickets = [
      { id: 1, status: "open" },
      { id: 2, status: "closed" },
      { id: 3, status: "open" }
    ];
    const open = tickets.filter((t) => t.status = "open");
    console.log(open.length, tickets[1].status);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["2 closed", "3 open", "1 closed", "An error"], "answer": 1, "explanation": "= assigns \"open\" to every ticket and returns a truthy string, so all tickets pass and ticket 2 is changed."},
   "instructions": ["Predict, then run.", "Fix the predicate so it compares. Expected: `2 closed`.", "Press **Run Tests**."],
   "sampleInput": "three tickets", "expectedOutput": "2 closed",
   "hints": ["One = assigns.", "Use === to compare.", "(t) => t.status === \"open\""],
   "solution": """
    const tickets = [
      { id: 1, status: "open" },
      { id: 2, status: "closed" },
      { id: 3, status: "open" }
    ];
    const open = tickets.filter((t) => t.status === "open");
    console.log(open.length, tickets[1].status);
   """,
   "tests": [{"name": "Prints 2 closed", "kind": "output", "expect": ["2 closed"]}]},
  {"type": "B", "slug": "search-box", "title": "Search box", "objective": "Filter by text, ignoring case.",
   "starter": """
    const books = ["Dune", "Emma", "Middlemarch", "The Hobbit", "Moby Dick"];
    const query = "m";
    // TODO: keep books whose title contains the query, ignoring case
   """,
   "instructions": ["Create `results` with filter, using toLowerCase and includes.", "Print `Emma, Middlemarch, Moby Dick`.", "Press **Run Tests**."],
   "sampleInput": "query \"m\"", "expectedOutput": "Emma, Middlemarch, Moby Dick",
   "hints": ["Lower-case both the title and the query.", "includes returns true or false: ideal for a predicate.", "books.filter((b) => b.toLowerCase().includes(query.toLowerCase()))"],
   "solution": """
    const books = ["Dune", "Emma", "Middlemarch", "The Hobbit", "Moby Dick"];
    const query = "m";
    const results = books.filter((b) => b.toLowerCase().includes(query.toLowerCase()));
    console.log(results.join(", "));
   """,
   "tests": [{"name": "Prints the matches", "kind": "output", "expect": ["Emma, Middlemarch, Moby Dick"]}, {"name": "Uses filter", "kind": "check", "code": r"return /\.filter\(/.test(__jspa.source)", "expectText": "filter"}]},
  {"type": "C", "slug": "rental-filters", "title": "Rental search filters", "objective": "Combine named predicates and check the results with some and every.",
   "starter": """
    const rentals = [
      { id: "A", beds: 2, price: 1400, pets: true },
      { id: "B", beds: 1, price: 1100, pets: false },
      { id: "C", beds: 3, price: 2100, pets: true },
      { id: "D", beds: 2, price: 1650, pets: true }
    ];
   """,
   "instructions": ["Write predicates `hasBeds(n)` (returns a predicate for at least n beds), `underBudget(max)` and `allowsPets`.", "Filter rentals with at least 2 beds, under 1700 and allowing pets; print their ids: `A, D`.", "Print whether every match allows pets and whether some match is under 1500: `true true`.", "Press **Run Tests**."],
   "sampleInput": "four rentals", "expectedOutput": "A, D\ntrue true",
   "hints": ["hasBeds = (n) => (r) => r.beds >= n returns a function.", "Chain filters or combine with && in one predicate.", "matches.every(allowsPets), matches.some(underBudget(1500))"],
   "solution": """
    const rentals = [
      { id: "A", beds: 2, price: 1400, pets: true },
      { id: "B", beds: 1, price: 1100, pets: false },
      { id: "C", beds: 3, price: 2100, pets: true },
      { id: "D", beds: 2, price: 1650, pets: true }
    ];
    const hasBeds = (n) => (r) => r.beds >= n;
    const underBudget = (max) => (r) => r.price < max;
    const allowsPets = (r) => r.pets;
    const matches = rentals.filter(hasBeds(2)).filter(underBudget(1700)).filter(allowsPets);
    console.log(matches.map((r) => r.id).join(", "));
    console.log(matches.every(allowsPets), matches.some(underBudget(1500)));
   """,
   "tests": [{"name": "Prints matches and checks", "kind": "output", "expect": ["A, D", "true true"]}, {"name": "hasBeds returns a predicate", "kind": "value", "expr": "hasBeds(3)({ beds: 3 })", "expect": True}, {"name": "underBudget is strict", "kind": "value", "expr": "underBudget(1400)({ price: 1400 })", "expect": False}]}
 ],
 "prediction": {"code": "const v = [0, 1, \"\", \"a\", null, 2];\nconsole.log(v.filter(Boolean));\n", "question": "What is printed?", "options": ["[1, \"a\", 2]", "[0, 1, \"a\", 2]", "[true, true, true]", "[0, \"\", null]"], "answer": 0, "explanation": "filter(Boolean) keeps only truthy values; 0, \"\" and null are falsy."},
 "debugging": "debug-033",
 "scenario": {"title": "Product search filters", "text": "Each tick box on a shop's filter panel is one predicate. The visible list is the catalogue filtered by all active predicates, and the original catalogue is never changed, so unticking a box restores results instantly.", "code": "const items = [{ p: 30, s: true }, { p: 80, s: true }];\nconst active = [(x) => x.s, (x) => x.p < 50];\nconsole.log(items.filter((x) => active.every((f) => f(x))).length);\n"},
 "quiz": [
  Q("q-033-1", "Predict the output", "What is printed?", ["[2, 4]", "[1, 3]", "[true, false]", "2"], 0, ["Correct.", "Those are odd.", "filter keeps elements, not results.", "It returns an array."], 'console.log([1, 2, 3, 4].filter((n) => n % 2 === 0));'),
  Q("q-033-2", "Concept", "What does a predicate return?", ["A new array", "true or false (truthy/falsy)", "An index", "Nothing"], 1, ["That is filter's result.", "Correct.", "That is findIndex.", "It must return."]),
  Q("q-033-3", "Predict the output", "What is printed?", ["true", "false"], 0, ["Correct: 8 is above 5.", "One element passes."], 'console.log([1, 8, 3].some((n) => n > 5));'),
  Q("q-033-4", "Predict the output", "What is printed?", ["true", "false"], 0, ["Correct: every on an empty array is true.", "Vacuous truth."], 'console.log([].every((n) => n > 5));'),
  Q("q-033-5", "Identify the bug", "Why are zero-quantity lines kept AND valid 0 prices removed?", ["filter(Boolean) removes every 0", "Boolean is not a function", "filter mutates", "Nothing is wrong"], 0, ["Correct: write the actual rule instead, e.g. (x) => x !== null.", "It is.", "It does not.", "0 is valid data here."], 'const prices = [0, 5, null, 9].filter(Boolean);'),
  Q("q-033-6", "Compare two solutions", "You only need to know whether any order is overdue. Which is best?", ["orders.filter(isOverdue).length > 0", "orders.some(isOverdue)", "orders.map(isOverdue)", "orders.every(isOverdue)"], 1, ["Works but builds an array and checks everything.", "Correct: clearer and stops early.", "Gives booleans.", "Asks a different question."])
 ],
 "summary": ["filter keeps the elements whose predicate returns true.", "Combine conditions with && and || in the predicate.", "some: at least one; every: all of them.", "Named predicates make filters readable and testable."],
 "relatedProject": "project-09", "next": "lesson-034",
 "prompts": PR("filter, some and every", "Explain filter, predicates, some and every with a product search example.", "Give me six filter, some and every calls and ask for the results, including empty arrays.", "My filter keeps every item and also changes my data.", "Create three filtering exercises with combined conditions.", "Review my filters and suggest named predicates where conditions are hard to read.")
}
D33 = {"id": "debug-033", "slug": "free-items-disappear", "lesson": "lesson-033", "level": 2, "category": "Truthiness bug", "title": "Free items disappear from the order",
 "problem": "A promotion adds a free tote bag (price 0), but it vanishes from the order list.",
 "reproduce": ["Press **Run Code**.", "Log each price and what the predicate returns for it.", "Think about which values are falsy."],
 "expected": "Lines: Mug, Tote, Tea", "actual": "Lines: Mug, Tea",
 "broken": """
  const lines = [
    { name: "Mug", price: 8 },
    { name: "Tote", price: 0 },
    { name: "Tea", price: 5 },
    { name: "Unknown", price: undefined }
  ];
  const valid = lines.filter((l) => l.price);
  console.log("Lines:", valid.map((l) => l.name).join(", "));
 """,
 "fixed": """
  const lines = [
    { name: "Mug", price: 8 },
    { name: "Tote", price: 0 },
    { name: "Tea", price: 5 },
    { name: "Unknown", price: undefined }
  ];
  const valid = lines.filter((l) => typeof l.price === "number");
  console.log("Lines:", valid.map((l) => l.name).join(", "));
 """,
 "hints": ["Which line has a price that is falsy but valid?", "0 is falsy, so (l) => l.price drops it.", "Test the actual rule: the price must be a number."],
 "tests": [{"name": "Tote is kept", "kind": "output", "expect": ["Lines: Mug, Tote, Tea"]}, {"name": "valid has three lines", "kind": "value", "expr": "valid.length", "expect": 3}],
 "rootCause": "The predicate relied on truthiness, and 0 is falsy, so a legitimate zero price was filtered out together with the missing one.",
 "prevention": ["Write the real rule (typeof, !== undefined, >= 0) instead of relying on truthiness.", "Test filters with 0, empty strings and missing values.", "Name predicates after the rule they check."]}

# ------------------------------------------------------------------ Lesson 34
L34 = {
 "number": 34,
 "openingQuestion": "Total revenue, the most expensive item, a count per category: each turns a whole list into one answer. Is there one method for all of them?",
 "objective": "Use reduce to combine a list into one value, always provide an initial value, build totals, maximums, counts and grouped objects, and read a reduce call step by step.",
 "prerequisites": ["lesson-032", "lesson-033"], "estimatedMinutes": 45, "skills": ["functional", "reduce"],
 "starter": {"code": "const prices = [4, 10, 6];\nconst total = prices.reduce((sum, p) => sum + p, 0);\nconsole.log(total);\n", "note": "reduce carries an accumulator (sum) from one call to the next. 0 is its starting value."},
 "beginner": [
  "`list.reduce((acc, item) => newAcc, initial)` walks through the list carrying an **accumulator**. Each call returns the next accumulator; the last one is the result.",
  "Always pass the **initial value** (the second argument), such as 0 for a sum, \"\" for text or {} for an object.",
  "Trace it: for `[4, 10, 6]` with initial 0, the calls are 0+4=4, 4+10=14, 14+6=20. The result is 20.",
  "The callback must return the accumulator every time, even when nothing changes. Forgetting to return makes the next accumulator undefined."
 ],
 "professional": [
  "Without an initial value reduce uses the first element as the accumulator and starts at the second, and an empty array throws TypeError: Reduce of empty array with no initial value.",
  "Grouping with reduce (`acc[key] ??= []; acc[key].push(x); return acc;`) is idiomatic; `Object.groupBy(list, fn)` (ES2024) now does this directly where supported.",
  "Mutating the accumulator object you created as the initial value is fine and fast; spreading a new object each step (`{ ...acc, [k]: v }`) is O(n²) for large inputs.",
  "If a reduce becomes hard to read, a named reducer function or a plain loop is often clearer. Clarity beats cleverness."
 ],
 "definitions": [
  {"term": "reduce", "definition": "Combines all elements into one value by repeatedly calling a function."},
  {"term": "Accumulator", "definition": "The running result passed from one reduce call to the next."},
  {"term": "Initial value", "definition": "The accumulator's starting value, passed as reduce's second argument."},
  {"term": "Reducer", "definition": "The function that takes the accumulator and one element and returns the new accumulator."},
  {"term": "Aggregation", "definition": "Combining many values into a summary such as a total, count or average."}
 ],
 "visual": {"object": "object-022", "title": "Reduce accumulator explorer", "caption": "Step through a reduce call and watch the accumulator change after every element."},
 "examples": [
  EX("sum", "Summing with reduce", "The accumulator starts at 0 and grows.", """
    const sales = [120, 340, 90];
    const total = sales.reduce((sum, s) => sum + s, 0);
    console.log("Total:", total);
    console.log("Average:", total / sales.length);
   """, ["Total: 550", "Average: 183.33333333333334"], ["Leaving out the 0 initial value."], "Round the average to 2 decimals.", ["reduce", "accumulator"], "totals", "sales report"),
  EX("max", "Finding the maximum", "The accumulator keeps the best value seen so far.", """
    const scores = [72, 95, 88];
    const best = scores.reduce((max, s) => (s > max ? s : max), scores[0]);
    console.log(best);
    console.log(Math.max(...scores));
   """, ["95", "95"], ["Starting the maximum at 0 when values can be negative."], "Find the lowest score.", ["reduce", "maximum"], "maximum", "leaderboard", difficulty="intermediate"),
  EX("count-by", "Counting per category", "The accumulator is an object of counts.", """
    const orders = ["tea", "coffee", "tea", "tea"];
    const counts = orders.reduce((acc, drink) => {
      acc[drink] = (acc[drink] || 0) + 1;
      return acc;
    }, {});
    console.log(counts);
   """, ["{tea: 3, coffee: 1}"], ["Forgetting return acc, which makes acc undefined on the next call."], "Count the letters in \"banana\".", ["reduce", "objects"], "counting", "café analytics", difficulty="intermediate"),
  EX("group-total", "Totals per group", "Grouping and summing in one pass.", """
    const expenses = [
      { cat: "food", amount: 12 },
      { cat: "travel", amount: 30 },
      { cat: "food", amount: 8 }
    ];
    const byCat = expenses.reduce((acc, e) => {
      acc[e.cat] = (acc[e.cat] || 0) + e.amount;
      return acc;
    }, {});
    console.log(byCat.food, byCat.travel);
   """, ["20 30"], ["Using an array as the initial value when you need keys."], "Add an \"other\" category.", ["grouping"], "grouping", "budget tracker", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "return-the-accumulator", "title": "Return the accumulator", "objective": "Fix a reducer that does not return.",
   "starter": """
    const cart = [2.5, 4, 1.5];
    const total = cart.reduce((sum, price) => {
      sum + price;
    }, 0);
    console.log("Total:", total);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Total: 8", "Total: undefined", "Total: NaN", "An error"], "answer": 1, "explanation": "The block body returns undefined, so the final accumulator is undefined."},
   "instructions": ["Predict, then run.", "Make the reducer return the new sum.", "Press **Run Tests**."],
   "sampleInput": "[2.5, 4, 1.5]", "expectedOutput": "Total: 8",
   "hints": ["Each call must return the next accumulator.", "The braces need return.", "return sum + price;"],
   "solution": """
    const cart = [2.5, 4, 1.5];
    const total = cart.reduce((sum, price) => {
      return sum + price;
    }, 0);
    console.log("Total:", total);
   """,
   "tests": [{"name": "Prints Total: 8", "kind": "output", "expect": ["Total: 8"]}]},
  {"type": "B", "slug": "cart-total", "title": "Cart total from objects", "objective": "Reduce an array of objects to a number.",
   "starter": """
    const cart = [
      { item: "Pen", qty: 4, price: 1.25 },
      { item: "Pad", qty: 2, price: 3.5 }
    ];
    // TODO: reduce to the total cost
   """,
   "instructions": ["Create `total` with reduce, adding qty × price for each line, starting from 0.", "Print `Total: $12.00`.", "Press **Run Tests**."],
   "sampleInput": "two lines", "expectedOutput": "Total: $12.00",
   "hints": ["The accumulator is a number.", "Add line.qty * line.price each time.", "cart.reduce((sum, l) => sum + l.qty * l.price, 0)"],
   "solution": """
    const cart = [
      { item: "Pen", qty: 4, price: 1.25 },
      { item: "Pad", qty: 2, price: 3.5 }
    ];
    const total = cart.reduce((sum, l) => sum + l.qty * l.price, 0);
    console.log(`Total: $${total.toFixed(2)}`);
   """,
   "tests": [{"name": "Prints the total", "kind": "output", "expect": ["Total: $12.00"]}, {"name": "Uses reduce", "kind": "check", "code": r"return /\.reduce\(/.test(__jspa.source)", "expectText": "reduce"}]},
  {"type": "C", "slug": "group-tasks", "title": "Group tasks by owner", "objective": "Reduce to an object of arrays.",
   "starter": """
    const tasks = [
      { title: "Design", owner: "Ada" },
      { title: "Build", owner: "Linus" },
      { title: "Test", owner: "Ada" },
      { title: "Ship", owner: "Grace" }
    ];
   """,
   "instructions": ["Write `groupBy(list, key)` with reduce, returning an object whose properties are arrays of titles: `{ Ada: [\"Design\", \"Test\"], ... }`.", "Print `Ada: Design, Test`, `Linus: Build`, `Grace: Ship`.", "Press **Run Tests**."],
   "sampleInput": "four tasks", "expectedOutput": "Ada: Design, Test\nLinus: Build\nGrace: Ship",
   "hints": ["The initial value is {}.", "Create the array the first time a key appears.", "(acc[t[key]] ||= []).push(t.title); return acc;"],
   "solution": """
    const tasks = [
      { title: "Design", owner: "Ada" },
      { title: "Build", owner: "Linus" },
      { title: "Test", owner: "Ada" },
      { title: "Ship", owner: "Grace" }
    ];
    function groupBy(list, key) {
      return list.reduce((acc, t) => {
        if (!acc[t[key]]) acc[t[key]] = [];
        acc[t[key]].push(t.title);
        return acc;
      }, {});
    }
    const groups = groupBy(tasks, "owner");
    for (const [owner, titles] of Object.entries(groups)) console.log(`${owner}: ${titles.join(", ")}`);
   """,
   "tests": [{"name": "Prints the groups", "kind": "output", "expect": ["Ada: Design, Test", "Linus: Build", "Grace: Ship"]}, {"name": "groupBy returns arrays", "kind": "value", "expr": "groupBy([{ title: \"x\", k: \"a\" }], \"k\")", "expect": {"a": ["x"]}}, {"name": "Uses reduce", "kind": "check", "code": r"return /\.reduce\(/.test(__jspa.source)", "expectText": "reduce"}]}
 ],
 "prediction": {"code": "const r = [1, 2, 3].reduce((acc, n) => acc + n, \"\");\nconsole.log(r, typeof r);\n", "question": "What is printed?", "options": ["123 string", "6 number", "6 string", "123 number"], "answer": 0, "explanation": "The initial value is \"\", so + joins text: \"\" + 1 + 2 + 3 = \"123\"."},
 "debugging": "debug-034",
 "scenario": {"title": "Monthly spending dashboard", "text": "A budgeting app reduces a month of transactions into totals per category for a chart, plus one grand total, in a single pass over the data.", "code": "const tx = [{ c: \"food\", a: 40 }, { c: \"rent\", a: 900 }, { c: \"food\", a: 25 }];\nconst sums = tx.reduce((acc, t) => { acc[t.c] = (acc[t.c] || 0) + t.a; return acc; }, {});\nconsole.log(sums);\n"},
 "quiz": [
  Q("q-034-1", "Predict the output", "What is printed?", ["10", "1234", "4", "undefined"], 0, ["Correct.", "The initial value is a number.", "That is the count.", "It returns."], 'console.log([1, 2, 3, 4].reduce((a, b) => a + b, 0));'),
  Q("q-034-2", "Concept", "What is the second argument of reduce?", ["The index", "The initial value of the accumulator", "The array", "A compare function"], 1, ["That is a callback parameter.", "Correct.", "That is a callback parameter.", "That is sort."]),
  Q("q-034-3", "Predict the output", "What happens?", ["Prints 0", "Prints undefined", "TypeError: Reduce of empty array with no initial value", "Prints []"], 2, ["There is no initial value.", "It throws.", "Correct.", "It throws."], 'console.log([].reduce((a, b) => a + b));'),
  Q("q-034-4", "Identify the bug", "Why is counts undefined after the second element?", ["{} is wrong", "The reducer does not return acc", "+= cannot be used", "reduce cannot build objects"], 1, ["{} is right.", "Correct.", "It can.", "It can."], 'const counts = list.reduce((acc, x) => { acc[x] = (acc[x] || 0) + 1; }, {});'),
  Q("q-034-5", "Concept", "In reduce((acc, x) => acc + x, 10) over [1, 2], what is acc in the second call?", ["10", "11", "13", "2"], 1, ["That is the first call.", "Correct: 10 + 1.", "That is the result.", "That is x."]),
  Q("q-034-6", "Compare two solutions", "A reduce callback has grown to 15 lines. What is a good next step?", ["Make it one line", "Extract a named reducer or use a plain loop", "Remove the initial value", "Use map instead"], 1, ["Harder to read.", "Correct.", "Makes it riskier.", "map cannot aggregate."])
 ],
 "summary": ["reduce combines a list into one value with an accumulator.", "Always pass an initial value.", "The reducer must return the accumulator every time.", "Use reduce for totals, maximums, counts and groups."],
 "relatedProject": "project-09", "next": "lesson-035",
 "prompts": PR("reduce", "Explain reduce with a step-by-step table of the accumulator for a sum, a maximum and a count.", "Give me six reduce calls and ask for their results, including different initial values.", "My reduce result is undefined or NaN.", "Create three reduce exercises: a total, a group-by and a count.", "Review my reduce calls for missing initial values, missing returns and readability.")
}
D34 = {"id": "debug-034", "slug": "average-rating-wrong", "lesson": "lesson-034", "level": 2, "category": "Logic error", "title": "The average rating is far too high",
 "problem": "Reviews of 4, 5 and 3 stars should average 4, but the product page shows 5.33.",
 "reproduce": ["Press **Run Code**.", "Log the accumulator in each call.", "Check what the first accumulator is."],
 "expected": "Average: 4.00", "actual": "Average: 5.33",
 "broken": """
  const reviews = [{ stars: 4 }, { stars: 5 }, { stars: 3 }];
  const sum = reviews.reduce((acc, r) => acc + r.stars, reviews.length);
  const average = sum / reviews.length;
  console.log(`Average: ${average.toFixed(2)}`);
 """,
 "fixed": """
  const reviews = [{ stars: 4 }, { stars: 5 }, { stars: 3 }];
  const sum = reviews.reduce((acc, r) => acc + r.stars, 0);
  const average = sum / reviews.length;
  console.log(`Average: ${average.toFixed(2)}`);
 """,
 "hints": ["What value does the accumulator start with?", "The initial value is reviews.length (3), not 0.", "Start the sum at 0."],
 "tests": [{"name": "Prints Average: 4.00", "kind": "output", "expect": ["Average: 4.00"]}, {"name": "sum is 12", "kind": "value", "expr": "sum", "expect": 12}],
 "rootCause": "The wrong initial value (the count instead of 0) was added to the sum.",
 "prevention": ["The initial value of a sum is always 0.", "Trace the first call of every reduce.", "Test with values whose answer is easy to compute by hand."]}

# ------------------------------------------------------------------ Lesson 35
L35 = {
 "number": 35,
 "openingQuestion": "\"Show the names of the three best-selling in-stock products, in capitals.\" Can one readable chain of array methods answer that?",
 "objective": "Chain filter, map, sort, slice and reduce into a processing pipeline, order the steps for correctness and efficiency, and debug a pipeline one step at a time.",
 "prerequisites": ["lesson-032", "lesson-033", "lesson-034"], "estimatedMinutes": 50, "skills": ["functional", "pipelines"],
 "starter": {"code": "const products = [\n  { name: \"lamp\", sold: 40, inStock: true },\n  { name: \"rug\", sold: 75, inStock: false },\n  { name: \"desk\", sold: 60, inStock: true }\n];\nconst top = products\n  .filter((p) => p.inStock)\n  .sort((a, b) => b.sold - a.sold)\n  .map((p) => p.name.toUpperCase());\nconsole.log(top);\n", "note": "Each method returns a new array, so the next method can be called on it."},
 "beginner": [
  "Because filter, map and slice return arrays, you can **chain** them: `list.filter(...).map(...)`. The output of one step is the input of the next.",
  "Write one step per line, starting each line with the dot. The chain then reads like a recipe: keep these, sort them, take three, turn them into names.",
  "Order matters. Filter first so later steps process fewer items; sort before slice when you want the top items; map to display values last.",
  "reduce usually ends a chain because it returns a single value, not an array."
 ],
 "professional": [
  "`sort` mutates: in a pipeline that starts from shared data, sort after a filter/map/slice (which already produced a new array) or use `toSorted`.",
  "Each step allocates a new array. For typical UI data this is irrelevant; for very large data, combine steps in one reduce or loop, measured first.",
  "Debug a pipeline by breaking it into named intermediate variables, or by inserting a temporary `.map((x) => (console.log(x), x))` tap step.",
  "Extract steps into named functions (`isActive`, `byRevenueDesc`, `toRow`) so the pipeline reads as domain language and each step is unit-testable."
 ],
 "definitions": [
  {"term": "Method chaining", "definition": "Calling a method on the result of the previous method call."},
  {"term": "Pipeline", "definition": "A sequence of steps where each step's output is the next step's input."},
  {"term": "Intermediate result", "definition": "The value produced partway through a pipeline."},
  {"term": "Tap", "definition": "A temporary step that logs a value without changing it, used for debugging."},
  {"term": "Declarative code", "definition": "Code that says what result you want rather than how to loop for it."}
 ],
 "visual": {"object": "object-023", "title": "Data pipeline builder", "caption": "Step through a pipeline and see the intermediate array after each method."},
 "examples": [
  EX("filter-map", "Filter, then map", "Keep the paid orders, then turn them into labels.", """
    const orders = [
      { id: 1, total: 20, paid: true },
      { id: 2, total: 50, paid: false },
      { id: 3, total: 35, paid: true }
    ];
    const labels = orders
      .filter((o) => o.paid)
      .map((o) => `#${o.id}: $${o.total}`);
    console.log(labels);
   """, ["[\"#1: $20\", \"#3: $35\"]"], ["Putting map first, then filtering strings that no longer have a paid property."], "Add a step that keeps totals above 25.", ["chaining", "filter", "map"], "pipelines", "order admin"),
  EX("top-n", "Top three", "Sort, slice, then map.", """
    const players = [
      { name: "Ada", pts: 31 }, { name: "Bo", pts: 12 },
      { name: "Cy", pts: 44 }, { name: "Di", pts: 27 }
    ];
    const podium = players
      .slice()
      .sort((a, b) => b.pts - a.pts)
      .slice(0, 3)
      .map((p, i) => `${i + 1}. ${p.name}`);
    console.log(podium.join(" "));
   """, ["1. Cy 2. Ada 3. Di"], ["Slicing before sorting, which takes the first three players instead of the best three."], "Show the points next to each name.", ["sort", "slice"], "ranking", "leaderboard", difficulty="intermediate"),
  EX("end-with-reduce", "Ending with reduce", "A pipeline can end with one summary value.", """
    const lines = [
      { qty: 2, price: 5, taxable: true },
      { qty: 1, price: 20, taxable: false },
      { qty: 3, price: 4, taxable: true }
    ];
    const taxableTotal = lines
      .filter((l) => l.taxable)
      .map((l) => l.qty * l.price)
      .reduce((sum, x) => sum + x, 0);
    console.log(taxableTotal);
   """, ["22"], ["Forgetting the 0 initial value at the end of the chain."], "Calculate the tax at 10% on that total.", ["reduce", "chaining"], "aggregation", "invoice", difficulty="intermediate"),
  EX("named-steps", "Named steps", "Small named functions make the pipeline read like requirements.", """
    const isActive = (u) => u.active;
    const byNewest = (a, b) => b.joined - a.joined;
    const toName = (u) => u.name;
    const users = [
      { name: "Ada", active: true, joined: 2021 },
      { name: "Bo", active: false, joined: 2024 },
      { name: "Cy", active: true, joined: 2023 }
    ];
    console.log(users.filter(isActive).sort(byNewest).map(toName));
   """, ["[\"Cy\", \"Ada\"]"], ["Writing all the logic inline until the chain is unreadable."], "Add a step that keeps users who joined after 2022.", ["named functions"], "readable pipelines", "admin panel", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "sort-before-slice", "title": "Sort before slicing", "objective": "Fix the order of steps in a pipeline.",
   "starter": """
    const sales = [
      { rep: "Ada", amount: 300 },
      { rep: "Bo", amount: 900 },
      { rep: "Cy", amount: 150 },
      { rep: "Di", amount: 700 }
    ];
    const topTwo = sales
      .slice(0, 2)
      .sort((a, b) => b.amount - a.amount)
      .map((s) => s.rep);
    console.log(topTwo);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["[\"Bo\", \"Di\"]", "[\"Bo\", \"Ada\"]", "[\"Ada\", \"Bo\"]", "[\"Di\", \"Bo\"]"], "answer": 1, "explanation": "slice takes Ada and Bo first, then sorts just those two."},
   "instructions": ["Predict, then run.", "Reorder the steps so the two best reps are chosen: `[\"Bo\", \"Di\"]`.", "`sales` must keep its original order (copy before sorting).", "Press **Run Tests**."],
   "sampleInput": "four reps", "expectedOutput": "[\"Bo\", \"Di\"]",
   "hints": ["You want the best two of all, not the best of the first two.", "Copy, sort, then slice.", "sales.slice().sort(...).slice(0, 2).map(...)"],
   "solution": """
    const sales = [
      { rep: "Ada", amount: 300 },
      { rep: "Bo", amount: 900 },
      { rep: "Cy", amount: 150 },
      { rep: "Di", amount: 700 }
    ];
    const topTwo = sales
      .slice()
      .sort((a, b) => b.amount - a.amount)
      .slice(0, 2)
      .map((s) => s.rep);
    console.log(topTwo);
   """,
   "tests": [{"name": "Prints Bo and Di", "kind": "output", "expect": ["[\"Bo\", \"Di\"]"]}, {"name": "sales keeps its order", "kind": "value", "expr": "sales[0].rep", "expect": "Ada"}]},
  {"type": "B", "slug": "word-stats", "title": "Word statistics", "objective": "Build a pipeline over text.",
   "starter": """
    const text = "the quick brown fox jumps over the lazy dog";
    // TODO: count the words longer than 3 letters and print them in capitals
   """,
   "instructions": ["Split the text into words with `split(\" \")`.", "Keep words longer than 3 letters and map them to capitals.", "Print `QUICK BROWN JUMPS OVER LAZY` and then `5`.", "Press **Run Tests**."],
   "sampleInput": "one sentence", "expectedOutput": "QUICK BROWN JUMPS OVER LAZY\n5",
   "hints": ["split gives an array of words.", "filter((w) => w.length > 3) then map((w) => w.toUpperCase()).", "Store the result in long, then print long.join(\" \") and long.length."],
   "solution": """
    const text = "the quick brown fox jumps over the lazy dog";
    const long = text
      .split(" ")
      .filter((w) => w.length > 3)
      .map((w) => w.toUpperCase());
    console.log(long.join(" "));
    console.log(long.length);
   """,
   "tests": [{"name": "Prints the words and count", "kind": "output", "expect": ["QUICK BROWN JUMPS OVER LAZY", "5"]}, {"name": "Uses filter and map", "kind": "check", "code": r"return /\.filter\(/.test(__jspa.source) && /\.map\(/.test(__jspa.source)", "expectText": "filter and map"}]},
  {"type": "C", "slug": "sales-report", "title": "Regional sales report", "objective": "Combine several pipelines into a small report.",
   "starter": """
    const sales = [
      { region: "North", product: "Lamp", units: 5, price: 30 },
      { region: "South", product: "Rug", units: 2, price: 120 },
      { region: "North", product: "Rug", units: 1, price: 120 },
      { region: "East", product: "Lamp", units: 8, price: 30 },
      { region: "South", product: "Lamp", units: 0, price: 30 }
    ];
   """,
   "instructions": ["Ignore rows with 0 units.", "Write `revenueByRegion(rows)` returning `{ North: 270, South: 240, East: 240 }` (filter + reduce).", "Write `bestRegion(rows)` returning the region with the highest revenue (`North`).", "Print `North 270 | South 240 | East 240` and `Best: North`.", "Press **Run Tests**."],
   "sampleInput": "five rows", "expectedOutput": "North 270 | South 240 | East 240\nBest: North",
   "hints": ["Revenue of a row is units × price.", "Use Object.entries on the totals object, then map to \"Region value\" strings.", "bestRegion: sort the entries by value descending and take [0][0]."],
   "solution": """
    const sales = [
      { region: "North", product: "Lamp", units: 5, price: 30 },
      { region: "South", product: "Rug", units: 2, price: 120 },
      { region: "North", product: "Rug", units: 1, price: 120 },
      { region: "East", product: "Lamp", units: 8, price: 30 },
      { region: "South", product: "Lamp", units: 0, price: 30 }
    ];
    function revenueByRegion(rows) {
      return rows
        .filter((r) => r.units > 0)
        .reduce((acc, r) => {
          acc[r.region] = (acc[r.region] || 0) + r.units * r.price;
          return acc;
        }, {});
    }
    function bestRegion(rows) {
      return Object.entries(revenueByRegion(rows)).sort((a, b) => b[1] - a[1])[0][0];
    }
    const totals = revenueByRegion(sales);
    console.log(Object.entries(totals).map(([region, value]) => `${region} ${value}`).join(" | "));
    console.log("Best:", bestRegion(sales));
   """,
   "tests": [{"name": "Prints the report", "kind": "output", "expect": ["North 270 | South 240 | East 240", "Best: North"]}, {"name": "revenueByRegion is correct", "kind": "value", "expr": "revenueByRegion(sales)", "expect": {"North": 270, "South": 240, "East": 240}}, {"name": "bestRegion works on other data", "kind": "value", "expr": "bestRegion([{ region: \"W\", units: 1, price: 5 }, { region: \"Z\", units: 3, price: 5 }])", "expect": "Z"}]}
 ],
 "prediction": {"code": "const r = [5, 1, 4, 2]\n  .filter((n) => n > 1)\n  .map((n) => n * 10)\n  .reduce((a, b) => a + b, 0);\nconsole.log(r);\n", "question": "What is printed?", "options": ["110", "120", "11", "[50, 40, 20]"], "answer": 0, "explanation": "filter keeps 5, 4, 2; map makes 50, 40, 20; reduce adds them: 110."},
 "debugging": "debug-035",
 "scenario": {"title": "Dashboard widgets from one dataset", "text": "An analytics dashboard builds every widget (top products, revenue by region, count of refunds) as a short pipeline over the same raw sales array. Each widget is one readable chain, and none of them changes the data the others use.", "code": "const s = [{ p: \"A\", r: 50 }, { p: \"B\", r: 80 }, { p: \"C\", r: 20 }];\nconsole.log(s.slice().sort((a, b) => b.r - a.r).slice(0, 2).map((x) => x.p));\n"},
 "quiz": [
  Q("q-035-1", "Predict the output", "What is printed?", ["[4, 16]", "[1, 4, 9, 16]", "[2, 4]", "20"], 0, ["Correct: keep 2 and 4, then square.", "filter removes odd numbers.", "map squares them.", "No reduce."], 'console.log([1, 2, 3, 4].filter((n) => n % 2 === 0).map((n) => n * n));'),
  Q("q-035-2", "Concept", "Why filter before map when possible?", ["It is required", "Later steps then process fewer items, and the filter can still read the original properties", "map cannot follow filter", "It sorts the data"], 1, ["Not required.", "Correct.", "It can.", "It does not sort."]),
  Q("q-035-3", "Identify the bug", "Why does the original list change order?", ["filter mutates", "sort is called on the original array", "map mutates", "slice mutates"], 1, ["It does not.", "Correct: copy first or sort after a step that creates a new array.", "It does not.", "It does not."], 'const top = list.sort(byScore).slice(0, 3);'),
  Q("q-035-4", "Concept", "Which method normally ends a chain with one value?", ["map", "filter", "reduce", "slice"], 2, ["Returns an array.", "Returns an array.", "Correct.", "Returns an array."]),
  Q("q-035-5", "Predict the output", "What is printed?", ["[\"B\"]", "[\"A\", \"B\"]", "[]", "[\"A\"]"], 0, ["Correct.", "A has 1 item.", "B passes.", "A fails the filter."], 'const r = [{ n: "A", q: 1 }, { n: "B", q: 5 }].filter((x) => x.q > 2).map((x) => x.n);\nconsole.log(r);'),
  Q("q-035-6", "Compare two solutions", "How would you debug a five-step chain that returns the wrong result?", ["Rewrite it as one reduce", "Split it into named intermediate variables and log each", "Remove steps until it works", "Add more steps"], 1, ["Harder to inspect.", "Correct.", "Loses the requirement.", "Makes it worse."])
 ],
 "summary": ["Chain array methods: each returns the input of the next.", "Filter early, sort before slice, map for display, reduce to finish.", "Copy before sorting shared data.", "Name steps and inspect intermediate results to debug."],
 "relatedProject": "project-09", "next": "lesson-036",
 "prompts": PR("array method pipelines", "Explain method chaining with filter, sort, slice, map and reduce using a sales dashboard example.", "Show me five pipelines and ask what each returns, with one where step order changes the result.", "My pipeline returns the wrong items or changes my original array.", "Create three pipeline exercises over sales and student data.", "Review my pipelines for step order, mutation and readability, and suggest named steps.")
}
D35 = {"id": "debug-035", "slug": "discount-applied-to-everything", "lesson": "lesson-035", "level": 2, "category": "Pipeline order", "title": "The clearance total includes full-price items",
 "problem": "The clearance report should total only items marked clearance, but it shows a total of 0.",
 "reproduce": ["Press **Run Code**.", "Log the array after the map step.", "Check what the filter step receives."],
 "expected": "Clearance total: 35", "actual": "Clearance total: 0",
 "broken": """
  const items = [
    { name: "Lamp", price: 30, clearance: false },
    { name: "Vase", price: 20, clearance: true },
    { name: "Rug", price: 15, clearance: true }
  ];
  const total = items
    .map((i) => i.price)
    .filter((i) => i.clearance)
    .reduce((sum, p) => sum + p, 0);
  console.log("Clearance total:", total);
 """,
 "fixed": """
  const items = [
    { name: "Lamp", price: 30, clearance: false },
    { name: "Vase", price: 20, clearance: true },
    { name: "Rug", price: 15, clearance: true }
  ];
  const total = items
    .filter((i) => i.clearance)
    .map((i) => i.price)
    .reduce((sum, p) => sum + p, 0);
  console.log("Clearance total:", total);
 """,
 "hints": ["What does each element look like after map?", "After mapping to prices, the elements are numbers, and numbers have no clearance property.", "Filter first, while the elements are still objects, then map."],
 "tests": [{"name": "Prints 35", "kind": "output", "expect": ["Clearance total: 35"]}, {"name": "total is 35", "kind": "value", "expr": "total", "expect": 35}],
 "rootCause": "map ran before filter, so the filter received plain numbers; (5).clearance is undefined, so every element was dropped.",
 "prevention": ["Filter while elements still carry the properties you test.", "Log intermediate results when a pipeline returns empty.", "Name each step so its input and output types are obvious."]}

if __name__ == "__main__":
    for L in (L31, L32, L33, L34, L35): write_lesson(L)
    for D in (D31, D32, D33, D34, D35): write_debug(D)
    print("module 7 written")
