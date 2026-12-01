"""Module 9 · Modern JavaScript Syntax (Lessons 41–45)."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR

# ------------------------------------------------------------------ Lesson 41
L41 = {
 "number": 41,
 "openingQuestion": "A function receives an order object but only needs its id and total. Is there a shorter way than writing order.id and order.total everywhere?",
 "objective": "Unpack values from arrays and objects with destructuring, rename and default the unpacked variables, and destructure function parameters.",
 "prerequisites": ["lesson-036", "lesson-038"], "estimatedMinutes": 40, "skills": ["destructuring"],
 "starter": {"code": "const order = { id: 7, total: 42, status: \"paid\" };\nconst { id, total } = order;\nconsole.log(id, total);\nconst [first, second] = [\"red\", \"green\", \"blue\"];\nconsole.log(first, second);\n", "note": "Destructuring copies values out of an object or array into variables in one statement."},
 "beginner": [
  "**Object destructuring** creates variables named after properties: `const { name, city } = user;` is the same as writing `const name = user.name; const city = user.city;`.",
  "**Array destructuring** unpacks by position: `const [a, b] = [10, 20];` gives a = 10 and b = 20. Skip a position with an empty slot: `const [, second] = list;`.",
  "Rename while unpacking with a colon: `const { name: fullName } = user;` creates `fullName`, not `name`.",
  "Give a fallback with `=`: `const { role = \"viewer\" } = user;` uses \"viewer\" only when `user.role` is undefined."
 ],
 "professional": [
  "Defaults apply only for `undefined`, not for `null`, `0` or `\"\"`.",
  "Destructuring `null` or `undefined` throws a TypeError. Parameters often default to an empty object: `function f({ size = 10 } = {})`.",
  "Swapping without a temporary variable: `[a, b] = [b, a];`. Start a line like this with a semicolon on the previous line, or the array may join the previous expression.",
  "Destructured parameters document which properties a function uses, which makes call sites and refactors safer than passing the whole object around unexplained."
 ],
 "definitions": [
  {"term": "Destructuring", "definition": "Syntax that unpacks values from arrays or properties from objects into variables."},
  {"term": "Object destructuring", "definition": "Unpacking properties by name with const { a, b } = obj."},
  {"term": "Array destructuring", "definition": "Unpacking elements by position with const [a, b] = list."},
  {"term": "Default value", "definition": "A fallback used when the unpacked value is undefined."},
  {"term": "Parameter destructuring", "definition": "Destructuring an argument directly in a function's parameter list."}
 ],
 "visual": {"object": "object-028", "title": "Destructuring visualizer", "caption": "Pick a pattern and watch each variable receive its value, its default, or undefined."},
 "examples": [
  EX("object-basics", "Unpack an object", "Each name in the braces becomes a variable holding that property.", """
    const user = { name: "Ada", city: "London", plan: "pro" };
    const { name, plan } = user;
    console.log(name);
    console.log(plan);
   """, ["Ada", "pro"], ["Expecting the variable names to be free to choose; without a colon they must match the keys."], "Also unpack city and print all three on one line.", ["object destructuring"], "destructuring objects", "user profile"),
  EX("array-basics", "Unpack an array", "Array destructuring works by position, and an empty slot skips one.", """
    const podium = ["Grace", "Linus", "Ada", "Alan"];
    const [gold, silver] = podium;
    const [, , bronze] = podium;
    console.log(gold, silver, bronze);
   """, ["Grace Linus Ada"], ["Using braces for arrays; braces match by name, so they would look for properties called gold and silver."], "Unpack the fourth place too.", ["array destructuring"], "destructuring arrays", "leaderboard"),
  EX("rename-default", "Rename and default", "A colon renames; = gives a fallback for undefined values.", """
    const settings = { theme: "dark", fontSize: undefined };
    const { theme: colorScheme, fontSize = 16, language = "en" } = settings;
    console.log(colorScheme, fontSize, language);
   """, ["dark 16 en"], ["Reading `theme` after renaming it; only colorScheme exists."], "Set fontSize to null and predict the output before running.", ["renaming", "defaults"], "destructuring defaults", "settings panel", difficulty="intermediate"),
  EX("parameters", "Destructured parameters", "Unpacking in the parameter list shows exactly which properties a function needs.", """
    function label({ name, price, currency = "USD" }) {
      return `${name}: ${price} ${currency}`;
    }
    console.log(label({ name: "Lamp", price: 30 }));
    console.log(label({ name: "Mug", price: 8, currency: "EUR" }));
   """, ["Lamp: 30 USD", "Mug: 8 EUR"], ["Calling label() with no argument, which throws because undefined cannot be destructured."], "Give the parameter a default of {} and call label() with no argument.", ["parameter destructuring"], "destructuring parameters", "price labels", difficulty="intermediate"),
  EX("swap", "Swap two variables", "Destructuring an array literal swaps values without a temporary variable.", """
    let left = "A";
    let right = "B";
    [left, right] = [right, left];
    console.log(left, right);
   """, ["B A"], ["Leaving out the semicolon before a line that starts with [."], "Rotate three variables a, b, c so a gets b, b gets c and c gets a.", ["swap"], "swapping", "layout editor", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-the-destructuring", "title": "Fix the destructuring", "objective": "Match destructured names to the object's keys.",
   "starter": """
    const book = { title: "Dune", author: "Frank Herbert", pages: 412 };
    const { name, writer } = book;
    console.log(`${name} by ${writer}`);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Dune by Frank Herbert", "undefined by undefined", "An error", "name by writer"], "answer": 1, "explanation": "There are no name or writer properties, so both variables are undefined."},
   "instructions": ["Predict, then run.", "Keep the variable names `name` and `writer` but rename from the real keys so it prints `Dune by Frank Herbert`.", "Press **Run Tests**."],
   "sampleInput": "one book", "expectedOutput": "Dune by Frank Herbert",
   "hints": ["Which keys does book actually have?", "Rename with key: newName.", "const { title: name, author: writer } = book;"],
   "solution": """
    const book = { title: "Dune", author: "Frank Herbert", pages: 412 };
    const { title: name, author: writer } = book;
    console.log(`${name} by ${writer}`);
   """,
   "tests": [{"name": "Prints title and author", "kind": "output", "expect": ["Dune by Frank Herbert"]}, {"name": "Uses renaming", "kind": "check", "code": "return /title\\s*:\\s*name/.test(__jspa.source) && /author\\s*:\\s*writer/.test(__jspa.source)"}]},
  {"type": "B", "slug": "unpack-coordinates", "title": "Unpack coordinates", "objective": "Use array destructuring with skipping and defaults.",
   "starter": """
    const point = [12, 40];
    // TODO: destructure x, y and z (z defaults to 0) from point
    console.log(x, y, z);
   """,
   "instructions": ["Destructure `x`, `y` and `z` from `point`, with `z` defaulting to 0.", "Expected output: `12 40 0`.", "Press **Run Tests**."],
   "sampleInput": "[12, 40]", "expectedOutput": "12 40 0",
   "hints": ["Use square brackets on the left.", "Defaults use =.", "const [x, y, z = 0] = point;"],
   "solution": """
    const point = [12, 40];
    const [x, y, z = 0] = point;
    console.log(x, y, z);
   """,
   "tests": [{"name": "Prints 12 40 0", "kind": "output", "expect": ["12 40 0"]}, {"name": "z is 0", "kind": "value", "expr": "z", "expect": 0}]},
  {"type": "C", "slug": "format-address", "title": "Format an address", "objective": "Destructure nested parameters with defaults.",
   "starter": """
    // Write formatAddress({ street, city, country = "UK" } = {})
   """,
   "instructions": ["`formatAddress` takes an object and returns `\"street, city, country\"`, with country defaulting to \"UK\".", "If called with no argument it returns `\"Unknown address\"` instead of throwing (give the parameter a default and check for a missing street).", "Print `formatAddress({ street: \"1 High St\", city: \"Leeds\" })` and `formatAddress()`.", "Press **Run Tests**."],
   "sampleInput": "two calls", "expectedOutput": "1 High St, Leeds, UK\nUnknown address",
   "hints": ["Destructure in the parameter list.", "Add = {} after the pattern so no argument still works.", "if (!street) return \"Unknown address\";"],
   "solution": """
    function formatAddress({ street, city, country = "UK" } = {}) {
      if (!street) return "Unknown address";
      return `${street}, ${city}, ${country}`;
    }
    console.log(formatAddress({ street: "1 High St", city: "Leeds" }));
    console.log(formatAddress());
   """,
   "tests": [{"name": "Prints both addresses", "kind": "output", "expect": ["1 High St, Leeds, UK", "Unknown address"]}, {"name": "Country can be given", "kind": "value", "expr": "formatAddress({ street: \"5 Rue\", city: \"Lyon\", country: \"FR\" })", "expect": "5 Rue, Lyon, FR"}, {"name": "No argument does not throw", "kind": "noError", "expr": "formatAddress()"}]}
 ],
 "prediction": {"code": "const { a = 1, b = 2 } = { a: null, b: undefined };\nconsole.log(a, b);\n", "question": "What is printed?", "options": ["1 2", "null 2", "null undefined", "1 undefined"], "answer": 1, "explanation": "Defaults apply only to undefined. a is null, so it stays null; b is undefined, so it becomes 2."},
 "debugging": "debug-041",
 "scenario": {"title": "Reading API responses", "text": "A dashboard receives a large response object but each widget needs only a few fields. Destructuring at the top of each widget function names exactly what it reads and supplies safe defaults.", "code": "const response = { user: \"ada\", unread: 3 };\nconst { user, unread = 0, alerts = [] } = response;\nconsole.log(`${user}: ${unread} unread, ${alerts.length} alerts`);\n"},
 "quiz": [
  Q("q-041-1", "Predict the output", "What is printed?", ["Ada 36", "undefined undefined", "name age", "An error"], 0, ["Correct.", "The keys match.", "Values are printed.", "Valid code."], 'const { name, age } = { name: "Ada", age: 36 };\nconsole.log(name, age);'),
  Q("q-041-2", "Predict the output", "What is printed?", ["10", "20", "30", "undefined"], 2, ["That is the first.", "That is the second.", "Correct: two slots are skipped.", "The third exists."], 'const [, , c] = [10, 20, 30];\nconsole.log(c);'),
  Q("q-041-3", "Concept", "In `const { title: heading } = page;`, which variable is created?", ["title", "heading", "both", "page.heading"], 1, ["title is the key being read.", "Correct.", "Only heading.", "No property is created."]),
  Q("q-041-4", "Identify the bug", "Why does this throw a TypeError?", ["show needs a return", "show() passes undefined, which cannot be destructured", "size is reserved", "Defaults are not allowed in parameters"], 1, ["Not the cause.", "Correct: add = {} to the parameter.", "It is not reserved.", "They are allowed."], 'function show({ size = 10 }) { return size; }\nshow();'),
  Q("q-041-5", "Predict the output", "What is printed?", ["0", "5", "undefined", "null"], 0, ["Correct: 0 is not undefined, so the default is not used.", "Defaults apply only to undefined.", "The value is 0.", "The value is 0."], 'const { count = 5 } = { count: 0 };\nconsole.log(count);'),
  Q("q-041-6", "Compare two solutions", "Which signature best documents the properties a function uses?", ["function save(options)", "function save({ id, name, overwrite = false })", "function save(a, b, c, d)", "function save(...args)"], 1, ["Callers must read the body to know.", "Correct.", "Positions are easy to mix up.", "Hides everything."])
 ],
 "summary": ["Object destructuring unpacks by name; array destructuring by position.", "A colon renames; = supplies a default for undefined.", "Destructure parameters to document what a function needs.", "Give destructured parameters a default of {} when the argument is optional."],
 "relatedProject": "project-09", "next": "lesson-042",
 "prompts": PR("destructuring", "Explain object and array destructuring, renaming and defaults with a user settings example.", "Give me six destructuring snippets, including defaults with null and undefined, and ask what each prints.", "My destructured variable is undefined even though the object has the data.", "Create three exercises that use destructuring on API-style responses.", "Review my functions and suggest where destructured parameters would make them clearer.")
}
D41 = {"id": "debug-041", "slug": "default-theme-ignored", "lesson": "lesson-041", "level": 2, "category": "Defaults", "title": "The default theme never applies",
 "problem": "Users without a saved theme should get \"light\", but the app shows \"Theme: null\".",
 "reproduce": ["Press **Run Code**.", "Log the saved settings object.", "Check which values trigger a destructuring default."],
 "expected": "Theme: light", "actual": "Theme: null",
 "broken": """
  const saved = { theme: null, fontSize: 14 };
  const { theme = "light", fontSize } = saved;
  console.log(`Theme: ${theme}`);
 """,
 "fixed": """
  const saved = { theme: null, fontSize: 14 };
  const { fontSize } = saved;
  const theme = saved.theme ?? "light";
  console.log(`Theme: ${theme}`);
 """,
 "hints": ["What value does theme have in saved?", "A destructuring default is used only for undefined.", "Use ?? to fall back for both null and undefined."],
 "tests": [{"name": "Prints Theme: light", "kind": "output", "expect": ["Theme: light"]}, {"name": "theme is light", "kind": "value", "expr": "theme", "expect": "light"}],
 "rootCause": "The stored theme was null. Destructuring defaults only replace undefined, so null passed straight through.",
 "prevention": ["Know which empty values your data uses (null or undefined).", "Use ?? when null should also fall back.", "Normalise stored data when you load it."]}

# ------------------------------------------------------------------ Lesson 42
L42 = {
 "number": 42,
 "openingQuestion": "You want a copy of a cart with one more item, without changing the original. How do you spread the old items into a new list?",
 "objective": "Use spread syntax to copy and combine arrays and objects, pass array elements as arguments, and collect remaining values with rest syntax.",
 "prerequisites": ["lesson-039", "lesson-041"], "estimatedMinutes": 40, "skills": ["spread-rest"],
 "starter": {"code": "const cart = [\"apple\", \"bread\"];\nconst bigger = [...cart, \"milk\"];\nconsole.log(cart, bigger);\nconst user = { name: \"Ada\", plan: \"free\" };\nconsole.log({ ...user, plan: \"pro\" });\n", "note": "The three dots spread values out of an array or object into a new one."},
 "beginner": [
  "**Spread** (`...`) expands an array's items or an object's properties into a new array, object or argument list: `[...a, ...b]` joins two arrays.",
  "Spread makes a new array or object, so changing the copy does not change the original's top level.",
  "In objects, later properties win: `{ ...user, plan: \"pro\" }` copies user and then replaces plan.",
  "**Rest** uses the same dots on the receiving side to collect what is left: `function sum(...numbers)` gathers all arguments into an array, and `const [first, ...others] = list;` collects the remaining items."
 ],
 "professional": [
  "Spread copies are shallow: nested objects and arrays are still shared. Use `structuredClone` when you need a deep copy of plain data.",
  "A rest element must be last: `const [...a, b] = list` is a SyntaxError.",
  "`Math.max(...numbers)` passes each element as an argument. With very large arrays (hundreds of thousands of items) this can exceed argument limits; `reduce` is safer there.",
  "Object rest (`const { password, ...safe } = user;`) is a clean way to omit fields before sending or logging data."
 ],
 "definitions": [
  {"term": "Spread syntax", "definition": "... used to expand an array or object into individual elements or properties."},
  {"term": "Rest parameter", "definition": "...name in a parameter list, collecting remaining arguments into an array."},
  {"term": "Rest element", "definition": "...name in a destructuring pattern, collecting the remaining items or properties."},
  {"term": "Shallow copy", "definition": "A new top-level array or object whose nested values are still shared with the original."}
 ],
 "visual": {"object": "object-029", "title": "Spread and rest explorer", "caption": "Step through spreading arrays and objects and collecting the rest, and see which values are new and which are shared."},
 "examples": [
  EX("combine-arrays", "Combine arrays", "Spread places each item of each array into the new array.", """
    const fruit = ["apple", "pear"];
    const veg = ["leek"];
    const basket = [...fruit, ...veg, "bread"];
    console.log(basket);
    console.log(fruit.length, basket.length);
   """, ["[\"apple\", \"pear\", \"leek\", \"bread\"]", "2 4"], ["Writing [fruit, veg], which nests the arrays instead of combining them."], "Put bread at the start instead.", ["spread", "arrays"], "combining arrays", "shopping list"),
  EX("update-object", "Copy and update an object", "Later properties override earlier ones.", """
    const account = { name: "Grace", plan: "free", seats: 1 };
    const upgraded = { ...account, plan: "team", seats: 5 };
    console.log(account);
    console.log(upgraded);
   """, ["{name: \"Grace\", plan: \"free\", seats: 1}", "{name: \"Grace\", plan: \"team\", seats: 5}"], ["Putting ...account last, which overwrites the new values with the old ones."], "Swap the order and predict the result.", ["spread", "objects", "immutability"], "updating objects", "billing"),
  EX("rest-parameter", "Rest parameters", "Rest collects any number of arguments into a real array.", """
    function total(label, ...amounts) {
      const sum = amounts.reduce((a, b) => a + b, 0);
      return `${label}: ${sum} (${amounts.length} items)`;
    }
    console.log(total("Lunch", 4, 6, 2));
    console.log(total("Nothing"));
   """, ["Lunch: 12 (3 items)", "Nothing: 0 (0 items)"], ["Putting the rest parameter first; it must be last."], "Add an average to the label.", ["rest parameters"], "rest parameters", "expense tracker", difficulty="intermediate"),
  EX("omit-fields", "Omit fields with object rest", "Destructure the fields to drop and keep the rest.", """
    const user = { id: 3, name: "Linus", password: "hunter2", email: "linus@example.com" };
    const { password, ...publicUser } = user;
    console.log(publicUser);
   """, ["{id: 3, name: \"Linus\", email: \"linus@example.com\"}"], ["Deleting the property from the original object, which mutates data other code may need."], "Also omit email.", ["object rest"], "omitting properties", "user API", difficulty="intermediate"),
  EX("shallow", "Spread is shallow", "Nested objects are shared between the original and the copy.", """
    const original = { name: "Plan A", tags: ["new"] };
    const copy = { ...original };
    copy.name = "Plan B";
    copy.tags.push("edited");
    console.log(original);
   """, ["{name: \"Plan A\", tags: [\"new\", \"edited\"]}"], ["Assuming spread makes a deep copy."], "Fix it by also spreading tags: { ...original, tags: [...original.tags] }.", ["shallow copy"], "shallow copies", "plan editor", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-nested-array", "title": "Fix the nested array", "objective": "Combine arrays instead of nesting them.",
   "starter": """
    const morning = ["email", "standup"];
    const afternoon = ["review"];
    const day = [morning, afternoon];
    console.log(day.length);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["3", "2", "1", "An error"], "answer": 1, "explanation": "day holds two arrays, so it has two items."},
   "instructions": ["Predict, then run.", "Use spread so `day` holds the three tasks and the program prints `3`.", "Press **Run Tests**."],
   "sampleInput": "two task lists", "expectedOutput": "3",
   "hints": ["How many items does [morning, afternoon] have?", "Spread each array into the new one.", "[...morning, ...afternoon]"],
   "solution": """
    const morning = ["email", "standup"];
    const afternoon = ["review"];
    const day = [...morning, ...afternoon];
    console.log(day.length);
   """,
   "tests": [{"name": "Prints 3", "kind": "output", "expect": ["3"]}, {"name": "day is flat", "kind": "value", "expr": "day", "expect": ["email", "standup", "review"]}]},
  {"type": "B", "slug": "toggle-setting", "title": "Toggle a setting immutably", "objective": "Create an updated copy instead of mutating.",
   "starter": """
    const settings = { theme: "light", alerts: true };
    // TODO: create next as a copy of settings with theme "dark"
    console.log(settings.theme, next.theme);
   """,
   "instructions": ["Create `next` with spread so `settings` is unchanged.", "Expected output: `light dark`.", "Press **Run Tests**."],
   "sampleInput": "one settings object", "expectedOutput": "light dark",
   "hints": ["Start with { ...settings }.", "Add theme after the spread.", "const next = { ...settings, theme: \"dark\" };"],
   "solution": """
    const settings = { theme: "light", alerts: true };
    const next = { ...settings, theme: "dark" };
    console.log(settings.theme, next.theme);
   """,
   "tests": [{"name": "Prints light dark", "kind": "output", "expect": ["light dark"]}, {"name": "Keeps other settings", "kind": "value", "expr": "next.alerts", "expect": True}, {"name": "A new object", "kind": "value", "expr": "next !== settings", "expect": True}]},
  {"type": "C", "slug": "merge-tags", "title": "Merge tag lists", "objective": "Use rest parameters and spread together.",
   "starter": """
    // Write mergeTags(...lists)
   """,
   "instructions": ["`mergeTags` accepts any number of arrays and returns one array of the unique tags, in first-seen order.", "Do not change any input array.", "Print `mergeTags([\"js\", \"web\"], [\"web\", \"css\"], [\"js\"])`.", "Press **Run Tests**."],
   "sampleInput": "three lists", "expectedOutput": "[\"js\", \"web\", \"css\"]",
   "hints": ["...lists gives an array of arrays.", "Spread them all into one array: [].concat(...lists) or lists.flat().", "Remove duplicates with [...new Set(all)]."],
   "solution": """
    function mergeTags(...lists) {
      const all = [].concat(...lists);
      return [...new Set(all)];
    }
    console.log(mergeTags(["js", "web"], ["web", "css"], ["js"]));
   """,
   "tests": [{"name": "Prints unique tags", "kind": "output", "expect": ["[\"js\", \"web\", \"css\"]"]}, {"name": "No lists gives []", "kind": "value", "expr": "mergeTags()", "expect": []}, {"name": "Inputs unchanged", "kind": "value", "expr": "(() => { const a = [\"x\"]; mergeTags(a, [\"y\"]); return a; })()", "expect": ["x"]}]}
 ],
 "prediction": {"code": "const a = { x: 1, y: 2 };\nconst b = { y: 9, ...a };\nconsole.log(b.y);\n", "question": "What is printed?", "options": ["9", "2", "undefined", "[9, 2]"], "answer": 1, "explanation": "...a comes after y: 9, so a's y (2) overwrites it."},
 "debugging": "debug-042",
 "scenario": {"title": "Immutable state updates", "text": "Interface frameworks compare old and new state objects to decide what to redraw. Updating with spread produces a new object each time, so the change is easy to detect and the old state is kept for undo.", "code": "const state = { count: 1, history: [] };\nconst next = { ...state, count: state.count + 1, history: [...state.history, state.count] };\nconsole.log(state, next);\n"},
 "quiz": [
  Q("q-042-1", "Predict the output", "What is printed?", ["[1, 2, 3]", "[[1, 2], 3]", "[1, 2, [3]]", "An error"], 0, ["Correct.", "Spread flattens one level.", "3 is not an array.", "Valid."], 'const a = [1, 2];\nconsole.log([...a, 3]);'),
  Q("q-042-2", "Predict the output", "What is printed?", ["3", "1", "[2, 3]", "[1, 2, 3]"], 2, ["Rest collects the remaining items.", "That is first.", "Correct.", "first took 1."], 'const [first, ...rest] = [1, 2, 3];\nconsole.log(rest);'),
  Q("q-042-3", "Concept", "What kind of copy does { ...obj } make?", ["Deep", "Shallow", "None, it is the same object", "A string"], 1, ["Nested values are shared.", "Correct.", "It is a new object.", "It is an object."]),
  Q("q-042-4", "Identify the bug", "Why is this a SyntaxError?", ["Rest must be last", "Arrays cannot be destructured", "last is reserved", "Missing semicolon"], 0, ["Correct.", "They can.", "It is not reserved.", "Not the cause."], 'const [...items, last] = [1, 2, 3];'),
  Q("q-042-5", "Predict the output", "What is printed?", ["3", "[1, 5, 3]", "5", "NaN"], 2, ["The largest is 5.", "max returns one number.", "Correct.", "Spread passes numbers."], 'console.log(Math.max(...[1, 5, 3]));'),
  Q("q-042-6", "Compare two solutions", "To add an item to a cart stored in state, which is safer?", ["state.cart.push(item)", "state = { ...state, cart: [...state.cart, item] }", "state.cart[state.cart.length] = item", "delete state.cart"], 1, ["Mutates shared state.", "Correct: new objects, old state untouched.", "Still mutates.", "Removes data."])
 ],
 "summary": ["Spread expands arrays and objects into new ones.", "Later object properties win.", "Rest collects remaining arguments, items or properties.", "Spread copies are shallow."],
 "relatedProject": "project-09", "next": "lesson-043",
 "prompts": PR("spread and rest syntax", "Explain the difference between spread and rest with shopping cart examples.", "Give me six snippets mixing spread, rest and property order and ask what each prints.", "My copy made with spread still changes the original.", "Create three exercises that update state immutably with spread.", "Review my code for mutations that spread could replace, and for shallow-copy mistakes.")
}
D42 = {"id": "debug-042", "slug": "undo-history-changes", "lesson": "lesson-042", "level": 2, "category": "Shallow copy", "title": "Undo history changes when the draft changes",
 "problem": "The editor saves a snapshot before editing, but the snapshot changes too, so undo shows the edited tags.",
 "reproduce": ["Press **Run Code**.", "Compare snapshot.tags with draft.tags.", "Check whether they are the same array."],
 "expected": "Snapshot tags: draft", "actual": "Snapshot tags: draft,urgent",
 "broken": """
  const draft = { title: "Report", tags: ["draft"] };
  const snapshot = { ...draft };
  draft.tags.push("urgent");
  console.log(`Snapshot tags: ${snapshot.tags}`);
 """,
 "fixed": """
  const draft = { title: "Report", tags: ["draft"] };
  const snapshot = { ...draft, tags: [...draft.tags] };
  draft.tags.push("urgent");
  console.log(`Snapshot tags: ${snapshot.tags}`);
 """,
 "hints": ["Is snapshot.tags === draft.tags?", "Spread copies only the top level.", "Copy the nested array too, or use structuredClone(draft)."],
 "tests": [{"name": "Snapshot keeps old tags", "kind": "output", "expect": ["Snapshot tags: draft"]}, {"name": "Separate arrays", "kind": "value", "expr": "snapshot.tags !== draft.tags", "expect": True}],
 "rootCause": "Object spread makes a shallow copy, so both objects shared the same tags array.",
 "prevention": ["Copy each nested array or object you will change.", "Use structuredClone for deep copies of plain data.", "Prefer non-mutating methods (concat, spread) on nested data."]}

# ------------------------------------------------------------------ Lesson 43
L43 = {
 "number": 43,
 "openingQuestion": "Some customers have a delivery address and some do not. How do you read the city without the program crashing for the ones who don't?",
 "objective": "Read nested properties, call methods and index arrays safely with optional chaining, and combine it with fallbacks.",
 "prerequisites": ["lesson-038"], "estimatedMinutes": 35, "skills": ["optional-chaining"],
 "starter": {"code": "const withAddress = { name: \"Ada\", address: { city: \"London\" } };\nconst without = { name: \"Linus\" };\nconsole.log(withAddress.address?.city);\nconsole.log(without.address?.city);\n", "note": "?. stops and gives undefined when the value on its left is null or undefined."},
 "beginner": [
  "Reading a property of `undefined` throws: `user.address.city` crashes when there is no address.",
  "**Optional chaining** `?.` checks the value on its left. If it is `null` or `undefined`, the whole expression returns `undefined` instead of throwing.",
  "It works for properties (`user?.name`), brackets (`list?.[0]`) and calls (`user.greet?.()`).",
  "Combine it with a fallback: `user.address?.city ?? \"Unknown\"`."
 ],
 "professional": [
  "Optional chaining **short-circuits**: in `a?.b.c.d`, if `a` is nullish nothing to the right is evaluated.",
  "Only put `?.` where a missing value is expected and valid. Scattering it everywhere hides real bugs, such as a misspelled property that should always exist.",
  "`?.` cannot be used on the left of an assignment: `user?.name = \"x\"` is a SyntaxError.",
  "It treats only `null` and `undefined` as missing: `\"\"?.length` is 0, and `0?.toFixed(1)` works."
 ],
 "definitions": [
  {"term": "Optional chaining", "definition": "The ?. operator, which returns undefined instead of throwing when the left side is null or undefined."},
  {"term": "Nullish", "definition": "Either null or undefined."},
  {"term": "Short-circuit", "definition": "Stopping evaluation early once the result is known."}
 ],
 "visual": {"object": "object-030", "title": "Optional chaining laboratory", "caption": "Switch between objects with and without nested data and compare a plain chain with an optional chain."},
 "examples": [
  EX("safe-read", "Read nested data safely", "?. returns undefined instead of throwing.", """
    const orders = [
      { id: 1, delivery: { city: "Leeds" } },
      { id: 2 }
    ];
    for (const order of orders) {
      console.log(order.id, order.delivery?.city);
    }
   """, ["1 Leeds", "2 undefined"], ["Writing order?.delivery.city, which still throws when delivery is missing."], "Print \"Collect in store\" when there is no city.", ["optional chaining"], "safe property access", "order tracking"),
  EX("with-fallback", "Add a fallback", "?? supplies a value when the chain gives undefined.", """
    const profile = { name: "Grace", social: null };
    const handle = profile.social?.handle ?? "(none)";
    console.log(handle);
   """, ["(none)"], ["Using || when an empty string handle is valid."], "Give profile a social object with a handle.", ["optional chaining", "nullish coalescing"], "fallbacks", "profile page"),
  EX("optional-call", "Optional method call", "?.() calls a function only if it exists.", """
    const plugins = [
      { name: "spellcheck", init() { return "spellcheck ready"; } },
      { name: "theme" }
    ];
    for (const p of plugins) {
      console.log(p.name, p.init?.() ?? "no init");
    }
   """, ["spellcheck spellcheck ready", "theme no init"], ["Calling p.init() directly, which throws for plugins without init."], "Add a third plugin with an init function.", ["optional call"], "optional calls", "plugin loader", difficulty="intermediate"),
  EX("optional-index", "Optional indexing", "?.[ ] reads an index only when the array exists.", """
    const responses = [{ items: ["a", "b"] }, { items: null }];
    console.log(responses[0].items?.[0]);
    console.log(responses[1].items?.[0]);
    console.log(responses[5]?.items);
   """, ["a", "undefined", "undefined"], ["Expecting ?. to protect against an index that is out of range; that already gives undefined."], "Print the length of each items list, defaulting to 0.", ["optional chaining", "arrays"], "optional indexing", "search results", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "stop-the-crash", "title": "Stop the crash", "objective": "Use optional chaining where data may be missing.",
   "starter": """
    const users = [{ name: "Ada", manager: { name: "Grace" } }, { name: "Alan" }];
    for (const u of users) {
      console.log(`${u.name} reports to ${u.manager.name}`);
    }
   """,
   "prediction": {"question": "What happens with the starter?", "options": ["Both lines print", "The first line prints, then a TypeError", "Nothing prints", "It prints undefined twice"], "answer": 1, "explanation": "Alan has no manager, so reading .name of undefined throws."},
   "instructions": ["Predict, then run.", "Make it print `Ada reports to Grace` and `Alan reports to nobody`.", "Press **Run Tests**."],
   "sampleInput": "two users", "expectedOutput": "Ada reports to Grace\nAlan reports to nobody",
   "hints": ["Which user has no manager?", "Use ?. before name.", "u.manager?.name ?? \"nobody\""],
   "solution": """
    const users = [{ name: "Ada", manager: { name: "Grace" } }, { name: "Alan" }];
    for (const u of users) {
      console.log(`${u.name} reports to ${u.manager?.name ?? "nobody"}`);
    }
   """,
   "tests": [{"name": "Prints both lines", "kind": "output", "expect": ["Ada reports to Grace", "Alan reports to nobody"]}]},
  {"type": "B", "slug": "first-tag", "title": "First tag or none", "objective": "Combine optional indexing and a fallback.",
   "starter": """
    function firstTag(post) {
      // TODO: return the first tag, or "untagged"
    }
    console.log(firstTag({ tags: ["news", "js"] }));
    console.log(firstTag({}));
   """,
   "instructions": ["Return `post.tags[0]` safely, or `\"untagged\"` when there are no tags.", "Expected output: `news` then `untagged`.", "Press **Run Tests**."],
   "sampleInput": "two posts", "expectedOutput": "news\nuntagged",
   "hints": ["tags may be missing.", "Use ?.[0].", "return post.tags?.[0] ?? \"untagged\";"],
   "solution": """
    function firstTag(post) {
      return post.tags?.[0] ?? "untagged";
    }
    console.log(firstTag({ tags: ["news", "js"] }));
    console.log(firstTag({}));
   """,
   "tests": [{"name": "Prints both", "kind": "output", "expect": ["news", "untagged"]}, {"name": "Empty list", "kind": "value", "expr": "firstTag({ tags: [] })", "expect": "untagged"}, {"name": "Null tags", "kind": "value", "expr": "firstTag({ tags: null })", "expect": "untagged"}]},
  {"type": "C", "slug": "shipping-label", "title": "Shipping label", "objective": "Build a safe formatter for partial data.",
   "starter": """
    // Write shippingLabel(order)
   """,
   "instructions": ["`shippingLabel(order)` returns `\"NAME, CITY\"` using `order.customer.name` and `order.customer.address.city`.", "Use `\"Guest\"` when the name is missing and `\"No address\"` when the city is missing. It must not throw even for `shippingLabel()`.", "Print `shippingLabel({ customer: { name: \"Ada\", address: { city: \"York\" } } })` and `shippingLabel({ customer: { name: \"Alan\" } })`.", "Press **Run Tests**."],
   "sampleInput": "two orders", "expectedOutput": "Ada, York\nAlan, No address",
   "hints": ["Chain ?. at every level that can be missing.", "order itself may be undefined: order?.customer.", "Use ?? for each fallback."],
   "solution": """
    function shippingLabel(order) {
      const name = order?.customer?.name ?? "Guest";
      const city = order?.customer?.address?.city ?? "No address";
      return `${name}, ${city}`;
    }
    console.log(shippingLabel({ customer: { name: "Ada", address: { city: "York" } } }));
    console.log(shippingLabel({ customer: { name: "Alan" } }));
   """,
   "tests": [{"name": "Prints both labels", "kind": "output", "expect": ["Ada, York", "Alan, No address"]}, {"name": "No order", "kind": "value", "expr": "shippingLabel()", "expect": "Guest, No address"}]}
 ],
 "prediction": {"code": "const a = null;\nconsole.log(a?.b.c.d);\n", "question": "What is printed?", "options": ["undefined", "A TypeError", "null", "An empty line"], "answer": 0, "explanation": "a is null, so ?. short-circuits the whole chain and gives undefined."},
 "debugging": "debug-043",
 "scenario": {"title": "Partial API data", "text": "Profile data arrives from several services and optional sections are often missing. Optional chaining reads those sections safely, while required fields are read normally so their absence is still noticed.", "code": "const profile = { id: 9, prefs: undefined };\nconst lang = profile.prefs?.language ?? \"en\";\nconsole.log(profile.id, lang);\n"},
 "quiz": [
  Q("q-043-1", "Predict the output", "What is printed?", ["undefined", "A TypeError", "null", "\"\""], 0, ["Correct.", "?. prevents the error.", "It gives undefined.", "It gives undefined."], 'const u = {};\nconsole.log(u.address?.city);'),
  Q("q-043-2", "Predict the output", "What happens?", ["undefined is printed", "A TypeError is thrown", "null is printed", "Nothing"], 1, ["The ?. is in the wrong place.", "Correct: u?.address is undefined, then .city throws.", "Not printed.", "It throws."], 'const u = {};\nconsole.log(u?.address.city);'),
  Q("q-043-3", "Concept", "Which values make ?. stop and return undefined?", ["Any falsy value", "null and undefined", "Only undefined", "Empty objects"], 1, ["0 and \"\" continue.", "Correct.", "null too.", "Objects continue."]),
  Q("q-043-4", "Identify the bug", "Why is this a SyntaxError?", ["?. cannot be used when assigning", "name is reserved", "Missing semicolon", "user is const"], 0, ["Correct.", "It is not.", "Not the cause.", "Not the cause."], 'const user = {};\nuser?.name = "Ada";'),
  Q("q-043-5", "Predict the output", "What is printed?", ["undefined", "ok", "An error", "function"], 1, ["The method exists.", "Correct.", "The call is safe.", "It is called."], 'const api = { ping() { return "ok"; } };\nconsole.log(api.ping?.());'),
  Q("q-043-6", "Compare two solutions", "An order must always have an id. Which read is better?", ["order?.id?.toString()", "order.id.toString()", "order?.[\"id\"]", "String(order?.id ?? \"\")"], 1, ["Hides a bug if id is missing.", "Correct: a missing required id should fail loudly.", "Still hides it.", "Silently produces \"\"."])
 ],
 "summary": ["?. returns undefined instead of throwing when the left side is nullish.", "Works for properties, brackets and calls.", "Pair it with ?? for a fallback.", "Use it only where data is genuinely optional."],
 "relatedProject": "project-09", "next": "lesson-044",
 "prompts": PR("optional chaining", "Explain optional chaining with a customer address example, including short-circuiting.", "Give me six snippets with ?. in different positions and ask which throw and which print undefined.", "I added ?. but my code still throws TypeError: Cannot read properties of undefined.", "Create three exercises that read partial API responses safely.", "Review my code for places where ?. hides bugs and places where it is genuinely needed.")
}
D43 = {"id": "debug-043", "slug": "chain-still-crashes", "lesson": "lesson-043", "level": 2, "category": "Optional chaining", "title": "Optional chaining in the wrong place",
 "problem": "The team added ?. to stop a crash for guests, but the receipt still throws a TypeError for guest orders.",
 "reproduce": ["Press **Run Code**.", "Read the error message.", "Work out which value is undefined and where the ?. sits."],
 "expected": "Receipt for Guest", "actual": "TypeError: Cannot read properties of undefined (reading 'name')",
 "broken": """
  const order = { id: 11, total: 18 };
  const name = order?.customer.name ?? "Guest";
  console.log(`Receipt for ${name}`);
 """,
 "fixed": """
  const order = { id: 11, total: 18 };
  const name = order.customer?.name ?? "Guest";
  console.log(`Receipt for ${name}`);
 """,
 "hints": ["Is order missing, or is order.customer missing?", "?. protects only the access directly after it.", "Move ?. to after customer."],
 "tests": [{"name": "Prints the guest receipt", "kind": "output", "expect": ["Receipt for Guest"]}, {"name": "name is Guest", "kind": "value", "expr": "name", "expect": "Guest"}],
 "rootCause": "The ?. guarded order, which exists. The missing value was order.customer, and reading .name from it still threw.",
 "prevention": ["Put ?. directly after the value that may be missing.", "Read the error message: it names the property being read.", "Do not add ?. to values that must exist."]}

# ------------------------------------------------------------------ Lesson 44
L44 = {
 "number": 44,
 "openingQuestion": "A user sets their volume to 0. Your code writes volume || 50 and the music plays at 50. What went wrong?",
 "objective": "Choose between ||, ?? and default parameters, and use ??= and ||= to fill in missing values without overwriting valid zeros and empty strings.",
 "prerequisites": ["lesson-012", "lesson-043"], "estimatedMinutes": 35, "skills": ["nullish-coalescing"],
 "starter": {"code": "const volume = 0;\nconsole.log(volume || 50);\nconsole.log(volume ?? 50);\n", "note": "|| falls back for any falsy value; ?? falls back only for null and undefined."},
 "beginner": [
  "`a || b` returns b whenever a is **falsy**: false, 0, \"\", null, undefined or NaN.",
  "`a ?? b` (**nullish coalescing**) returns b only when a is `null` or `undefined`. Zero, empty strings and false are kept.",
  "**Default parameters** give a parameter a value when the argument is missing or undefined: `function greet(name = \"friend\")`.",
  "`x ??= value` assigns only if x is nullish; `x ||= value` assigns if x is falsy."
 ],
 "professional": [
  "Choose by meaning: if 0 or \"\" is a valid value, use ??. If any falsy value should be replaced, use ||.",
  "?? cannot be mixed directly with || or && without parentheses: `a || b ?? c` is a SyntaxError.",
  "Default parameters are evaluated at call time, so `function f(list = [])` gets a fresh array on every call, and defaults can refer to earlier parameters.",
  "Passing `null` does not trigger a default parameter; only `undefined` does."
 ],
 "definitions": [
  {"term": "Nullish coalescing", "definition": "The ?? operator, which returns its right side only when the left side is null or undefined."},
  {"term": "Falsy", "definition": "A value treated as false in a condition: false, 0, -0, 0n, \"\", null, undefined and NaN."},
  {"term": "Default parameter", "definition": "A value used for a parameter when its argument is undefined."},
  {"term": "Logical assignment", "definition": "The ??=, ||= and &&= operators, which assign only under a condition."}
 ],
 "visual": {"object": "object-030", "title": "Fallback laboratory", "caption": "Try 0, \"\", false, null and undefined on the left of || and ?? and compare the results side by side."},
 "examples": [
  EX("or-vs-nullish", "|| versus ??", "Only ?? keeps valid falsy values.", """
    const values = [0, "", false, null, undefined, 7];
    for (const v of values) {
      console.log(String(v), "|", v || "fallback", "|", v ?? "fallback");
    }
   """, ["0 | fallback | 0", " | fallback | ", "false | fallback | false", "null | fallback | fallback", "undefined | fallback | fallback", "7 | 7 | 7"], ["Using || for numbers where 0 is meaningful."], "Add NaN to the list and predict both columns.", ["nullish coalescing", "falsy"], "choosing a fallback", "settings form"),
  EX("default-params", "Default parameters", "Defaults apply when the argument is missing or undefined, not null.", """
    function makeBadge(name, color = "blue") {
      return `${name} [${color}]`;
    }
    console.log(makeBadge("Ada"));
    console.log(makeBadge("Grace", undefined));
    console.log(makeBadge("Alan", null));
   """, ["Ada [blue]", "Grace [blue]", "Alan [null]"], ["Expecting null to trigger the default."], "Make null fall back too by using color ?? \"blue\" inside.", ["default parameters"], "default parameters", "badge maker"),
  EX("logical-assignment", "Fill in missing values", "??= assigns only when the value is nullish.", """
    const config = { retries: 0, timeout: null };
    config.retries ??= 3;
    config.timeout ??= 5000;
    config.label ||= "default";
    console.log(config);
   """, ["{retries: 0, timeout: 5000, label: \"default\"}"], ["Using ||= on retries, which would replace the intentional 0."], "Change retries to ||= and see what happens.", ["logical assignment"], "filling defaults", "network client", difficulty="intermediate"),
  EX("defaults-refer", "Defaults can use earlier parameters", "Each default is evaluated when the function is called.", """
    function range(start, end = start + 3, step = 1) {
      const out = [];
      for (let i = start; i < end; i += step) out.push(i);
      return out;
    }
    console.log(range(2));
    console.log(range(0, 10, 4));
   """, ["[2, 3, 4]", "[0, 4, 8]"], ["Referring to a later parameter in a default, which throws a ReferenceError."], "Call range(5, undefined, 2).", ["default parameters"], "computed defaults", "chart axis", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "keep-zero-quantity", "title": "Keep a zero quantity", "objective": "Replace || with ?? where 0 is valid.",
   "starter": """
    const item = { name: "Pen", qty: 0 };
    const qty = item.qty || 1;
    console.log(`${item.name} x${qty}`);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Pen x0", "Pen x1", "Pen xundefined", "An error"], "answer": 1, "explanation": "0 is falsy, so || falls back to 1."},
   "instructions": ["Predict, then run.", "Keep the fallback of 1 for missing quantities, but print `Pen x0` here.", "Press **Run Tests**."],
   "sampleInput": "qty 0", "expectedOutput": "Pen x0",
   "hints": ["Which values does || replace?", "?? replaces only null and undefined.", "item.qty ?? 1"],
   "solution": """
    const item = { name: "Pen", qty: 0 };
    const qty = item.qty ?? 1;
    console.log(`${item.name} x${qty}`);
   """,
   "tests": [{"name": "Prints Pen x0", "kind": "output", "expect": ["Pen x0"]}, {"name": "Uses ??", "kind": "check", "code": "return /qty\\s*\\?\\?\\s*1/.test(__jspa.source)"}]},
  {"type": "B", "slug": "greeting-default", "title": "Greeting with defaults", "objective": "Use default parameters.",
   "starter": """
    function greet(name, greeting) {
      return `${greeting}, ${name}!`;
    }
    console.log(greet("Ada"));
    console.log(greet("Linus", "Hei"));
   """,
   "instructions": ["Give `greeting` the default `\"Hello\"` and `name` the default `\"friend\"`.", "Expected: `Hello, Ada!` then `Hei, Linus!`.", "Press **Run Tests**."],
   "sampleInput": "two calls", "expectedOutput": "Hello, Ada!\nHei, Linus!",
   "hints": ["Defaults go in the parameter list.", "name = \"friend\"", "function greet(name = \"friend\", greeting = \"Hello\")"],
   "solution": """
    function greet(name = "friend", greeting = "Hello") {
      return `${greeting}, ${name}!`;
    }
    console.log(greet("Ada"));
    console.log(greet("Linus", "Hei"));
   """,
   "tests": [{"name": "Prints both", "kind": "output", "expect": ["Hello, Ada!", "Hei, Linus!"]}, {"name": "No arguments", "kind": "value", "expr": "greet()", "expect": "Hello, friend!"}]},
  {"type": "C", "slug": "normalize-options", "title": "Normalise options", "objective": "Fill in missing options without overwriting valid falsy values.",
   "starter": """
    // Write normalizeOptions(options = {})
   """,
   "instructions": ["Return a new object with `pageSize` (default 20), `query` (default \"\") and `showArchived` (default false).", "Keep values like 0, \"\" and false that the caller passed; replace only null or undefined. Do not change the input.", "Print `normalizeOptions({ pageSize: 0, query: null })`.", "Press **Run Tests**."],
   "sampleInput": "{ pageSize: 0, query: null }", "expectedOutput": "{pageSize: 0, query: \"\", showArchived: false}",
   "hints": ["Use ?? for each field.", "Build and return a new object.", "pageSize: options.pageSize ?? 20"],
   "solution": """
    function normalizeOptions(options = {}) {
      return {
        pageSize: options.pageSize ?? 20,
        query: options.query ?? "",
        showArchived: options.showArchived ?? false
      };
    }
    console.log(normalizeOptions({ pageSize: 0, query: null }));
   """,
   "tests": [{"name": "Prints the options", "kind": "output", "expect": ["{pageSize: 0, query: \"\", showArchived: false}"]}, {"name": "No argument", "kind": "value", "expr": "normalizeOptions()", "expect": {"pageSize": 20, "query": "", "showArchived": False}}, {"name": "Keeps true", "kind": "value", "expr": "normalizeOptions({ showArchived: true }).showArchived", "expect": True}]}
 ],
 "prediction": {"code": "let a = 0;\nlet b = 0;\na ||= 5;\nb ??= 5;\nconsole.log(a, b);\n", "question": "What is printed?", "options": ["5 5", "0 0", "5 0", "0 5"], "answer": 2, "explanation": "0 is falsy, so ||= assigns 5; 0 is not nullish, so ??= leaves b alone."},
 "debugging": "debug-044",
 "scenario": {"title": "User preferences", "text": "A media player stores volume, playback speed and captions. A volume of 0 and captions turned off are real choices, so the code uses ?? to fill only settings the user never chose.", "code": "const saved = { volume: 0, captions: false };\nconst volume = saved.volume ?? 50;\nconst speed = saved.speed ?? 1;\nconsole.log(volume, speed, saved.captions ?? true);\n"},
 "quiz": [
  Q("q-044-1", "Predict the output", "What is printed?", ["0", "10", "undefined", "null"], 0, ["Correct: 0 is not nullish.", "?? keeps 0.", "It is 0.", "It is 0."], 'console.log(0 ?? 10);'),
  Q("q-044-2", "Predict the output", "What is printed?", ["\"\"", "none", "undefined", "An empty line"], 1, ["|| replaces \"\".", "Correct.", "It gives none.", "|| replaces it."], 'console.log("" || "none");'),
  Q("q-044-3", "Concept", "Which argument makes a default parameter apply?", ["null", "0", "undefined", "false"], 2, ["null is passed through.", "0 is a value.", "Correct.", "false is a value."]),
  Q("q-044-4", "Identify the bug", "Why is this a SyntaxError?", ["?? cannot be mixed with || without parentheses", "a is undefined", "c is reserved", "?? needs a semicolon"], 0, ["Correct: write (a || b) ?? c.", "Not the cause.", "It is not.", "Not the cause."], 'const a = null, b = 0, c = 1;\nconsole.log(a || b ?? c);'),
  Q("q-044-5", "Predict the output", "What is printed?", ["{n: 0}", "{n: 1}", "{}", "An error"], 0, ["Correct: ??= does not replace 0.", "0 is not nullish.", "n exists.", "Valid."], 'const o = { n: 0 };\no.n ??= 1;\nconsole.log(o);'),
  Q("q-044-6", "Compare two solutions", "A discount of 0% is valid. Which line is correct?", ["const d = input.discount || 10;", "const d = input.discount ?? 10;", "const d = input.discount && 10;", "const d = !input.discount ? 10 : 0;"], 1, ["Replaces 0 with 10.", "Correct.", "Gives 0 or 10 for the wrong reasons.", "Loses the real discount."])
 ],
 "summary": ["|| replaces any falsy value.", "?? replaces only null and undefined.", "Default parameters apply for undefined arguments.", "??= and ||= fill in values conditionally."],
 "relatedProject": "project-09", "next": "lesson-045",
 "prompts": PR("nullish coalescing and default values", "Explain || versus ?? and default parameters using a settings example with zeros and empty strings.", "Give me six snippets mixing ||, ??, ??= and defaults and ask what each prints.", "My setting of 0 keeps being replaced by the default value.", "Create three exercises that normalise options objects.", "Review my code for || fallbacks that should be ?? and for defaults that miss null.")
}
D44 = {"id": "debug-044", "slug": "free-shipping-charged", "lesson": "lesson-044", "level": 2, "category": "Fallback", "title": "Free shipping gets charged",
 "problem": "Some products have a shipping cost of 0, but checkout charges the standard 4.99 for them.",
 "reproduce": ["Press **Run Code**.", "Check the shipping value for the ebook.", "Look at how the fallback is written."],
 "expected": "Ebook shipping: 0", "actual": "Ebook shipping: 4.99",
 "broken": """
  const product = { name: "Ebook", shipping: 0 };
  function shippingFor(p) {
    return p.shipping || 4.99;
  }
  const cost = shippingFor(product);
  console.log(`${product.name} shipping: ${cost}`);
 """,
 "fixed": """
  const product = { name: "Ebook", shipping: 0 };
  function shippingFor(p) {
    return p.shipping ?? 4.99;
  }
  const cost = shippingFor(product);
  console.log(`${product.name} shipping: ${cost}`);
 """,
 "hints": ["What does 0 || 4.99 evaluate to?", "|| treats 0 as missing.", "Use ?? so only a missing shipping value falls back."],
 "tests": [{"name": "Prints shipping 0", "kind": "output", "expect": ["Ebook shipping: 0"]}, {"name": "Missing shipping still defaults", "kind": "value", "expr": "shippingFor({})", "expect": 4.99}],
 "rootCause": "|| replaces every falsy value, including the valid shipping cost 0.",
 "prevention": ["Use ?? when 0, \"\" or false are valid values.", "Write a test with a zero value.", "Decide explicitly what 'missing' means for each field."]}

# ------------------------------------------------------------------ Lesson 45
L45 = {
 "number": 45,
 "openingQuestion": "You need to know whether a username is already taken, and how many times each word appears in a review. Is an array the best tool for either?",
 "objective": "Use Set for unique values and fast membership checks, Map for key-value data with any key type, and convert between them and arrays.",
 "prerequisites": ["lesson-030", "lesson-042"], "estimatedMinutes": 45, "skills": ["sets-maps"],
 "starter": {"code": "const tags = new Set([\"js\", \"css\", \"js\"]);\nconsole.log(tags.size, tags.has(\"css\"));\nconst stock = new Map();\nstock.set(\"apple\", 12);\nstock.set(\"pear\", 0);\nconsole.log(stock.get(\"apple\"), stock);\n", "note": "A Set stores each value once; a Map stores values under keys."},
 "beginner": [
  "A **Set** holds unique values. `add` ignores duplicates, `has` checks membership, `delete` removes a value and `size` counts them.",
  "`[...new Set(list)]` is the standard way to remove duplicates from an array.",
  "A **Map** stores key-value pairs: `map.set(key, value)`, `map.get(key)`, `map.has(key)`, `map.delete(key)` and `map.size`.",
  "Loop over either with `for...of`. A Map gives `[key, value]` pairs: `for (const [word, count] of counts)`."
 ],
 "professional": [
  "Map keys can be any value (objects, numbers) and keep insertion order; plain object keys are always strings or symbols and can collide with inherited names like `constructor`.",
  "Set and Map compare keys with SameValueZero: `NaN` matches `NaN`, but two different objects with the same contents are different keys.",
  "`set.has(x)` is typically constant time, while `array.includes(x)` scans the array. For repeated lookups in large lists, build a Set once.",
  "Maps and Sets do not convert to JSON directly: `JSON.stringify(new Map())` gives `{}`. Convert with `Object.fromEntries(map)` or `[...set]` first."
 ],
 "definitions": [
  {"term": "Set", "definition": "A collection of unique values."},
  {"term": "Map", "definition": "A collection of key-value pairs where keys can be any type."},
  {"term": "Membership check", "definition": "Testing whether a value is in a collection, e.g. set.has(value)."},
  {"term": "Entries", "definition": "The [key, value] pairs of a Map or object."}
 ],
 "visual": {"object": "object-031", "title": "Set operations explorer", "caption": "Edit two sets and see their union, intersection and difference, and watch duplicates disappear."},
 "examples": [
  EX("unique", "Remove duplicates", "A Set keeps only the first copy of each value.", """
    const visits = ["home", "shop", "home", "cart", "shop"];
    const pages = new Set(visits);
    console.log(pages.size);
    console.log([...pages]);
   """, ["3", "[\"home\", \"shop\", \"cart\"]"], ["Expecting a Set to keep duplicates or to sort the values."], "Count how many visits were repeats.", ["Set", "unique values"], "removing duplicates", "analytics"),
  EX("membership", "Fast membership checks", "has answers 'is this in the collection?'.", """
    const taken = new Set(["ada", "grace", "linus"]);
    for (const name of ["alan", "grace"]) {
      console.log(name, taken.has(name) ? "taken" : "available");
    }
    taken.add("alan");
    console.log(taken.size);
   """, ["alan available", "grace taken", "4"], ["Using taken[name], which reads a property, not a member."], "Delete linus and print the size.", ["Set", "has"], "membership", "sign-up form"),
  EX("word-count", "Count with a Map", "get with a fallback plus set is the counting pattern.", """
    const words = "the cat and the hat and the bat".split(" ");
    const counts = new Map();
    for (const w of words) {
      counts.set(w, (counts.get(w) ?? 0) + 1);
    }
    console.log(counts.get("the"), counts.get("dog"));
    console.log(counts);
   """, ["3 undefined", "Map(5) {\"the\" => 3, \"cat\" => 1, \"and\" => 2, \"hat\" => 1, \"bat\" => 1}"], ["Writing counts[w]++, which sets object properties on the Map instead of entries."], "Print only words that appear more than once.", ["Map", "counting"], "counting with Map", "review analysis", difficulty="intermediate"),
  EX("object-keys", "Objects as keys", "A Map can use objects as keys; a plain object cannot.", """
    const ada = { name: "Ada" };
    const grace = { name: "Grace" };
    const lastSeen = new Map([[ada, "Mon"], [grace, "Tue"]]);
    console.log(lastSeen.get(ada));
    console.log(lastSeen.get({ name: "Ada" }));
   """, ["Mon", "undefined"], ["Expecting a new object with the same contents to find the entry."], "Loop over lastSeen and print each name and day.", ["Map", "references"], "object keys", "presence tracker", difficulty="advanced"),
  EX("convert", "Convert to and from objects", "Object.entries and Object.fromEntries bridge Maps and plain objects.", """
    const prices = { tea: 3, cake: 4 };
    const map = new Map(Object.entries(prices));
    map.set("scone", 2.5);
    console.log(map.size);
    console.log(Object.fromEntries(map));
    console.log(JSON.stringify(map));
   """, ["3", "{tea: 3, cake: 4, scone: 2.5}", "{}"], ["Sending a Map through JSON.stringify and losing all its data."], "Sort the entries by price before converting back.", ["Map", "Object.entries"], "conversion", "menu editor", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-unique-count", "title": "Fix the unique count", "objective": "Read a Set's size correctly.",
   "starter": """
    const emails = ["a@example.com", "b@example.com", "a@example.com"];
    const unique = new Set(emails);
    console.log(`Unique: ${unique.length}`);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Unique: 2", "Unique: 3", "Unique: undefined", "An error"], "answer": 2, "explanation": "Sets have size, not length."},
   "instructions": ["Predict, then run.", "Make it print `Unique: 2`.", "Press **Run Tests**."],
   "sampleInput": "three emails", "expectedOutput": "Unique: 2",
   "hints": ["Does a Set have a length property?", "Sets count with size.", "unique.size"],
   "solution": """
    const emails = ["a@example.com", "b@example.com", "a@example.com"];
    const unique = new Set(emails);
    console.log(`Unique: ${unique.size}`);
   """,
   "tests": [{"name": "Prints Unique: 2", "kind": "output", "expect": ["Unique: 2"]}]},
  {"type": "B", "slug": "stock-map", "title": "Stock levels with a Map", "objective": "Set, update and read Map entries.",
   "starter": """
    const stock = new Map([["apple", 5], ["pear", 2]]);
    // TODO: sell 2 apples, add 10 plums, remove pear
    console.log(stock);
   """,
   "instructions": ["Reduce apple by 2, add plum with 10, delete pear.", "Expected: `Map(2) {\"apple\" => 3, \"plum\" => 10}`.", "Press **Run Tests**."],
   "sampleInput": "two products", "expectedOutput": "Map(2) {\"apple\" => 3, \"plum\" => 10}",
   "hints": ["Read with get, write with set.", "stock.set(\"apple\", stock.get(\"apple\") - 2)", "stock.delete(\"pear\")"],
   "solution": """
    const stock = new Map([["apple", 5], ["pear", 2]]);
    stock.set("apple", stock.get("apple") - 2);
    stock.set("plum", 10);
    stock.delete("pear");
    console.log(stock);
   """,
   "tests": [{"name": "Prints the stock", "kind": "output", "expect": ["Map(2) {\"apple\" => 3, \"plum\" => 10}"]}, {"name": "No pear", "kind": "value", "expr": "stock.has(\"pear\")", "expect": False}]},
  {"type": "C", "slug": "group-by-category", "title": "Group by category", "objective": "Build a Map of arrays and a Set of members.",
   "starter": """
    // Write groupByCategory(items) and sharedTags(a, b)
   """,
   "instructions": ["`groupByCategory(items)` returns a Map from each category to an array of item names, in first-seen order.", "`sharedTags(a, b)` returns an array of the tags that appear in both arrays, without duplicates, in the order of `a`.", "Print `groupByCategory([{ name: \"Tea\", category: \"drink\" }, { name: \"Cake\", category: \"food\" }, { name: \"Juice\", category: \"drink\" }])` and `sharedTags([\"js\", \"web\", \"js\"], [\"js\", \"css\"])`.", "Press **Run Tests**."],
   "sampleInput": "three items, two tag lists", "expectedOutput": "Map(2) {\"drink\" => [\"Tea\", \"Juice\"], \"food\" => [\"Cake\"]}\n[\"js\"]",
   "hints": ["If the Map has no entry for a category yet, set it to [].", "Then push the name onto map.get(category).", "For sharedTags, build a Set from b and filter a Set of a."],
   "solution": """
    function groupByCategory(items) {
      const groups = new Map();
      for (const { name, category } of items) {
        if (!groups.has(category)) groups.set(category, []);
        groups.get(category).push(name);
      }
      return groups;
    }
    function sharedTags(a, b) {
      const inB = new Set(b);
      return [...new Set(a)].filter((t) => inB.has(t));
    }
    console.log(groupByCategory([{ name: "Tea", category: "drink" }, { name: "Cake", category: "food" }, { name: "Juice", category: "drink" }]));
    console.log(sharedTags(["js", "web", "js"], ["js", "css"]));
   """,
   "tests": [{"name": "Prints groups and shared tags", "kind": "output", "expect": ["Map(2) {\"drink\" => [\"Tea\", \"Juice\"], \"food\" => [\"Cake\"]}", "[\"js\"]"]}, {"name": "Empty input", "kind": "value", "expr": "groupByCategory([]).size", "expect": 0}, {"name": "No shared tags", "kind": "value", "expr": "sharedTags([\"a\"], [\"b\"])", "expect": []}]}
 ],
 "prediction": {"code": "const s = new Set([1, \"1\", 1, NaN, NaN]);\nconsole.log(s.size);\n", "question": "What is printed?", "options": ["2", "3", "4", "5"], "answer": 1, "explanation": "1 and \"1\" are different values; repeated 1 and NaN are stored once each, giving 1, \"1\" and NaN."},
 "debugging": "debug-045",
 "scenario": {"title": "Tracking unique visitors", "text": "An analytics page counts unique visitors with a Set and page views per path with a Map. Both update in constant time per event, and are converted to arrays or objects only when the report is saved as JSON.", "code": "const visitors = new Set();\nconst views = new Map();\nfor (const [user, path] of [[\"u1\", \"/\"], [\"u2\", \"/\"], [\"u1\", \"/shop\"]]) {\n  visitors.add(user);\n  views.set(path, (views.get(path) ?? 0) + 1);\n}\nconsole.log(visitors.size, Object.fromEntries(views));\n"},
 "quiz": [
  Q("q-045-1", "Predict the output", "What is printed?", ["3", "2", "1", "0"], 1, ["Duplicates are dropped.", "Correct.", "There are two distinct values.", "Values were added."], 'const s = new Set(["a", "b", "a"]);\nconsole.log(s.size);'),
  Q("q-045-2", "Predict the output", "What is printed?", ["true", "false", "undefined", "An error"], 1, ["Different objects are different keys.", "Correct.", "has returns a boolean.", "Valid."], 'const s = new Set([{ id: 1 }]);\nconsole.log(s.has({ id: 1 }));'),
  Q("q-045-3", "Concept", "Which is a reason to choose a Map over a plain object?", ["Maps are always faster to print", "Keys can be any type and size is built in", "Maps convert to JSON automatically", "Objects cannot hold numbers"], 1, ["Not a reason.", "Correct.", "They do not.", "They can."]),
  Q("q-045-4", "Identify the bug", "Why does this print undefined?", ["Maps use get, not brackets", "The key is misspelled", "Maps cannot store numbers", "set returns undefined"], 0, ["Correct: use m.get(\"a\").", "It is spelled correctly.", "They can.", "Not the cause."], 'const m = new Map([["a", 1]]);\nconsole.log(m["a"]);'),
  Q("q-045-5", "Predict the output", "What is printed?", ["[\"x\", \"y\"]", "[\"y\", \"x\"]", "{x, y}", "2"], 0, ["Correct: insertion order is kept.", "Order is insertion order.", "Spread gives an array.", "That is size."], 'const s = new Set();\ns.add("x").add("y").add("x");\nconsole.log([...s]);'),
  Q("q-045-6", "Compare two solutions", "You check 10,000 order ids against a list of 5,000 refunded ids. Which is better?", ["refunded.includes(id) for each order", "Build refundedSet = new Set(refunded), then refundedSet.has(id)", "Sort both and compare strings", "JSON.stringify both"], 1, ["Scans the whole list each time.", "Correct: one build, then fast lookups.", "More complex and slower to write.", "Not a membership check."])
 ],
 "summary": ["Set stores unique values; has, add, delete and size.", "Map stores key-value pairs with any key type.", "Spread a Set or Map to get an array.", "Convert Maps with Object.fromEntries before JSON."],
 "relatedProject": "project-09", "next": "lesson-046",
 "prompts": PR("Sets and Maps", "Explain Set and Map with examples of unique visitors and word counts, and when to choose them over arrays and objects.", "Give me six snippets with Set and Map, including object keys and NaN, and ask what each prints.", "My Map lookups return undefined even though I added the data.", "Create three exercises that count, group and de-duplicate data with Set and Map.", "Review my code for arrays and objects that would be clearer or faster as a Set or Map.")
}
D45 = {"id": "debug-045", "slug": "cart-count-always-zero", "lesson": "lesson-045", "level": 2, "category": "Map API", "title": "Cart quantities are always undefined",
 "problem": "The cart stores quantities in a Map, but the summary shows \"Mug: undefined\" after adding two mugs.",
 "reproduce": ["Press **Run Code**.", "Log the cart Map itself.", "Compare how values are written and how they are read."],
 "expected": "Mug: 2", "actual": "Mug: undefined",
 "broken": """
  const cart = new Map();
  function add(name) {
    cart[name] = (cart.get(name) ?? 0) + 1;
  }
  add("Mug");
  add("Mug");
  console.log(`Mug: ${cart.get("Mug")}`);
 """,
 "fixed": """
  const cart = new Map();
  function add(name) {
    cart.set(name, (cart.get(name) ?? 0) + 1);
  }
  add("Mug");
  add("Mug");
  console.log(`Mug: ${cart.get("Mug")}`);
 """,
 "hints": ["Log cart.size after adding.", "cart[name] = ... sets an ordinary property on the Map object, not an entry.", "Use cart.set(name, value)."],
 "tests": [{"name": "Prints Mug: 2", "kind": "output", "expect": ["Mug: 2"]}, {"name": "One entry", "kind": "value", "expr": "cart.size", "expect": 1}],
 "rootCause": "Bracket assignment created a property on the Map object instead of a Map entry, so cart.get never saw it and each add started from 0.",
 "prevention": ["Always use set and get with Maps.", "Check map.size while debugging.", "Wrap the Map in small functions so the API is used in one place."]}

if __name__ == "__main__":
    for L in (L41, L42, L43, L44, L45): write_lesson(L)
    for D in (D41, D42, D43, D44, D45): write_debug(D)
    print("module 9 written")
