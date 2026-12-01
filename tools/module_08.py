"""Module 8 · Objects and Structured Data (Lessons 36–40)."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR

# ------------------------------------------------------------------ Lesson 36
L36 = {
 "number": 36,
 "openingQuestion": "A customer has a name, an email, a city and a loyalty level. Should that be four separate variables, or one thing?",
 "objective": "Create objects with literal syntax, read and update properties with dot notation, add and delete properties, and print objects clearly.",
 "prerequisites": ["lesson-026", "lesson-030"], "estimatedMinutes": 40, "skills": ["objects"],
 "starter": {"code": "const customer = {\n  name: \"Ada\",\n  city: \"London\",\n  points: 120\n};\nconsole.log(customer.name);\ncustomer.points += 30;\nconsole.log(customer);\n", "note": "An object groups related values under names called properties."},
 "beginner": [
  "An **object** groups related values under names: `{ name: \"Ada\", points: 120 }`. Each name-value pair is a **property**; the name is the **key**.",
  "Read a property with dot notation: `customer.name`. Change it by assigning: `customer.points = 150;`.",
  "Add a new property just by assigning to it: `customer.email = \"ada@example.com\";`. Remove one with `delete customer.email;`.",
  "Reading a property that does not exist gives `undefined`, not an error. Reading a property of undefined is an error: `customer.address.city` fails if there is no address."
 ],
 "professional": [
  "Object keys are strings or symbols; `{ 1: \"a\" }` has the key \"1\". Property order follows insertion order for string keys, with integer-like keys first in ascending order.",
  "Shorthand properties (`{ name, city }`) and computed keys (`{ [field]: value }`) keep object literals concise.",
  "`const` objects can still be mutated. `Object.freeze(obj)` prevents changes (shallowly); in strict mode, writes to a frozen object throw.",
  "Prefer a consistent shape: create objects with all their properties up front (even with null values) instead of adding properties later. Engines optimise stable shapes and code is easier to reason about."
 ],
 "definitions": [
  {"term": "Object", "definition": "A collection of named values (properties)."},
  {"term": "Property", "definition": "A key and its value inside an object."},
  {"term": "Key", "definition": "The name of a property."},
  {"term": "Dot notation", "definition": "Reading or writing a property with object.key."},
  {"term": "Object literal", "definition": "Creating an object directly with curly braces."}
 ],
 "visual": {"object": "object-024", "title": "Object property inspector", "caption": "Type an object and see every key, value and type, plus what Object.keys, values and entries return."},
 "examples": [
  EX("create-read", "Create and read", "Dot notation reads a property; console.log shows the whole object.", """
    const book = { title: "Dune", author: "Frank Herbert", pages: 412 };
    console.log(book.title);
    console.log(book.pages > 300);
    console.log(book);
   """, ["Dune", "true", "{title: \"Dune\", author: \"Frank Herbert\", pages: 412}"], ["Putting quotes around the property in dot notation: book.\"title\"."], "Add a year property and print it.", ["object literal", "dot notation"], "objects", "library"),
  EX("update-add-delete", "Update, add and delete", "Objects change in place, even with const.", """
    const user = { name: "Grace", role: "viewer" };
    user.role = "editor";
    user.email = "grace@example.com";
    delete user.email;
    console.log(user);
    console.log(user.email);
   """, ["{name: \"Grace\", role: \"editor\"}", "undefined"], ["Expecting const to prevent property changes."], "Add a lastLogin property with a date string.", ["mutation", "delete"], "changing objects", "user admin"),
  EX("shorthand", "Shorthand properties", "When a variable has the same name as the key, write it once.", """
    const name = "Lamp";
    const price = 30;
    const product = { name, price, inStock: true };
    console.log(product);
   """, ["{name: \"Lamp\", price: 30, inStock: true}"], ["Writing { name: name } everywhere; shorthand is equivalent."], "Create a product from three variables with shorthand.", ["shorthand properties"], "object shorthand", "product form", difficulty="intermediate"),
  EX("missing-property", "Missing properties", "A missing property is undefined; going deeper throws.", """
    const order = { id: 7, total: 40 };
    console.log(order.discount);
    console.log(order.discount === undefined);
    console.log("total" in order, "discount" in order);
   """, ["undefined", "true", "true false"], ["Reading order.customer.name when there is no customer, which throws a TypeError."], "Add a discount and run again.", ["undefined", "in operator"], "missing properties", "checkout", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-the-property-name", "title": "Fix the property name", "objective": "Read the property that actually exists.",
   "starter": """
    const product = { name: "Kettle", price: 24.99, stock: 3 };
    console.log(`${product.name}: $${product.cost}`);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Kettle: $24.99", "Kettle: $undefined", "An error", "Kettle: $"], "answer": 1, "explanation": "There is no cost property, so it reads undefined."},
   "instructions": ["Predict, then run.", "Use the correct property so it prints `Kettle: $24.99`.", "Press **Run Tests**."],
   "sampleInput": "one product", "expectedOutput": "Kettle: $24.99",
   "hints": ["Which keys does product have?", "cost is not one of them.", "product.price"],
   "solution": """
    const product = { name: "Kettle", price: 24.99, stock: 3 };
    console.log(`${product.name}: $${product.price}`);
   """,
   "tests": [{"name": "Prints the price", "kind": "output", "expect": ["Kettle: $24.99"]}]},
  {"type": "B", "slug": "profile-updates", "title": "Profile updates", "objective": "Update, add and delete properties.",
   "starter": """
    const profile = { name: "Linus", city: "Helsinki", phone: "555-0100" };
    // TODO: change city to "Portland", add email "linus@example.com", delete phone
    console.log(profile);
   """,
   "instructions": ["Make the three changes in the comment.", "Expected: `{name: \"Linus\", city: \"Portland\", email: \"linus@example.com\"}`.", "Press **Run Tests**."],
   "sampleInput": "one profile", "expectedOutput": "{name: \"Linus\", city: \"Portland\", email: \"linus@example.com\"}",
   "hints": ["Assign to change or add.", "delete removes a property.", "profile.city = \"Portland\"; profile.email = \"...\"; delete profile.phone;"],
   "solution": """
    const profile = { name: "Linus", city: "Helsinki", phone: "555-0100" };
    profile.city = "Portland";
    profile.email = "linus@example.com";
    delete profile.phone;
    console.log(profile);
   """,
   "tests": [{"name": "Prints the profile", "kind": "output", "expect": ["{name: \"Linus\", city: \"Portland\", email: \"linus@example.com\"}"]}, {"name": "phone removed", "kind": "value", "expr": "\"phone\" in profile", "expect": False}]},
  {"type": "C", "slug": "make-product", "title": "Product factory", "objective": "Create objects with a consistent shape from a function.",
   "starter": """
    // Write createProduct(name, price, stock = 0)
   """,
   "instructions": ["`createProduct` returns `{ name, price, stock, inStock }` where inStock is stock > 0. Use shorthand properties.", "Trim the name and throw an Error \"Price must be a positive number\" when price is not a number above 0.", "Print `createProduct(\" Mug \", 8, 4)` and `createProduct(\"Jar\", 5)`.", "Press **Run Tests**."],
   "sampleInput": "two products", "expectedOutput": "{name: \"Mug\", price: 8, stock: 4, inStock: true}\n{name: \"Jar\", price: 5, stock: 0, inStock: false}",
   "hints": ["Validate first, then build the object.", "typeof price !== \"number\" || price <= 0", "return { name: name.trim(), price, stock, inStock: stock > 0 };"],
   "solution": """
    function createProduct(name, price, stock = 0) {
      if (typeof price !== "number" || !(price > 0)) throw new Error("Price must be a positive number");
      return { name: name.trim(), price, stock, inStock: stock > 0 };
    }
    console.log(createProduct(" Mug ", 8, 4));
    console.log(createProduct("Jar", 5));
   """,
   "tests": [{"name": "Prints both products", "kind": "output", "expect": ["{name: \"Mug\", price: 8, stock: 4, inStock: true}", "{name: \"Jar\", price: 5, stock: 0, inStock: false}"]}, {"name": "Rejects a bad price", "kind": "throws", "expr": "createProduct(\"X\", -1)"}, {"name": "Same keys every time", "kind": "value", "expr": "Object.keys(createProduct(\"A\", 1))", "expect": ["name", "price", "stock", "inStock"]}]}
 ],
 "prediction": {"code": "const a = { x: 1 };\na.y = a.x + 1;\ndelete a.x;\nconsole.log(a, a.x);\n", "question": "What is printed?", "options": ["{y: 2} undefined", "{x: 1, y: 2} 1", "{y: 2} 1", "An error"], "answer": 0, "explanation": "y is set to 2 before x is deleted; reading the deleted x gives undefined."},
 "debugging": "debug-036",
 "scenario": {"title": "Customer records", "text": "A loyalty app stores each customer as an object with the same properties. Screens read properties by name, and updates change one property without touching the rest.", "code": "const c = { name: \"Ada\", tier: \"silver\", points: 820 };\nif (c.points >= 800) c.tier = \"gold\";\nconsole.log(`${c.name} is ${c.tier}`);\n"},
 "quiz": [
  Q("q-036-1", "Predict the output", "What is printed?", ["Ada", "name", "undefined", "An error"], 0, ["Correct.", "The value is printed, not the key.", "The property exists.", "Valid code."], 'const u = { name: "Ada" };\nconsole.log(u.name);'),
  Q("q-036-2", "Predict the output", "What is printed?", ["null", "undefined", "An error", "\"\""], 1, ["Missing properties are undefined.", "Correct.", "Reading a missing property is not an error.", "It is undefined."], 'const u = { name: "Ada" };\nconsole.log(u.age);'),
  Q("q-036-3", "Concept", "Can you add a property to an object declared with const?", ["No", "Yes: const prevents reassigning the variable, not changing the object", "Only with delete", "Only numbers"], 1, ["You can.", "Correct.", "delete removes.", "Any value."]),
  Q("q-036-4", "Identify the bug", "Why does this throw TypeError: Cannot read properties of undefined?", ["order is undefined", "order.customer is undefined", "name is a reserved word", "Dot notation is wrong"], 1, ["order exists.", "Correct: there is no customer property.", "It is not reserved.", "It is fine."], 'const order = { id: 1 };\nconsole.log(order.customer.name);'),
  Q("q-036-5", "Predict the output", "What is printed?", ["{x: 1, y: 2}", "{x: x, y: y}", "An error", "[1, 2]"], 0, ["Correct: shorthand properties.", "Shorthand uses the values.", "Valid.", "It is an object."], 'const x = 1, y = 2;\nconsole.log({ x, y });'),
  Q("q-036-6", "Compare two solutions", "Which is the better way to keep a customer's details?", ["Four variables: name, email, city, points", "One object with four properties", "An array of four strings", "A single string"], 1, ["Hard to pass around together.", "Correct.", "Positions have no meaning.", "Hard to read and change."])
 ],
 "summary": ["Objects group related values under keys.", "Read and write with dot notation.", "Assign to add, delete to remove.", "Missing properties are undefined; going deeper throws."],
 "relatedProject": "project-09", "next": "lesson-037",
 "prompts": PR("JavaScript objects", "Explain objects, keys and dot notation with a customer record example.", "Give me six snippets that read, add, change and delete properties and ask what each prints.", "My code prints undefined for a property I am sure I set.", "Create three exercises that build and update objects for a shop.", "Review how my code creates objects and suggest a consistent shape.")
}
D36 = {"id": "debug-036", "slug": "points-never-update", "lesson": "lesson-036", "level": 2, "category": "Typo", "title": "Loyalty points never update",
 "problem": "After a purchase the customer should have 150 points, but the screen still shows 100.",
 "reproduce": ["Press **Run Code**.", "Log the whole customer object after the update.", "Compare the property names."],
 "expected": "Points: 150", "actual": "Points: 100",
 "broken": """
  const customer = { name: "Ada", points: 100 };
  customer.point = customer.points + 50;
  console.log("Points:", customer.points);
 """,
 "fixed": """
  const customer = { name: "Ada", points: 100 };
  customer.points = customer.points + 50;
  console.log("Points:", customer.points);
 """,
 "hints": ["Log customer. How many point-like properties are there?", "Assigning to a misspelled key silently creates a new property.", "Assign to customer.points."],
 "tests": [{"name": "Prints Points: 150", "kind": "output", "expect": ["Points: 150"]}, {"name": "No stray property", "kind": "value", "expr": "Object.keys(customer)", "expect": ["name", "points"]}],
 "rootCause": "A typo in the property name created a new property `point` instead of updating `points`; JavaScript does not warn about this.",
 "prevention": ["Log the whole object after updates.", "Use constants or TypeScript for property names in larger apps.", "Object.seal(obj) makes adding unknown properties fail in strict mode."]}

# ------------------------------------------------------------------ Lesson 37
L37 = {
 "number": 37,
 "openingQuestion": "A form has fields called name, email and phone. How can one line of code read whichever field the user just changed?",
 "objective": "Use bracket notation and computed keys for dynamic property names, iterate with Object.keys, values and entries, and add methods that use this.",
 "prerequisites": ["lesson-036"], "estimatedMinutes": 45, "skills": ["objects", "methods"],
 "starter": {"code": "const form = { name: \"Ada\", email: \"ada@example.com\" };\nconst field = \"email\";\nconsole.log(form[field]);\nfor (const [key, value] of Object.entries(form)) console.log(key, \"=\", value);\n", "note": "Brackets take an expression: the variable field holds the key to read."},
 "beginner": [
  "**Bracket notation** `obj[key]` reads a property whose name is in a variable or has spaces: `form[field]`, `scores[\"team a\"]`.",
  "A **computed key** in a literal uses brackets too: `{ [field]: value }` creates a property named by the variable's value.",
  "`Object.keys(obj)` gives an array of keys, `Object.values(obj)` the values and `Object.entries(obj)` [key, value] pairs, ready for loops and array methods.",
  "A **method** is a function stored in a property. Inside a regular method, `this` is the object the method was called on: `cart.total()`."
 ],
 "professional": [
  "`this` is decided by how a function is called, not where it is defined. `const f = cart.total; f();` loses `this`. Arrow functions do not have their own `this`, so do not use them as methods that need it.",
  "Using objects as dictionaries with user-supplied keys can collide with inherited names such as \"constructor\" or \"__proto__\". Use `Object.hasOwn(obj, key)`, `Object.create(null)` or a Map for arbitrary keys.",
  "`Object.fromEntries(entries)` turns pairs back into an object, so `Object.fromEntries(Object.entries(o).map(...))` transforms an object's values.",
  "Method shorthand (`total() { ... }`) is preferred in literals; getters (`get total() { ... }`) expose computed values as properties."
 ],
 "definitions": [
  {"term": "Bracket notation", "definition": "Reading or writing a property with obj[expression]."},
  {"term": "Computed key", "definition": "A property name calculated from an expression in [ ] inside an object literal."},
  {"term": "Object.entries", "definition": "Returns an array of [key, value] pairs for an object."},
  {"term": "Method", "definition": "A function stored as a property of an object."},
  {"term": "this", "definition": "Inside a regular method, the object the method was called on."}
 ],
 "visual": {"object": "object-024", "title": "Object property inspector", "caption": "Inspect an object's keys, values and entries and read a property by a key held in a variable."},
 "examples": [
  EX("bracket", "Reading a key from a variable", "Brackets evaluate the expression inside them.", """
    const prices = { small: 3, medium: 4, large: 5 };
    const size = "medium";
    console.log(prices[size]);
    console.log(prices.size);
    console.log(prices["lar" + "ge"]);
   """, ["4", "undefined", "5"], ["Writing prices.size, which looks for a key literally named size."], "Read the small price using a variable.", ["bracket notation"], "dynamic keys", "coffee sizes"),
  EX("computed-key", "Computed keys", "The key name comes from a variable.", """
    function update(state, field, value) {
      return { ...state, [field]: value };
    }
    const form = { name: "", email: "" };
    const next = update(form, "email", "ada@example.com");
    console.log(next);
    console.log(form.email === "");
   """, ["{name: \"\", email: \"ada@example.com\"}", "true"], ["Writing { field: value }, which creates a key called field."], "Update the name too.", ["computed keys", "spread"], "form state", "sign-up form", difficulty="intermediate"),
  EX("entries-loop", "Looping over an object", "Object.entries gives pairs for a for...of loop.", """
    const stock = { pens: 40, paper: 5, tape: 0 };
    for (const [item, qty] of Object.entries(stock)) {
      console.log(`${item}: ${qty === 0 ? "out" : qty}`);
    }
    const total = Object.values(stock).reduce((a, b) => a + b, 0);
    console.log("Units:", total);
   """, ["pens: 40", "paper: 5", "tape: out", "Units: 45"], ["Trying stock.forEach, which objects do not have."], "Print only items with fewer than 10 units.", ["Object.entries", "Object.values"], "object iteration", "stock room", difficulty="intermediate"),
  EX("methods-this", "Methods and this", "A method reads the object's own data through this.", """
    const cart = {
      items: [4, 10, 6],
      discount: 0.1,
      total() {
        const sum = this.items.reduce((a, b) => a + b, 0);
        return sum * (1 - this.discount);
      }
    };
    console.log(cart.total());
    cart.items.push(10);
    console.log(cart.total());
   """, ["18", "27"], ["Writing total: () => ... as an arrow function, where this is not the cart."], "Add an itemCount() method.", ["methods", "this"], "methods", "shopping cart", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "dot-to-bracket", "title": "Dot or brackets?", "objective": "Use bracket notation for a key held in a variable.",
   "starter": """
    const translations = { hello: "bonjour", thanks: "merci" };
    const word = "thanks";
    console.log(translations.word);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["merci", "undefined", "thanks", "An error"], "answer": 1, "explanation": "translations.word looks for a key named word, which does not exist."},
   "instructions": ["Predict, then run.", "Read the key stored in `word`. Expected: `merci`.", "Press **Run Tests**."],
   "sampleInput": "word = \"thanks\"", "expectedOutput": "merci",
   "hints": ["Dot notation uses the literal name after the dot.", "Brackets evaluate a variable.", "translations[word]"],
   "solution": """
    const translations = { hello: "bonjour", thanks: "merci" };
    const word = "thanks";
    console.log(translations[word]);
   """,
   "tests": [{"name": "Prints merci", "kind": "output", "expect": ["merci"]}]},
  {"type": "B", "slug": "settings-summary", "title": "Settings summary", "objective": "Loop over an object with Object.entries.",
   "starter": """
    const settings = { theme: "dark", fontSize: 16, sounds: false };
    // TODO: print each setting as "theme = dark" using Object.entries
   """,
   "instructions": ["Use `for (const [key, value] of Object.entries(settings))`.", "Print three lines: `theme = dark`, `fontSize = 16`, `sounds = false`.", "Press **Run Tests**."],
   "sampleInput": "three settings", "expectedOutput": "theme = dark\nfontSize = 16\nsounds = false",
   "hints": ["entries gives pairs.", "Destructure each pair into key and value.", "console.log(`${key} = ${value}`);"],
   "solution": """
    const settings = { theme: "dark", fontSize: 16, sounds: false };
    for (const [key, value] of Object.entries(settings)) {
      console.log(`${key} = ${value}`);
    }
   """,
   "tests": [{"name": "Prints three lines", "kind": "output", "expect": ["theme = dark", "fontSize = 16", "sounds = false"]}, {"name": "Uses Object.entries", "kind": "check", "code": r"return /Object\.entries\(/.test(__jspa.source)", "expectText": "Object.entries"}]},
  {"type": "C", "slug": "counter-object", "title": "Counter with methods", "objective": "Write an object with methods that use this.",
   "starter": """
    // Create const counter = { count: 0, step: 1, ... } with methods
   """,
   "instructions": ["`increment()` adds step to count and returns the new count; `reset()` sets count to 0; `setStep(n)` changes step and returns the counter itself so calls can chain.", "Run: `counter.increment(); counter.setStep(5).increment();` then print `counter.count` (6).", "Then reset and print `counter.count` (0).", "Press **Run Tests**."],
   "sampleInput": "increment, setStep(5), increment", "expectedOutput": "6\n0",
   "hints": ["Use method shorthand: increment() { ... }.", "Read and write this.count and this.step.", "setStep(n) { this.step = n; return this; }"],
   "solution": """
    const counter = {
      count: 0,
      step: 1,
      increment() {
        this.count += this.step;
        return this.count;
      },
      reset() {
        this.count = 0;
      },
      setStep(n) {
        this.step = n;
        return this;
      }
    };
    counter.increment();
    counter.setStep(5).increment();
    console.log(counter.count);
    counter.reset();
    console.log(counter.count);
   """,
   "tests": [{"name": "Prints 6 then 0", "kind": "output", "expect": ["6", "0"]}, {"name": "increment returns the count", "kind": "value", "expr": "counter.increment()", "expect": 5}, {"name": "setStep chains", "kind": "value", "expr": "counter.setStep(2) === counter", "expect": True}]}
 ],
 "prediction": {"code": "const key = \"b\";\nconst o = { a: 1, [key]: 2, key: 3 };\nconsole.log(Object.keys(o).join(\",\"), o[key], o.key);\n", "question": "What is printed?", "options": ["a,b,key 2 3", "a,key 3 3", "a,b 2 undefined", "a,key,key 2 3"], "answer": 0, "explanation": "[key] creates property b; key: creates a property literally named key."},
 "debugging": "debug-037",
 "scenario": {"title": "Generic form handler", "text": "One input handler updates any form field: it reads the field's name from the input and writes `state[name] = value`. Adding a new field to the form needs no new JavaScript.", "code": "const state = { name: \"\", email: \"\" };\nfunction onInput(name, value) { state[name] = value; }\nonInput(\"email\", \"ada@example.com\");\nconsole.log(state);\n"},
 "quiz": [
  Q("q-037-1", "Predict the output", "What is printed?", ["2", "undefined", "k", "An error"], 0, ["Correct: brackets read the key in k.", "Brackets evaluate k.", "The value is printed.", "Valid."], 'const o = { x: 2 };\nconst k = "x";\nconsole.log(o[k]);'),
  Q("q-037-2", "Concept", "What does Object.entries({ a: 1 }) return?", ["[\"a\"]", "[1]", "[[\"a\", 1]]", "{a: 1}"], 2, ["That is keys.", "That is values.", "Correct.", "It returns an array."]),
  Q("q-037-3", "Predict the output", "What is printed?", ["Ada", "undefined", "An error", "name"], 1, ["Arrow functions do not get the object as this.", "Correct: this is not the user here.", "It runs without an error in this sandbox.", "No."], 'const user = { name: "Ada", hi: () => this?.name };\nconsole.log(user.hi());'),
  Q("q-037-4", "Identify the bug", "Why does the object get a key called \"field\"?", ["Brackets are missing around field in the literal", "field is undefined", "Spread is wrong", "Objects cannot be updated"], 0, ["Correct: write { [field]: value }.", "It has a value.", "Spread is fine.", "They can."], 'const field = "email";\nconst next = { ...form, field: value };'),
  Q("q-037-5", "Predict the output", "What is printed?", ["3", "[1, 2]", "12", "undefined"], 0, ["Correct.", "reduce adds the values.", "Numbers are added.", "It returns."], 'console.log(Object.values({ a: 1, b: 2 }).reduce((s, v) => s + v, 0));'),
  Q("q-037-6", "Compare two solutions", "Keys come from user input (any string). Which is safest?", ["A plain object {}", "A Map", "An array", "A string"], 1, ["Can collide with inherited names like constructor.", "Correct.", "Indexes are numbers.", "Not a dictionary."])
 ],
 "summary": ["obj[key] reads a property whose name is in a variable.", "{ [key]: value } builds a computed key.", "Object.keys, values and entries turn objects into arrays.", "Methods use this to reach their object; avoid arrow functions as methods."],
 "relatedProject": "project-09", "next": "lesson-038",
 "prompts": PR("dynamic keys and methods", "Explain bracket notation, computed keys, Object.entries and methods with this, using a settings object.", "Give me six snippets with dynamic keys and this and ask what each prints.", "My object gets a property literally called field instead of the field's name.", "Create three exercises that loop over objects and use dynamic keys.", "Review my object code for dot-vs-bracket mistakes and for methods written as arrow functions.")
}
D37 = {"id": "debug-037", "slug": "method-loses-this", "lesson": "lesson-037", "level": 2, "category": "this binding", "title": "The cart total is NaN when used as a callback",
 "problem": "`cart.total()` works on its own, but passing `cart.total` to a helper that calls it prints NaN.",
 "reproduce": ["Press **Run Code**.", "Log this inside total.", "Compare calling cart.total() with calling the function on its own."],
 "expected": "Total: 30", "actual": "Total: NaN",
 "broken": """
  const cart = {
    prices: [10, 20],
    total() {
      let sum = 0;
      for (const p of this?.prices ?? [NaN]) sum += p;
      return sum;
    }
  };
  function show(getTotal) {
    console.log("Total:", getTotal());
  }
  show(cart.total);
 """,
 "fixed": """
  const cart = {
    prices: [10, 20],
    total() {
      let sum = 0;
      for (const p of this?.prices ?? [NaN]) sum += p;
      return sum;
    }
  };
  function show(getTotal) {
    console.log("Total:", getTotal());
  }
  show(() => cart.total());
 """,
 "hints": ["How is getTotal called inside show?", "getTotal() is a plain call with nothing before the dot, so this is not the cart.", "Pass a function that calls the method on the cart: () => cart.total(), or cart.total.bind(cart)."],
 "tests": [{"name": "Prints Total: 30", "kind": "output", "expect": ["Total: 30"]}],
 "rootCause": "`this` depends on how a function is called. Passing cart.total detaches the method from cart, so this was undefined when show called it.",
 "prevention": ["Wrap methods in arrow functions when passing them as callbacks.", "Or bind them: cart.total.bind(cart).", "Prefer functions that take data as parameters over methods that depend on this."]}

# ------------------------------------------------------------------ Lesson 38
L38 = {
 "number": 38,
 "openingQuestion": "An order has a customer, an address, and a list of items, each with its own price. How do you reach \"the price of the second item\" in data like that?",
 "objective": "Read and update nested objects and arrays, follow a path step by step, loop over nested collections, and print nested data clearly.",
 "prerequisites": ["lesson-037", "lesson-029"], "estimatedMinutes": 45, "skills": ["objects", "nested-data"],
 "starter": {"code": "const order = {\n  id: 1042,\n  customer: { name: \"Ada\", address: { city: \"London\" } },\n  items: [{ name: \"Mug\", price: 8 }, { name: \"Tea\", price: 5 }]\n};\nconsole.log(order.customer.address.city);\nconsole.log(order.items[1].price);\n", "note": "Read a path one step at a time: order → items → [1] → price."},
 "beginner": [
  "Real data is **nested**: objects inside objects, arrays inside objects, objects inside arrays.",
  "Follow a **path** one step at a time, using `.key` for objects and `[index]` for arrays: `order.items[1].price`.",
  "When a path fails, log each step (`order`, then `order.items`, then `order.items[1]`) to find the first one that is undefined.",
  "Loop over a nested array with for...of and read properties of each element; use nested loops for arrays inside arrays."
 ],
 "professional": [
  "JSON from APIs is nested data. Validate its shape at the boundary (required keys, types, array vs object) before the rest of the code trusts it.",
  "Deep paths couple code to data structure. Small accessor functions (`cityOf(order)`) localise that knowledge so a format change is fixed in one place.",
  "Optional chaining (`order.customer?.address?.city`, Lesson 43) safely reads paths that may be missing, but do not use it to hide data that must exist.",
  "`console.log` in the academy prints nested values; in browsers `console.dir(obj, { depth })` or `JSON.stringify(obj, null, 2)` help inspect deep structures."
 ],
 "definitions": [
  {"term": "Nested object", "definition": "An object stored as a property value inside another object."},
  {"term": "Path", "definition": "The sequence of keys and indexes that leads to a value, such as order.items[0].price."},
  {"term": "Array of objects", "definition": "A list whose elements are objects, the most common shape of app data."},
  {"term": "JSON", "definition": "A text format for nested data, using object and array syntax."},
  {"term": "Accessor function", "definition": "A small function that reads a value from a known place in a data structure."}
 ],
 "visual": {"object": "object-025", "title": "Nested object explorer", "caption": "See every path in a nested object, such as order.items[0].price, with the value at the end of it."},
 "examples": [
  EX("read-paths", "Reading nested paths", "Each . or [ ] moves one level deeper.", """
    const school = {
      name: "Hillside",
      classes: [
        { room: "A1", students: ["Ada", "Bo"] },
        { room: "B2", students: ["Cy"] }
      ]
    };
    console.log(school.classes[0].room);
    console.log(school.classes[0].students[1]);
    console.log(school.classes.length, school.classes[1].students.length);
   """, ["A1", "Bo", "2 1"], ["Forgetting the index: school.classes.room is undefined."], "Print the only student in B2.", ["nested data", "paths"], "nested paths", "school timetable"),
  EX("update-nested", "Updating nested values", "Assign at the end of a path.", """
    const profile = { name: "Ada", prefs: { theme: "light", alerts: { email: true } } };
    profile.prefs.theme = "dark";
    profile.prefs.alerts.sms = false;
    console.log(profile.prefs);
   """, ["{theme: \"dark\", alerts: {email: true, sms: false}}"], ["Replacing profile.prefs with a new object and losing alerts."], "Turn off email alerts.", ["nested update"], "nested updates", "settings page", difficulty="intermediate"),
  EX("loop-nested", "Looping over nested arrays", "Outer loop over orders, inner loop over items.", """
    const orders = [
      { id: 1, items: [{ price: 4 }, { price: 6 }] },
      { id: 2, items: [{ price: 15 }] }
    ];
    for (const order of orders) {
      let sum = 0;
      for (const item of order.items) sum += item.price;
      console.log(`Order ${order.id}: ${sum}`);
    }
   """, ["Order 1: 10", "Order 2: 15"], ["Looping over orders.items, which is undefined."], "Add a grand total of all orders.", ["nested loops"], "nested iteration", "order history", difficulty="intermediate"),
  EX("json", "Nested data as JSON", "JSON.stringify shows structure; JSON.parse reads it back.", """
    const order = { id: 7, items: [{ sku: "M1", qty: 2 }] };
    const text = JSON.stringify(order);
    console.log(text);
    const back = JSON.parse(text);
    console.log(back.items[0].qty);
   """, ["{\"id\":7,\"items\":[{\"sku\":\"M1\",\"qty\":2}]}", "2"], ["Reading text.items: the JSON string is text, not an object."], "Pretty-print with JSON.stringify(order, null, 2).", ["JSON"], "JSON", "API data", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-the-path", "title": "Fix the path", "objective": "Add the missing index to a nested path.",
   "starter": """
    const store = {
      name: "Corner Shop",
      shelves: [{ label: "Fruit", items: ["Apple", "Pear"] }, { label: "Bread", items: ["Rye"] }]
    };
    console.log(store.shelves.items[1]);
   """,
   "prediction": {"question": "What happens when the starter runs?", "options": ["Pear", "undefined", "TypeError: Cannot read properties of undefined", "Rye"], "answer": 2, "explanation": "store.shelves is an array, so store.shelves.items is undefined, and undefined[1] throws."},
   "instructions": ["Predict, then run and read the error.", "Fix the path so it prints `Pear`.", "Press **Run Tests**."],
   "sampleInput": "one store", "expectedOutput": "Pear",
   "hints": ["Log store.shelves. Is it an object or an array?", "You need to pick a shelf by index first.", "store.shelves[0].items[1]"],
   "solution": """
    const store = {
      name: "Corner Shop",
      shelves: [{ label: "Fruit", items: ["Apple", "Pear"] }, { label: "Bread", items: ["Rye"] }]
    };
    console.log(store.shelves[0].items[1]);
   """,
   "tests": [{"name": "Prints Pear", "kind": "output", "expect": ["Pear"]}, {"name": "No error", "kind": "noError"}]},
  {"type": "B", "slug": "shipping-label", "title": "Shipping label from nested data", "objective": "Read several nested values.",
   "starter": """
    const order = {
      id: "A-17",
      customer: { first: "Grace", last: "Hopper", address: { street: "1 Navy Way", city: "Arlington", zip: "22201" } },
      items: [{ name: "Notebook" }, { name: "Pen" }]
    };
    // TODO: print the three-line label
   """,
   "instructions": ["Print `Grace Hopper`, `1 Navy Way`, `Arlington 22201 (2 items)`.", "Read every value from `order`.", "Press **Run Tests**."],
   "sampleInput": "one order", "expectedOutput": "Grace Hopper\n1 Navy Way\nArlington 22201 (2 items)",
   "hints": ["The address is inside customer.", "Store order.customer.address in a short variable.", "const a = order.customer.address;"],
   "solution": """
    const order = {
      id: "A-17",
      customer: { first: "Grace", last: "Hopper", address: { street: "1 Navy Way", city: "Arlington", zip: "22201" } },
      items: [{ name: "Notebook" }, { name: "Pen" }]
    };
    const c = order.customer;
    const a = c.address;
    console.log(`${c.first} ${c.last}`);
    console.log(a.street);
    console.log(`${a.city} ${a.zip} (${order.items.length} items)`);
   """,
   "tests": [{"name": "Prints the label", "kind": "output", "expect": ["Grace Hopper", "1 Navy Way", "Arlington 22201 (2 items)"]}, {"name": "Not hard-coded", "kind": "check", "code": r"return (__jspa.source.match(/Arlington/g) || []).length === 1", "expectText": "the city appears only in the data"}]},
  {"type": "C", "slug": "course-report", "title": "Course report", "objective": "Summarise nested arrays of objects.",
   "starter": """
    const courses = [
      { title: "JS Basics", lessons: [{ mins: 12, done: true }, { mins: 20, done: true }, { mins: 15, done: false }] },
      { title: "DOM", lessons: [{ mins: 25, done: false }, { mins: 10, done: false }] }
    ];
   """,
   "instructions": ["Write `courseSummary(course)` returning `{ title, total, done, minutesLeft }` (counts of lessons and minutes of unfinished lessons).", "Print each course as `JS Basics: 2/3 done, 15 min left` and `DOM: 0/2 done, 35 min left`.", "Press **Run Tests**."],
   "sampleInput": "two courses", "expectedOutput": "JS Basics: 2/3 done, 15 min left\nDOM: 0/2 done, 35 min left",
   "hints": ["Loop over course.lessons inside the function.", "Count done lessons and add mins of the others.", "return { title: course.title, total: course.lessons.length, done, minutesLeft };"],
   "solution": """
    const courses = [
      { title: "JS Basics", lessons: [{ mins: 12, done: true }, { mins: 20, done: true }, { mins: 15, done: false }] },
      { title: "DOM", lessons: [{ mins: 25, done: false }, { mins: 10, done: false }] }
    ];
    function courseSummary(course) {
      let done = 0, minutesLeft = 0;
      for (const l of course.lessons) {
        if (l.done) done++;
        else minutesLeft += l.mins;
      }
      return { title: course.title, total: course.lessons.length, done, minutesLeft };
    }
    for (const c of courses) {
      const s = courseSummary(c);
      console.log(`${s.title}: ${s.done}/${s.total} done, ${s.minutesLeft} min left`);
    }
   """,
   "tests": [{"name": "Prints the report", "kind": "output", "expect": ["JS Basics: 2/3 done, 15 min left", "DOM: 0/2 done, 35 min left"]}, {"name": "courseSummary works alone", "kind": "value", "expr": "courseSummary({ title: \"X\", lessons: [] })", "expect": {"title": "X", "total": 0, "done": 0, "minutesLeft": 0}}]}
 ],
 "prediction": {"code": "const d = { a: [{ b: { c: [5, 6] } }] };\nconsole.log(d.a[0].b.c[1], d.a.length);\n", "question": "What is printed?", "options": ["6 1", "5 1", "6 2", "undefined 1"], "answer": 0, "explanation": "a holds one object; its b.c array is [5, 6], and index 1 is 6."},
 "debugging": "debug-038",
 "scenario": {"title": "Reading an API response", "text": "A weather API returns nested JSON: a location object and a list of hourly forecasts, each with nested temperature data. The app reads exactly the paths it needs and checks the shape first.", "code": "const res = { city: { name: \"Oslo\" }, hours: [{ t: { c: -2 } }, { t: { c: 0 } }] };\nconsole.log(res.city.name, res.hours[1].t.c);\n"},
 "quiz": [
  Q("q-038-1", "Predict the output", "What is printed?", ["2", "b", "undefined", "An error"], 0, ["Correct.", "The value is printed.", "The path exists.", "Valid."], 'const o = { a: { b: 2 } };\nconsole.log(o.a.b);'),
  Q("q-038-2", "Predict the output", "What is printed?", ["Pen", "undefined", "An error", "items"], 0, ["Correct.", "Index 0 exists.", "Valid.", "No."], 'const o = { items: [{ n: "Pen" }] };\nconsole.log(o.items[0].n);'),
  Q("q-038-3", "Identify the bug", "Why does o.items.n print undefined?", ["items is an array, so an index is needed", "n is misspelled", "Objects cannot be nested", "console.log is wrong"], 0, ["Correct.", "It is n.", "They can.", "It is fine."], 'const o = { items: [{ n: "Pen" }] };\nconsole.log(o.items.n);'),
  Q("q-038-4", "Concept", "What is the best first step when a deep path throws?", ["Add try/catch everywhere", "Log each step of the path to find the first undefined", "Use JSON.stringify", "Rename the properties"], 1, ["Hides the cause.", "Correct.", "Can help, but locate first.", "Not related."]),
  Q("q-038-5", "Predict the output", "What is printed?", ["string", "object", "undefined", "number"], 0, ["Correct: JSON.stringify returns text.", "It is a string.", "It returns a value.", "Text."], 'console.log(typeof JSON.stringify({ a: [1] }));'),
  Q("q-038-6", "Compare two solutions", "Many screens read order.customer.address.city. What helps when the data format changes?", ["Copy the path everywhere", "One accessor function cityOf(order)", "Global variables", "Nothing"], 1, ["Every copy must be changed.", "Correct.", "Hidden state.", "Something helps."])
 ],
 "summary": ["Real data nests objects and arrays.", "Follow paths one step at a time with . and [ ].", "Log each step to find where a path breaks.", "Use accessor functions for paths used in many places."],
 "relatedProject": "project-09", "next": "lesson-039",
 "prompts": PR("nested objects and arrays", "Explain how to read paths through nested objects and arrays with an order example.", "Give me six nested data structures and ask me to write the path to a value.", "My code throws Cannot read properties of undefined on a long path.", "Create three exercises that summarise nested API-style data.", "Review how my code reads deeply nested data and suggest accessor functions.")
}
D38 = {"id": "debug-038", "slug": "settings-reset-on-save", "lesson": "lesson-038", "level": 2, "category": "Overwrite bug", "title": "Changing the theme deletes the alert settings",
 "problem": "After switching to dark mode, the user's alert preferences are gone.",
 "reproduce": ["Press **Run Code**.", "Log settings.prefs before and after the change.", "Look at what is assigned to prefs."],
 "expected": "dark true", "actual": "dark undefined",
 "broken": """
  const settings = { prefs: { theme: "light", alerts: true } };
  function setTheme(theme) {
    settings.prefs = { theme };
  }
  setTheme("dark");
  console.log(settings.prefs.theme, settings.prefs.alerts);
 """,
 "fixed": """
  const settings = { prefs: { theme: "light", alerts: true } };
  function setTheme(theme) {
    settings.prefs.theme = theme;
  }
  setTheme("dark");
  console.log(settings.prefs.theme, settings.prefs.alerts);
 """,
 "hints": ["What does prefs contain after setTheme?", "Assigning a new object to prefs replaces every property inside it.", "Update only the theme property, or spread the old prefs into the new object."],
 "tests": [{"name": "Alerts kept", "kind": "output", "expect": ["dark true"]}, {"name": "prefs complete", "kind": "value", "expr": "settings.prefs", "expect": {"theme": "dark", "alerts": True}}],
 "rootCause": "Replacing a nested object with a new literal discarded the sibling properties that were not included in it.",
 "prevention": ["Update the specific nested property, or copy the old object with spread.", "Test that unrelated settings survive an update.", "Write one function per setting instead of rebuilding whole objects."]}

# ------------------------------------------------------------------ Lesson 39
L39 = {
 "number": 39,
 "openingQuestion": "You copy a cart to try a discount, change the copy, and the real cart changes too. Why?",
 "objective": "Explain value versus reference, predict when two variables share one object, make shallow copies with spread and deep copies with structuredClone, and compare objects correctly.",
 "prerequisites": ["lesson-038"], "estimatedMinutes": 45, "skills": ["objects", "references"],
 "starter": {"code": "const a = { qty: 1 };\nconst b = a;\nb.qty = 5;\nconsole.log(a.qty);\nconst c = { ...a };\nc.qty = 9;\nconsole.log(a.qty, c.qty);\n", "note": "b = a copies the reference, not the object. Spread creates a new object."},
 "beginner": [
  "Primitive values (numbers, strings, booleans) are copied: `let y = x;` gives y its own copy.",
  "Objects and arrays are shared by **reference**: `const b = a;` makes b point to the same object. Changing b changes what a sees.",
  "A **shallow copy** makes a new outer object: `{ ...obj }` or `[...arr]`. Nested objects inside are still shared.",
  "`structuredClone(obj)` makes a **deep copy**: every nested object and array is copied too."
 ],
 "professional": [
  "Function arguments are passed by value, but for objects the value is the reference, so a function can mutate a caller's object. Document or avoid that.",
  "structuredClone handles Dates, Maps, Sets and cycles but throws on functions and DOM nodes; `JSON.parse(JSON.stringify(x))` loses Dates, undefined and Infinity.",
  "=== on objects compares references: two separate objects with the same contents are not equal. Compare the relevant fields, or a stable serialisation, when you need content equality.",
  "Immutable updates copy only the path that changes: `{ ...state, user: { ...state.user, name } }`. This is the basis of React and Redux state updates."
 ],
 "definitions": [
  {"term": "Reference", "definition": "A pointer to an object in memory; copying it does not copy the object."},
  {"term": "Shallow copy", "definition": "A new top-level object whose nested objects are still shared."},
  {"term": "Deep copy", "definition": "A copy in which every nested object is also copied."},
  {"term": "structuredClone", "definition": "A built-in function that makes a deep copy of data."},
  {"term": "Immutable update", "definition": "Creating a changed copy instead of modifying the original."}
 ],
 "visual": {"object": "object-026", "title": "Reference versus value laboratory", "caption": "Step through assignments and copies and see which variables share an object."},
 "examples": [
  EX("primitives-copy", "Primitives are copied", "Changing y does not change x.", """
    let x = 10;
    let y = x;
    y = 20;
    console.log(x, y);
    let s = "hi";
    let t = s;
    t += "!";
    console.log(s, t);
   """, ["10 20", "hi hi!"], ["Expecting y = x to link the two variables."], "Try the same with booleans.", ["primitives", "copy"], "value copies", "settings"),
  EX("shared-reference", "Objects are shared", "Two names, one object.", """
    const original = { name: "Mug", price: 8 };
    const alias = original;
    alias.price = 6;
    console.log(original.price);
    console.log(alias === original);
   """, ["6", "true"], ["Thinking alias is a copy."], "Make alias a real copy with spread.", ["references"], "references", "product editor"),
  EX("shallow-copy", "Shallow copies share nested objects", "Spread copies the outer level only.", """
    const user = { name: "Ada", prefs: { theme: "light" } };
    const copy = { ...user };
    copy.name = "Grace";
    copy.prefs.theme = "dark";
    console.log(user.name, user.prefs.theme);
   """, ["Ada dark"], ["Expecting spread to copy nested objects."], "Copy prefs as well: { ...user, prefs: { ...user.prefs } }.", ["shallow copy", "spread"], "shallow copies", "user settings", difficulty="intermediate"),
  EX("deep-copy-equality", "Deep copies and equality", "structuredClone copies everything; === compares references.", """
    const cart = { items: [{ sku: "A", qty: 1 }] };
    const draft = structuredClone(cart);
    draft.items[0].qty = 3;
    console.log(cart.items[0].qty, draft.items[0].qty);
    console.log({ a: 1 } === { a: 1 });
    console.log(JSON.stringify({ a: 1 }) === JSON.stringify({ a: 1 }));
   """, ["1 3", "false", "true"], ["Comparing objects with === and expecting a content comparison."], "Add a nested object to cart and check it is copied.", ["deep copy", "equality"], "deep copies", "shopping cart", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "copy-before-change", "title": "Copy before changing", "objective": "Replace a shared reference with a copy.",
   "starter": """
    const prices = [10, 20, 30];
    const discounted = prices;
    for (let i = 0; i < discounted.length; i++) discounted[i] = discounted[i] * 0.5;
    console.log(prices, discounted);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["[10, 20, 30] [5, 10, 15]", "[5, 10, 15] [5, 10, 15]", "[10, 20, 30] [10, 20, 30]", "An error"], "answer": 1, "explanation": "Both names point to one array, so the halving is visible through prices too."},
   "instructions": ["Predict, then run.", "Change one line so `prices` keeps its original values.", "Press **Run Tests**."],
   "sampleInput": "[10, 20, 30]", "expectedOutput": "[10, 20, 30] [5, 10, 15]",
   "hints": ["discounted = prices copies the reference.", "Create a new array with the same elements.", "const discounted = [...prices];"],
   "solution": """
    const prices = [10, 20, 30];
    const discounted = [...prices];
    for (let i = 0; i < discounted.length; i++) discounted[i] = discounted[i] * 0.5;
    console.log(prices, discounted);
   """,
   "tests": [{"name": "Original kept", "kind": "output", "expect": ["[10, 20, 30] [5, 10, 15]"]}]},
  {"type": "B", "slug": "immutable-update", "title": "Immutable nested update", "objective": "Copy only the path that changes.",
   "starter": """
    const state = { user: { name: "Ada", theme: "light" }, cart: [1, 2] };
    // TODO: create next with user.theme = "dark" without changing state
    console.log(state.user.theme, next.user.theme, next.cart === state.cart);
   """,
   "instructions": ["Create `next` with spread: a new outer object and a new user object.", "Expected: `light dark true` (the cart array can be shared because it did not change).", "Press **Run Tests**."],
   "sampleInput": "one state", "expectedOutput": "light dark true",
   "hints": ["Spread the outer object, then replace user.", "The new user must also be a copy.", "const next = { ...state, user: { ...state.user, theme: \"dark\" } };"],
   "solution": """
    const state = { user: { name: "Ada", theme: "light" }, cart: [1, 2] };
    const next = { ...state, user: { ...state.user, theme: "dark" } };
    console.log(state.user.theme, next.user.theme, next.cart === state.cart);
   """,
   "tests": [{"name": "Prints light dark true", "kind": "output", "expect": ["light dark true"]}, {"name": "New user object", "kind": "value", "expr": "next.user !== state.user", "expect": True}]},
  {"type": "C", "slug": "draft-order", "title": "Draft order editor", "objective": "Edit a deep copy and compare by content.",
   "starter": """
    const saved = { id: 5, lines: [{ sku: "M1", qty: 1 }, { sku: "T2", qty: 2 }] };
   """,
   "instructions": ["Write `startDraft(order)` returning a deep copy.", "Write `setQty(draft, sku, qty)` that changes the matching line in the draft.", "Write `hasChanges(a, b)` comparing the lines' sku and qty by content.", "Create a draft, set M1 to 3, then print `1 3 true`: saved qty, draft qty, hasChanges.", "Press **Run Tests**."],
   "sampleInput": "one saved order", "expectedOutput": "1 3 true",
   "hints": ["structuredClone makes the deep copy.", "Use find on draft.lines.", "JSON.stringify(a.lines) !== JSON.stringify(b.lines) works for plain data in the same order."],
   "solution": """
    const saved = { id: 5, lines: [{ sku: "M1", qty: 1 }, { sku: "T2", qty: 2 }] };
    const startDraft = (order) => structuredClone(order);
    function setQty(draft, sku, qty) {
      const line = draft.lines.find((l) => l.sku === sku);
      if (line) line.qty = qty;
      return draft;
    }
    const hasChanges = (a, b) => JSON.stringify(a.lines) !== JSON.stringify(b.lines);
    const draft = startDraft(saved);
    setQty(draft, "M1", 3);
    console.log(saved.lines[0].qty, draft.lines[0].qty, hasChanges(saved, draft));
   """,
   "tests": [{"name": "Prints 1 3 true", "kind": "output", "expect": ["1 3 true"]}, {"name": "Fresh draft has no changes", "kind": "value", "expr": "hasChanges(saved, startDraft(saved))", "expect": False}, {"name": "Draft is a deep copy", "kind": "value", "expr": "startDraft(saved).lines[0] !== saved.lines[0]", "expect": True}]}
 ],
 "prediction": {"code": "const a = [{ n: 1 }];\nconst b = [...a];\nb[0].n = 2;\nb.push({ n: 3 });\nconsole.log(a.length, a[0].n);\n", "question": "What is printed?", "options": ["1 2", "2 2", "1 1", "2 1"], "answer": 0, "explanation": "b is a new array (push does not affect a), but it holds the same object, so the change to n is shared."},
 "debugging": "debug-039",
 "scenario": {"title": "Undo in an editor", "text": "A drawing app keeps a history of states for undo. Each change creates a new state object instead of mutating the current one, so every entry in the history keeps its own values.", "code": "const history = [{ shapes: [] }];\nconst cur = history.at(-1);\nhistory.push({ ...cur, shapes: [...cur.shapes, \"circle\"] });\nconsole.log(history[0].shapes.length, history[1].shapes.length);\n"},
 "quiz": [
  Q("q-039-1", "Predict the output", "What is printed?", ["1", "2"], 1, ["Both names refer to one object.", "Correct."], 'const a = { v: 1 };\nconst b = a;\nb.v = 2;\nconsole.log(a.v);'),
  Q("q-039-2", "Predict the output", "What is printed?", ["1", "2"], 0, ["Correct: c is a new object.", "Spread copied it."], 'const a = { v: 1 };\nconst c = { ...a };\nc.v = 2;\nconsole.log(a.v);'),
  Q("q-039-3", "Predict the output", "What is printed?", ["true", "false"], 1, ["Two separate objects.", "Correct: === compares references."], 'console.log([1] === [1]);'),
  Q("q-039-4", "Identify the bug", "Why does editing the copy change the original's address?", ["Spread is a deep copy", "Spread is shallow, so address is shared", "address is a string", "const prevents copying"], 1, ["It is shallow.", "Correct.", "It is an object.", "Not related."], 'const copy = { ...user };\ncopy.address.city = "Paris";'),
  Q("q-039-5", "Concept", "Which makes a deep copy of plain data?", ["=", "{ ...obj }", "structuredClone(obj)", "Object.keys(obj)"], 2, ["Copies the reference.", "Shallow.", "Correct.", "Lists keys."]),
  Q("q-039-6", "Compare two solutions", "A function must not change its caller's array. Which is safest?", ["Sort the parameter directly", "Copy it first: const list = [...input]", "Use var", "Return nothing"], 1, ["Mutates the caller's array.", "Correct.", "Not related.", "Not related."])
 ],
 "summary": ["Primitives are copied; objects are shared by reference.", "Spread makes a shallow copy.", "structuredClone makes a deep copy.", "=== compares references, not contents."],
 "relatedProject": "project-09", "next": "lesson-040",
 "prompts": PR("references and copying", "Explain value vs reference, shallow vs deep copies and === on objects, with diagrams in text.", "Give me six snippets with assignments and copies and ask which values change.", "Editing my copy also changes the original object.", "Create three exercises on immutable updates of nested state.", "Review my code for accidental shared references and suggest copies where needed.")
}
D39 = {"id": "debug-039", "slug": "template-changes-every-invoice", "lesson": "lesson-039", "level": 2, "category": "Shared reference", "title": "Every invoice ends up with the same customer",
 "problem": "Two invoices are created from one template, but after filling the second, both show Grace as the customer.",
 "reproduce": ["Press **Run Code**.", "Check whether inv1.customer === inv2.customer.", "Look at how the template is copied."],
 "expected": "Ada Grace", "actual": "Grace Grace",
 "broken": """
  const template = { number: 0, customer: { name: "" } };
  function newInvoice(n, name) {
    const inv = { ...template, number: n };
    inv.customer.name = name;
    return inv;
  }
  const inv1 = newInvoice(1, "Ada");
  const inv2 = newInvoice(2, "Grace");
  console.log(inv1.customer.name, inv2.customer.name);
 """,
 "fixed": """
  const template = { number: 0, customer: { name: "" } };
  function newInvoice(n, name) {
    const inv = structuredClone(template);
    inv.number = n;
    inv.customer.name = name;
    return inv;
  }
  const inv1 = newInvoice(1, "Ada");
  const inv2 = newInvoice(2, "Grace");
  console.log(inv1.customer.name, inv2.customer.name);
 """,
 "hints": ["Is inv1.customer the same object as inv2.customer?", "Spread copies the outer object only; customer is still the template's object.", "Deep copy the template with structuredClone (or copy customer with spread too)."],
 "tests": [{"name": "Prints Ada Grace", "kind": "output", "expect": ["Ada Grace"]}, {"name": "Template untouched", "kind": "value", "expr": "template.customer.name", "expect": ""}],
 "rootCause": "A shallow copy of the template shared its nested customer object, so every invoice wrote into the same customer.",
 "prevention": ["Deep copy templates that contain nested objects.", "Or build new objects from a factory function.", "Test that two created objects do not share nested values."]}

# ------------------------------------------------------------------ Lesson 40
L40 = {
 "number": 40,
 "openingQuestion": "Before writing any code for a library app, someone has to decide what a book, a member and a loan look like. How do you model real-world information well?",
 "objective": "Model real-world entities as objects and collections, choose property names and types, link records by id, write factory and validation functions, and derive values instead of storing duplicates.",
 "prerequisites": ["lesson-036", "lesson-037", "lesson-038", "lesson-039"], "estimatedMinutes": 55, "skills": ["objects", "data-modeling"],
 "starter": {"code": "const members = [{ id: \"m1\", name: \"Ada\" }];\nconst books = [{ id: \"b1\", title: \"Dune\" }];\nconst loans = [{ bookId: \"b1\", memberId: \"m1\", due: \"2026-12-10\" }];\nconst loan = loans[0];\nconst who = members.find((m) => m.id === loan.memberId);\nconsole.log(`${who.name} has book ${loan.bookId}`);\n", "note": "Records are linked by id, like rows in a database."},
 "beginner": [
  "Start by listing the **entities** (things) in the problem, such as Book, Member and Loan, and the **properties** each one needs.",
  "Pick clear names and consistent types: `price` is always a number, `dueDate` always an ISO date string, `tags` always an array.",
  "Link records by **id** instead of copying data: a loan stores `memberId`, not the member's name, so a name change is made in one place.",
  "Do not store what you can calculate: store `quantity` and `unitPrice`, and **derive** `lineTotal` with a function."
 ],
 "professional": [
  "Factory functions (`createBook(input)`) centralise defaults and validation, so every object of a kind has the same shape. Classes (Lesson 61+) offer the same with methods attached.",
  "Normalise data that is shared: an `byId` object or Map of records plus arrays of ids avoids duplicated nested copies that drift out of sync.",
  "Model states explicitly: `status: \"active\" | \"returned\" | \"overdue\"` is clearer and safer than several booleans that can contradict each other.",
  "Store money in integer cents and dates as ISO strings or timestamps in data; format them only for display."
 ],
 "definitions": [
  {"term": "Entity", "definition": "A kind of thing in the problem, such as a book or a customer."},
  {"term": "Data model", "definition": "The set of entities, their properties and how they are linked."},
  {"term": "Foreign key", "definition": "A property that stores another record's id to link them."},
  {"term": "Factory function", "definition": "A function that creates objects with a consistent shape."},
  {"term": "Derived value", "definition": "A value calculated from stored data instead of stored itself."}
 ],
 "visual": {"object": "object-025", "title": "Nested object explorer", "caption": "Explore a modelled dataset path by path and see how records link through ids."},
 "examples": [
  EX("entities", "Entities and links", "Loans link a member and a book by id.", """
    const members = [{ id: "m1", name: "Ada" }, { id: "m2", name: "Linus" }];
    const books = [{ id: "b1", title: "Dune" }, { id: "b2", title: "Emma" }];
    const loans = [{ bookId: "b2", memberId: "m1" }];
    for (const loan of loans) {
      const m = members.find((x) => x.id === loan.memberId);
      const b = books.find((x) => x.id === loan.bookId);
      console.log(`${m.name} borrowed ${b.title}`);
    }
   """, ["Ada borrowed Emma"], ["Copying the member's name into every loan."], "Add a loan for Linus.", ["data modeling", "ids"], "linking records", "library"),
  EX("factory", "A factory with defaults and validation", "Every created object has the same shape.", """
    function createBook({ title, author, year = null, tags = [] }) {
      if (!title || !title.trim()) throw new Error("Title is required");
      return { id: "b" + Math.abs(title.length * 7919 % 1000), title: title.trim(), author: author ?? "Unknown", year, tags: [...tags] };
    }
    const b = createBook({ title: " Dune ", author: "Frank Herbert", tags: ["sci-fi"] });
    console.log(b.title, b.year, b.tags);
    console.log(Object.keys(createBook({ title: "Emma" })).join(","));
   """, ["Dune null [\"sci-fi\"]", "id,title,author,year,tags"], ["Creating objects by hand with slightly different keys each time."], "Reject a year in the future.", ["factory functions"], "factories", "book catalogue", difficulty="intermediate"),
  EX("derived", "Derive, do not duplicate", "Line totals and the order total are calculated, never stored.", """
    const order = { lines: [{ sku: "A", qty: 2, unitCents: 450 }, { sku: "B", qty: 1, unitCents: 1200 }] };
    const lineTotal = (l) => l.qty * l.unitCents;
    const orderTotal = (o) => o.lines.reduce((s, l) => s + lineTotal(l), 0);
    console.log(orderTotal(order));
    order.lines[0].qty = 3;
    console.log((orderTotal(order) / 100).toFixed(2));
   """, ["2100", "25.50"], ["Storing a total that goes stale when a quantity changes."], "Add a 10% tax function.", ["derived values", "cents"], "derived data", "invoicing", difficulty="intermediate"),
  EX("status-field", "One status instead of many booleans", "A single status cannot contradict itself.", """
    const loans = [
      { id: 1, status: "active", due: "2026-12-01" },
      { id: 2, status: "returned", due: "2026-11-20" },
      { id: 3, status: "active", due: "2026-11-25" }
    ];
    const today = "2026-11-30";
    const overdue = loans.filter((l) => l.status === "active" && l.due < today).map((l) => l.id);
    console.log(overdue);
   """, ["[3]"], ["Using isActive, isReturned and isOverdue booleans that can all be true at once."], "Count active loans.", ["status", "ISO dates"], "modelling state", "library loans", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "link-by-id", "title": "Link by id", "objective": "Look up a related record instead of using stale copied data.",
   "starter": """
    const customers = [{ id: "c1", name: "Ada Lovelace" }];
    const orders = [{ id: "o1", customerId: "c1", customerName: "Ada Byron" }];
    console.log(orders[0].customerName);
   """,
   "prediction": {"question": "The customer changed her name. What does the starter print?", "options": ["Ada Lovelace", "Ada Byron", "undefined", "c1"], "answer": 1, "explanation": "The order kept an old copy of the name."},
   "instructions": ["Predict, then run.", "Print the current name by finding the customer with the order's `customerId`.", "Expected: `Ada Lovelace`.", "Press **Run Tests**."],
   "sampleInput": "one order", "expectedOutput": "Ada Lovelace",
   "hints": ["The copied name is out of date.", "Use find on customers.", "customers.find((c) => c.id === orders[0].customerId).name"],
   "solution": """
    const customers = [{ id: "c1", name: "Ada Lovelace" }];
    const orders = [{ id: "o1", customerId: "c1", customerName: "Ada Byron" }];
    const customer = customers.find((c) => c.id === orders[0].customerId);
    console.log(customer.name);
   """,
   "tests": [{"name": "Prints the current name", "kind": "output", "expect": ["Ada Lovelace"]}, {"name": "Uses customerId", "kind": "check", "code": r"return /customerId/.test(__jspa.source.split('console.log')[0].split('];').slice(-1)[0] || '') || /\.find\(/.test(__jspa.source)", "expectText": "a lookup by customerId"}]},
  {"type": "B", "slug": "derive-totals", "title": "Derive the totals", "objective": "Replace stored totals with functions.",
   "starter": """
    const cart = { lines: [{ name: "Tea", qty: 2, unit: 3 }, { name: "Cake", qty: 1, unit: 4 }] };
    // TODO: write lineTotal(line) and cartTotal(cart); then change Tea to 3 and print the total
   """,
   "instructions": ["Write `lineTotal(line)` and `cartTotal(cart)`.", "Print `cartTotal(cart)` (10), then set `cart.lines[0].qty = 3` and print it again (13).", "Press **Run Tests**."],
   "sampleInput": "two lines", "expectedOutput": "10\n13",
   "hints": ["lineTotal = qty × unit.", "cartTotal adds lineTotal for every line.", "cart.lines.reduce((s, l) => s + lineTotal(l), 0)"],
   "solution": """
    const cart = { lines: [{ name: "Tea", qty: 2, unit: 3 }, { name: "Cake", qty: 1, unit: 4 }] };
    const lineTotal = (line) => line.qty * line.unit;
    const cartTotal = (c) => c.lines.reduce((s, l) => s + lineTotal(l), 0);
    console.log(cartTotal(cart));
    cart.lines[0].qty = 3;
    console.log(cartTotal(cart));
   """,
   "tests": [{"name": "Prints 10 then 13", "kind": "output", "expect": ["10", "13"]}, {"name": "No stored total", "kind": "check", "code": r"return !/total\s*:/.test(__jspa.source)", "expectText": "no total property in the data"}]},
  {"type": "C", "slug": "event-model", "title": "Event booking model", "objective": "Design entities, factories and derived values for a small domain.",
   "starter": """
    // Model: events { id, title, capacity } and bookings { id, eventId, name, seats }
    const events = [];
    const bookings = [];
   """,
   "instructions": ["Write `addEvent(title, capacity)` and `book(eventId, name, seats)` factories that push records with ids `e1, e2…` and `k1, k2…`.", "`book` throws `Not enough seats` when seats would exceed capacity; `seatsLeft(eventId)` is derived from bookings.", "Add \"Workshop\" (capacity 10); book Ada for 4 and Linus for 5; print `seatsLeft(\"e1\")` (1).", "Then try booking 2 more for Grace inside try/catch and print the error message.", "Press **Run Tests**."],
   "sampleInput": "one event, three bookings", "expectedOutput": "1\nNot enough seats",
   "hints": ["Keep counters for each id prefix.", "seatsLeft = capacity minus the sum of seats of bookings with that eventId.", "if (seats > seatsLeft(eventId)) throw new Error(\"Not enough seats\");"],
   "solution": """
    const events = [];
    const bookings = [];
    let eventNo = 1, bookingNo = 1;
    function addEvent(title, capacity) {
      const event = { id: "e" + eventNo++, title, capacity };
      events.push(event);
      return event.id;
    }
    function seatsLeft(eventId) {
      const event = events.find((e) => e.id === eventId);
      const taken = bookings.filter((b) => b.eventId === eventId).reduce((s, b) => s + b.seats, 0);
      return event.capacity - taken;
    }
    function book(eventId, name, seats) {
      if (seats > seatsLeft(eventId)) throw new Error("Not enough seats");
      const booking = { id: "k" + bookingNo++, eventId, name, seats };
      bookings.push(booking);
      return booking.id;
    }
    const id = addEvent("Workshop", 10);
    book(id, "Ada", 4);
    book(id, "Linus", 5);
    console.log(seatsLeft(id));
    try {
      book(id, "Grace", 2);
    } catch (e) {
      console.log(e.message);
    }
   """,
   "tests": [{"name": "Prints 1 then the error", "kind": "output", "expect": ["1", "Not enough seats"]}, {"name": "Two bookings stored", "kind": "value", "expr": "bookings.map((b) => b.id)", "expect": ["k1", "k2"]}, {"name": "seatsLeft is derived", "kind": "check", "code": r"return !/seatsLeft\s*:/.test(__jspa.source) && !/\.seatsLeft\s*=/.test(__jspa.source)", "expectText": "seatsLeft is calculated, not stored"}]}
 ],
 "prediction": {"code": "const items = [{ qty: 2, price: 3, total: 6 }];\nitems[0].qty = 4;\nconsole.log(items[0].total, items[0].qty * items[0].price);\n", "question": "What is printed?", "options": ["6 12", "12 12", "6 6", "12 6"], "answer": 0, "explanation": "The stored total went stale; the derived value is correct. This is why totals should be calculated."},
 "debugging": "debug-040",
 "scenario": {"title": "Designing a clinic booking system", "text": "Before building screens, a team models patients, practitioners and appointments as linked records with ids, decides that an appointment has one status field, and agrees that durations and totals are derived. Every later feature builds on this model.", "code": "const appt = { id: \"a1\", patientId: \"p1\", status: \"booked\", start: \"2026-12-02T09:00\", mins: 30 };\nconsole.log(appt.status, appt.mins);\n"},
 "quiz": [
  Q("q-040-1", "Concept", "Why does a loan store memberId instead of the member's name?", ["Ids are shorter", "So the member's details live in one place and stay correct", "Names are not allowed", "It is faster to print"], 1, ["Not the main reason.", "Correct.", "They are.", "Not the reason."]),
  Q("q-040-2", "Concept", "Which value should be derived rather than stored?", ["A product's name", "An order's total", "A customer's email", "A book's title"], 1, ["Stored.", "Correct: it is calculated from the lines.", "Stored.", "Stored."]),
  Q("q-040-3", "Identify the problem", "What is risky about this model?", ["Nothing", "The booleans can contradict each other", "Too few properties", "Ids are missing"], 1, ["It can hold impossible states.", "Correct: use one status field.", "Not the issue.", "Not the issue."], '{ isPaid: true, isRefunded: true, isPending: true }'),
  Q("q-040-4", "Concept", "What does a factory function guarantee?", ["Faster code", "Every created object has the same shape, defaults and validation", "Objects cannot change", "Unique emails"], 1, ["Not the goal.", "Correct.", "Not by itself.", "Not by itself."]),
  Q("q-040-5", "Concept", "How should money be stored to avoid rounding errors?", ["As strings like \"$4.50\"", "As integer cents", "As floats only", "As booleans"], 1, ["Strings cannot be calculated with.", "Correct.", "Floats can drift.", "No."]),
  Q("q-040-6", "Compare two solutions", "Which property name and type is best for when a loan is due?", ["due: \"next Tuesday\"", "dueDate: \"2026-12-10\"", "d: 12", "dueDateText: \"10/12\""], 1, ["Not machine-readable.", "Correct: clear name, sortable ISO format.", "Unclear.", "Ambiguous format."])
 ],
 "summary": ["List entities and their properties first.", "Link records by id; do not copy shared data.", "Use factories for consistent shapes and validation.", "Derive totals and statuses from stored facts."],
 "relatedProject": "project-09", "next": "lesson-041",
 "prompts": PR("data modelling", "Help me model a small library or booking system as entities, properties and id links, explaining each choice.", "Show me five data models and ask me to spot duplicated or contradictory data.", "My stored totals and statuses keep going out of date.", "Specify two small domains for me to model, with the queries the model must support.", "Review my data model for duplicated data, unclear names and values that should be derived.")
}
D40 = {"id": "debug-040", "slug": "renamed-product-old-in-orders", "lesson": "lesson-040", "level": 2, "category": "Duplicated data", "title": "Renamed products still show old names in orders",
 "problem": "The \"Mug\" product was renamed \"Travel Mug\", but order history still shows \"Mug\".",
 "reproduce": ["Press **Run Code**.", "Compare the product's name with the name inside the order line.", "Check where each screen reads the name from."],
 "expected": "Travel Mug x2", "actual": "Mug x2",
 "broken": """
  const products = [{ id: "p1", name: "Mug" }];
  const orders = [{ id: "o1", lines: [{ productId: "p1", name: "Mug", qty: 2 }] }];
  products[0].name = "Travel Mug";
  function lineLabel(line) {
    return `${line.name} x${line.qty}`;
  }
  const label = lineLabel(orders[0].lines[0]);
  console.log(label);
 """,
 "fixed": """
  const products = [{ id: "p1", name: "Mug" }];
  const orders = [{ id: "o1", lines: [{ productId: "p1", qty: 2 }] }];
  products[0].name = "Travel Mug";
  function lineLabel(line) {
    const product = products.find((p) => p.id === line.productId);
    return `${product.name} x${line.qty}`;
  }
  const label = lineLabel(orders[0].lines[0]);
  console.log(label);
 """,
 "hints": ["How many places store the product name?", "The order line kept its own copy of the name.", "Look the name up by productId and stop storing it in the line."],
 "tests": [{"name": "Shows the new name", "kind": "output", "expect": ["Travel Mug x2"]}, {"name": "label is correct", "kind": "value", "expr": "label", "expect": "Travel Mug x2"}],
 "rootCause": "The product name was duplicated into every order line, so updating the product did not update the copies.",
 "prevention": ["Store a foreign key and look shared data up.", "If a historical snapshot is intended (the name at purchase time), name it explicitly, e.g. nameAtPurchase.", "Keep one source of truth for each fact."]}

if __name__ == "__main__":
    for L in (L36, L37, L38, L39, L40): write_lesson(L)
    for D in (D36, D37, D38, D39, D40): write_debug(D)
    print("module 8 written")
