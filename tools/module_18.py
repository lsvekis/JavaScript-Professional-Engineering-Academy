"""Module 18 · Advanced Objects and Language Features (Lessons 86–90)."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR

# ------------------------------------------------------------------ Lesson 86
L86 = {
 "number": 86,
 "openingQuestion": "An array you just made already has map, filter and push. You never wrote them, so where do they come from?",
 "objective": "Explain prototypes and the prototype chain, create objects with Object.create, and tell own properties from inherited ones.",
 "prerequisites": ["lesson-040", "lesson-045"], "estimatedMinutes": 45, "skills": ["prototypes", "objects"],
 "starter": {"code": "const animal = { describe() { return this.name + \" says \" + this.sound; } };\nconst cat = Object.create(animal);\ncat.name = \"Mochi\";\ncat.sound = \"meow\";\nconsole.log(cat.describe());\nconsole.log(Object.getPrototypeOf(cat) === animal);\n",
  "note": "cat has no describe method of its own. JavaScript finds it on the prototype."},
 "beginner": [
  "Every object has a hidden link to another object called its **prototype**. When you read a property the object does not have, JavaScript looks on the prototype, then on the prototype's prototype, and so on.",
  "That series of links is the **prototype chain**. It ends at `Object.prototype`, whose own prototype is `null`.",
  "`Object.create(proto)` makes a new, empty object whose prototype is `proto`. It is the most direct way to see inheritance at work.",
  "Arrays get `map` and `push` from `Array.prototype`; plain objects get `toString` and `hasOwnProperty` from `Object.prototype`."
 ],
 "professional": [
  "Reading walks the chain, but **writing** always creates or changes an **own** property on the object itself. Assigning `cat.sound = \"purr\"` never changes the prototype.",
  "`Object.hasOwn(obj, key)` (or `obj.hasOwnProperty(key)`) tells own properties from inherited ones. `in` and `for...in` include inherited enumerable properties; `Object.keys` does not.",
  "Methods on a prototype are shared by every object that links to it, which saves memory. Data that should differ per object belongs on the object itself, never on the shared prototype.",
  "Avoid changing built-in prototypes (`Array.prototype.myThing = ...`). It affects every array in the page and can clash with future versions of the language."
 ],
 "definitions": [
  {"term": "Prototype", "definition": "The object another object inherits properties from when it does not have them itself."},
  {"term": "Prototype chain", "definition": "The series of prototype links JavaScript follows when looking up a property."},
  {"term": "Own property", "definition": "A property stored directly on an object rather than inherited."},
  {"term": "Object.create", "definition": "Creates a new object with the given prototype."},
  {"term": "Shadowing", "definition": "An own property hiding a property with the same name further up the chain."}
 ],
 "visual": {"object": "object-070", "title": "Prototype chain visualizer", "caption": "Build objects with Object.create and watch each property lookup walk the chain."},
 "examples": [
  EX("lookup", "Walking the chain", "The lookup stops at the first object that has the property.", """
    const base = { greet() { return "Hello from base"; }, kind: "base" };
    const middle = Object.create(base);
    middle.kind = "middle";
    const leaf = Object.create(middle);
    console.log(leaf.kind);
    console.log(leaf.greet());
    console.log(Object.getPrototypeOf(leaf) === middle);
    console.log(Object.getPrototypeOf(middle) === base);
    console.log(Object.getPrototypeOf(Object.getPrototypeOf(base)));
   """, ["middle", "Hello from base", "true", "true", "null"], ["Expecting the deepest object to win: the closest one wins."], "Give leaf its own kind and predict the first line.", ["prototype chain", "Object.getPrototypeOf"], "prototypes", "object model"),
  EX("own-vs-inherited", "Own or inherited?", "Object.hasOwn checks only the object itself; in also looks up the chain.", """
    const defaults = { theme: "light", size: "medium" };
    const settings = Object.create(defaults);
    settings.size = "large";
    console.log(settings.theme, settings.size);
    console.log("hasOwn theme:", Object.hasOwn(settings, "theme"));
    console.log("hasOwn size:", Object.hasOwn(settings, "size"));
    console.log("theme in settings:", "theme" in settings);
    console.log("keys:", Object.keys(settings));
    const all = [];
    for (const key in settings) all.push(key);
    console.log("for...in:", all);
   """, ["light large", "hasOwn theme: false", "hasOwn size: true", "theme in settings: true", "keys: [\"size\"]", "for...in: [\"size\", \"theme\"]"], ["Using for...in to copy an object and accidentally copying inherited properties."], "Change defaults.theme and log settings.theme.", ["Object.hasOwn", "in", "Object.keys"], "prototypes", "settings panel", difficulty="intermediate"),
  EX("write-shadows", "Writing creates an own property", "Assignment never reaches up the chain: it shadows instead.", """
    const proto = { count: 0, tags: [] };
    const a = Object.create(proto);
    const b = Object.create(proto);
    a.count = 5;
    console.log(a.count, b.count, proto.count);
    a.tags.push("shared!");
    console.log(b.tags, proto.tags);
   """, ["5 0 0", "[\"shared!\"] [\"shared!\"]"], ["Putting arrays or objects on a shared prototype: mutating them affects every object."], "Give each object its own tags array instead.", ["shadowing", "shared state"], "prototypes", "object model", difficulty="advanced"),
  EX("built-ins", "Built-in prototypes", "Arrays, strings and functions inherit their methods the same way.", """
    const list = [3, 1, 2];
    console.log(Object.getPrototypeOf(list) === Array.prototype);
    console.log(Object.hasOwn(list, "map"), typeof list.map);
    console.log(Object.getPrototypeOf(Array.prototype) === Object.prototype);
    console.log("abc".toUpperCase === String.prototype.toUpperCase);
    console.log(Object.getOwnPropertyNames(Array.prototype).includes("filter"));
   """, ["true", "false function", "true", "true", "true"], ["Thinking each array carries its own copy of every method."], "Check where function.call comes from.", ["Array.prototype", "built-ins"], "prototypes", "language internals")
 ],
 "exercises": [
  {"type": "A", "slug": "shared-array", "title": "Every player shares one inventory", "objective": "Keep per-object data off the prototype.",
   "starter": """
    const playerProto = {
      items: [],
      pick(item) { this.items.push(item); return this; }
    };
    function makePlayer(name) {
      const p = Object.create(playerProto);
      p.name = name;
      return p;
    }
    const ana = makePlayer("Ana").pick("sword");
    const bo = makePlayer("Bo").pick("map");
    console.log(ana.name + ": " + ana.items.join(", "));
    console.log(bo.name + ": " + bo.items.join(", "));
   """,
   "prediction": {"question": "What does the starter print for Ana?", "options": ["Ana: sword", "Ana: sword, map", "Ana: map", "It throws"], "answer": 1, "explanation": "items lives on the shared prototype, so both players push into the same array."},
   "instructions": ["Predict, then run.", "Give every player its own `items` array so the inventories are separate.", "Press **Run Tests**."],
   "sampleInput": "two players", "expectedOutput": "Ana: sword\nBo: map",
   "hints": ["Where does this.items live?", "On playerProto, which every player shares.", "Set p.items = [] inside makePlayer."],
   "solution": """
    const playerProto = {
      pick(item) { this.items.push(item); return this; }
    };
    function makePlayer(name) {
      const p = Object.create(playerProto);
      p.name = name;
      p.items = [];
      return p;
    }
    const ana = makePlayer("Ana").pick("sword");
    const bo = makePlayer("Bo").pick("map");
    console.log(ana.name + ": " + ana.items.join(", "));
    console.log(bo.name + ": " + bo.items.join(", "));
   """,
   "tests": [{"name": "Separate inventories", "kind": "output", "expect": ["Ana: sword", "Bo: map"]}, {"name": "items is an own property", "kind": "value", "expr": "Object.hasOwn(makePlayer(\"Cy\"), \"items\")", "expect": True}]},
  {"type": "B", "slug": "own-keys", "title": "Own and inherited keys", "objective": "Separate own properties from inherited ones.",
   "starter": """
    // splitKeys(obj) returns { own: [...], inherited: [...] } using for...in and Object.hasOwn.
    function splitKeys(obj) {
      // TODO
    }
    const base = { color: "blue", size: "M" };
    const shirt = Object.create(base);
    shirt.size = "L";
    shirt.price = 20;
    console.log(splitKeys(shirt));
   """,
   "instructions": ["Complete `splitKeys(obj)`.", "Loop with `for...in`; put keys that are own properties in `own`, the rest in `inherited`.", "A key that is both own and on the prototype counts once, as own. Press **Run Tests**."],
   "sampleInput": "shirt", "expectedOutput": "{own: [\"size\", \"price\"], inherited: [\"color\"]}",
   "hints": ["for (const key in obj) visits own keys first, then inherited ones.", "Shadowed keys appear only once.", "Object.hasOwn(obj, key) ? own.push(key) : inherited.push(key)"],
   "solution": """
    function splitKeys(obj) {
      const own = [], inherited = [];
      for (const key in obj) (Object.hasOwn(obj, key) ? own : inherited).push(key);
      return { own, inherited };
    }
    const base = { color: "blue", size: "M" };
    const shirt = Object.create(base);
    shirt.size = "L";
    shirt.price = 20;
    console.log(splitKeys(shirt));
   """,
   "tests": [{"name": "Prints the split", "kind": "output", "expect": ["{own: [\"size\", \"price\"], inherited: [\"color\"]}"]}, {"name": "Plain object", "kind": "value", "expr": "splitKeys({ a: 1 })", "expect": {"own": ["a"], "inherited": []}}]},
  {"type": "C", "slug": "defaults-chain", "title": "Layered settings", "objective": "Use a prototype chain for layered defaults.",
   "starter": """
    // Build three layers: appDefaults <- teamSettings <- userSettings (Object.create).
    // appDefaults: theme "light", fontSize 14, language "en"
    // teamSettings overrides language: "fr"
    // userSettings overrides fontSize: 18
    // describe(settings) returns "theme=light (app), fontSize=18 (user), language=fr (team)"
    // where the label says which layer owns each value.
   """,
   "instructions": ["Create the three layers with `Object.create`.", "Write `describe(settings)` that finds, for each key of appDefaults, the layer that owns it by walking `Object.getPrototypeOf`.", "Print `describe(userSettings)`. Press **Run Tests**."],
   "sampleInput": "three layers", "expectedOutput": "theme=light (app), fontSize=18 (user), language=fr (team)",
   "hints": ["Keep a list of [object, label] pairs, or a Map from layer to label.", "Start at settings and move up with Object.getPrototypeOf until Object.hasOwn is true.", "Join the parts with \", \"."],
   "solution": """
    const appDefaults = { theme: "light", fontSize: 14, language: "en" };
    const teamSettings = Object.create(appDefaults);
    teamSettings.language = "fr";
    const userSettings = Object.create(teamSettings);
    userSettings.fontSize = 18;
    const labels = new Map([[appDefaults, "app"], [teamSettings, "team"], [userSettings, "user"]]);
    function describe(settings) {
      return Object.keys(appDefaults).map((key) => {
        let layer = settings;
        while (!Object.hasOwn(layer, key)) layer = Object.getPrototypeOf(layer);
        return key + "=" + settings[key] + " (" + labels.get(layer) + ")";
      }).join(", ");
    }
    console.log(describe(userSettings));
   """,
   "tests": [{"name": "Prints the description", "kind": "output", "expect": ["theme=light (app), fontSize=18 (user), language=fr (team)"]}, {"name": "Team layer", "kind": "value", "expr": "describe(teamSettings)", "expect": "theme=light (app), fontSize=14 (app), language=fr (team)"}]}
 ],
 "prediction": {"code": "const proto = { n: 1 };\nconst obj = Object.create(proto);\nobj.n++;\nconsole.log(obj.n, proto.n);\n", "question": "What is printed?", "options": ["2 2", "2 1", "1 1", "NaN 1"], "answer": 1, "explanation": "obj.n++ reads 1 from the prototype, then writes 2 as an own property on obj. The prototype keeps 1."},
 "debugging": "debug-086",
 "scenario": {"title": "Defaults for a settings screen", "text": "A team stores default settings once and lets each user override only what they change. Linking user settings to the defaults with a prototype means a lookup finds the user's value first and falls back to the default, and resetting a value is just deleting the own property.", "code": "const defaults = { theme: \"light\" };\nconst mine = Object.create(defaults);\nmine.theme = \"dark\";\ndelete mine.theme;\nconsole.log(mine.theme);\n"},
 "quiz": [
  Q("q-086-1", "Concept", "Where does JavaScript look when an object lacks a property?", ["Nowhere: it throws", "In the global scope", "On the object's prototype, then up the chain", "In the most recently created object"], 2, ["It returns undefined at the end.", "That is variables, not properties.", "Correct.", "No."]),
  Q("q-086-2", "Predict the output", "What is printed?", ["true", "false", "undefined", "It throws"], 1, ["map is inherited.", "Correct: map lives on Array.prototype.", "hasOwn returns a boolean.", "It is valid."], "console.log(Object.hasOwn([], \"map\"));"),
  Q("q-086-3", "Concept", "What does assigning to an inherited property do?", ["Changes the prototype", "Creates an own property that shadows it", "Throws", "Nothing"], 1, ["Writes never go up the chain.", "Correct.", "Only for read-only properties in strict mode.", "It does create a property."]),
  Q("q-086-4", "Identify the bug", "Why do all users share one list?", ["Object.create is wrong", "The array lives on the shared prototype", "push is broken", "this is undefined"], 1, ["It works.", "Correct: per-object data belongs on each object.", "It works.", "It is the user."], "const proto = { list: [] };\nconst u1 = Object.create(proto), u2 = Object.create(proto);"),
  Q("q-086-5", "Concept", "Where does the prototype chain end?", ["At Array.prototype", "At the global object", "At Object.prototype, whose prototype is null", "It never ends"], 2, ["Only arrays pass through it.", "No.", "Correct.", "It always ends."]),
  Q("q-086-6", "Compare two solutions", "Which copies only an object's own properties?", ["for...in", "Object.keys or spread", "Both", "Neither"], 1, ["for...in includes inherited enumerable keys.", "Correct.", "for...in does not.", "Object.keys does."])
 ],
 "summary": ["Objects inherit through a chain of prototypes.", "Lookups walk the chain; writes create own properties.", "Object.hasOwn tells own from inherited.", "Shared prototypes should hold methods, not per-object data."],
 "relatedProject": "project-39", "next": "lesson-087",
 "prompts": PR("prototypes and the prototype chain", "Explain the prototype chain using a family recipe book as the analogy.", "Give me five prototype lookups to predict.", "All my objects share one array and I don't know why.", "Create three exercises on Object.create and own properties.", "Review my code for data that was put on a shared prototype.")
}
D86 = {"id": "debug-086", "slug": "for-in-copies-inherited", "lesson": "lesson-086", "level": 4, "category": "Prototypes", "title": "The saved settings contain defaults", "env": "worker",
 "problem": "Only the settings a user changed should be saved, but the saved object also contains every default.",
 "reproduce": ["Press **Run Code**.", "Compare the saved object with the user's own changes.", "Check how the keys are collected."],
 "expected": "{fontSize: 18}", "actual": "{fontSize: 18, theme: \"light\", language: \"en\"}",
 "broken": """
  const defaults = { theme: "light", fontSize: 14, language: "en" };
  const user = Object.create(defaults);
  user.fontSize = 18;
  function changesOnly(settings) {
    const out = {};
    for (const key in settings) out[key] = settings[key];
    return out;
  }
  console.log(changesOnly(user));
 """,
 "fixed": """
  const defaults = { theme: "light", fontSize: 14, language: "en" };
  const user = Object.create(defaults);
  user.fontSize = 18;
  function changesOnly(settings) {
    const out = {};
    for (const key of Object.keys(settings)) out[key] = settings[key];
    return out;
  }
  console.log(changesOnly(user));
 """,
 "hints": ["Which keys does for...in visit?", "It visits inherited enumerable keys too.", "Use Object.keys, or check Object.hasOwn inside the loop."],
 "tests": [{"name": "Saves only the change", "kind": "output", "expect": ["{fontSize: 18}"]}],
 "rootCause": "for...in walks the whole prototype chain, so the inherited defaults were copied as if the user had set them.",
 "prevention": ["Use Object.keys or Object.entries for own properties.", "Check Object.hasOwn when you must use for...in.", "Test with an object that has a prototype."]}

# ------------------------------------------------------------------ Lesson 87
L87 = {
 "number": 87,
 "openingQuestion": "You need fifty shopping-cart objects that all behave the same way. How do you write the behaviour once and stamp out as many as you need?",
 "objective": "Define classes with constructors, methods, getters, setters and static members, and extend them with extends and super.",
 "prerequisites": ["lesson-086"], "estimatedMinutes": 50, "skills": ["classes", "oop"],
 "starter": {"code": "class Counter {\n  constructor(start = 0) { this.value = start; }\n  increment() { this.value++; return this; }\n}\nconst c = new Counter(5);\nc.increment().increment();\nconsole.log(c.value);\nconsole.log(c instanceof Counter);\n",
  "note": "new runs the constructor and links the object to Counter.prototype, where increment lives."},
 "beginner": [
  "A **class** is a blueprint for objects. `new ClassName(args)` creates an **instance** and runs the `constructor` to set it up.",
  "Inside the class, `this` refers to the instance being created or used. Store per-instance data with `this.name = value`.",
  "**Methods** are written inside the class body without the `function` keyword. Every instance shares them.",
  "`class Child extends Parent` builds on another class. In the child's constructor, call `super(args)` before using `this`."
 ],
 "professional": [
  "A class is a cleaner syntax over prototypes: methods go on `ClassName.prototype`, and `extends` links the prototypes, exactly as in Lesson 86.",
  "**Getters** (`get total()`) compute a value on read; **setters** (`set price(v)`) validate on write. They look like properties to the caller.",
  "**Static** members (`static from(data)`) belong to the class itself, not to instances. Use them for factory functions and shared helpers.",
  "Class bodies run in strict mode, and classes are not hoisted like functions: use them after the declaration. Calling a class without `new` throws a TypeError."
 ],
 "definitions": [
  {"term": "Class", "definition": "A blueprint that defines the constructor and methods for a kind of object."},
  {"term": "Instance", "definition": "An object created from a class with new."},
  {"term": "Constructor", "definition": "The special method that runs when a new instance is created."},
  {"term": "extends / super", "definition": "extends makes a subclass; super calls the parent's constructor or methods."},
  {"term": "Static member", "definition": "A property or method on the class itself rather than on its instances."}
 ],
 "visual": {"object": "object-071", "title": "Class instance explorer", "caption": "Create instances, call methods and see which properties live on the instance and which on the prototype."},
 "examples": [
  EX("basic-class", "A class with methods", "The constructor sets data; methods use this.", """
    class Cart {
      constructor(owner) {
        this.owner = owner;
        this.items = [];
      }
      add(name, price, qty = 1) {
        this.items.push({ name, price, qty });
        return this;
      }
      total() {
        return this.items.reduce((sum, i) => sum + i.price * i.qty, 0);
      }
    }
    const cart = new Cart("Ada").add("Notebook", 4.5, 2).add("Desk lamp", 24.99);
    console.log(cart.owner, cart.items.length, cart.total().toFixed(2));
    console.log(typeof Cart, Object.hasOwn(cart, "total"), typeof Cart.prototype.total);
   """, ["Ada 2 33.99", "function false function"], ["Writing function inside the class body: methods have no function keyword."], "Add a remove(name) method.", ["class", "constructor", "methods"], "classes", "shopping cart"),
  EX("getters-setters", "Getters and setters", "A getter computes; a setter validates.", """
    class Product {
      constructor(name, price) {
        this.name = name;
        this.price = price;
      }
      get price() { return this._price; }
      set price(value) {
        if (typeof value !== "number" || value < 0) throw new RangeError("Price must be a positive number");
        this._price = value;
      }
      get label() { return this.name + " ($" + this.price.toFixed(2) + ")"; }
    }
    const pen = new Product("Gel pens", 3.25);
    console.log(pen.label);
    pen.price = 3.5;
    console.log(pen.label);
    try { pen.price = -1; } catch (e) { console.log(e.name + ": " + e.message); }
   """, ["Gel pens ($3.25)", "Gel pens ($3.50)", "RangeError: Price must be a positive number"], ["Calling a getter with parentheses: pen.label(), which throws."], "Add a get isCheap that is true under $5.", ["get", "set", "validation"], "classes", "product catalogue", difficulty="intermediate"),
  EX("extends", "Subclasses with extends and super", "The child adds to the parent instead of repeating it.", """
    class Shape {
      constructor(name) { this.name = name; }
      area() { return 0; }
      describe() { return this.name + " with area " + this.area().toFixed(1); }
    }
    class Circle extends Shape {
      constructor(r) { super("Circle"); this.r = r; }
      area() { return Math.PI * this.r ** 2; }
    }
    class Rect extends Shape {
      constructor(w, h) { super("Rectangle"); this.w = w; this.h = h; }
      area() { return this.w * this.h; }
      describe() { return super.describe() + " (" + this.w + "x" + this.h + ")"; }
    }
    for (const s of [new Circle(1), new Rect(2, 3)]) console.log(s.describe());
    console.log(new Rect(1, 1) instanceof Shape);
   """, ["Circle with area 3.1", "Rectangle with area 6.0 (2x3)", "true"], ["Using this before super() in a subclass constructor, which throws a ReferenceError."], "Add a Square that extends Rect.", ["extends", "super", "overriding"], "classes", "drawing app", difficulty="intermediate"),
  EX("static", "Static factories", "Static methods are called on the class and often build instances.", """
    class Temperature {
      constructor(celsius) { this.celsius = celsius; }
      static fromFahrenheit(f) { return new Temperature(Math.round((f - 32) * 5 / 9)); }
      static compare(a, b) { return a.celsius - b.celsius; }
      toString() { return this.celsius + "°C"; }
    }
    const temps = [new Temperature(19), Temperature.fromFahrenheit(27), new Temperature(4)];
    temps.sort(Temperature.compare);
    console.log(temps.map(String).join(", "));
    console.log(typeof temps[0].fromFahrenheit);
   """, ["-3°C, 4°C, 19°C", "undefined"], ["Calling a static method on an instance."], "Add a static average(list).", ["static", "factory", "toString"], "classes", "weather app", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "missing-new", "title": "The account has no balance", "objective": "Create instances with new and use this correctly.",
   "starter": """
    class Account {
      constructor(owner) { this.owner = owner; this.balance = 0; }
      deposit(amount) { this.balance += amount; return this; }
    }
    const acc = new Account("Ben");
    const deposit = acc.deposit;
    try {
      deposit(50);
    } catch (e) {
      console.log(e.name);
    }
    console.log(acc.owner + ": " + acc.balance);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Ben: 50", "TypeError then Ben: 0", "Ben: 0", "undefined: NaN"], "answer": 1, "explanation": "The method was detached from the object, so this is undefined inside it (class bodies are strict) and reading this.balance throws."},
   "instructions": ["Predict, then run.", "Call the method on the instance so the deposit reaches the account and the output is `Ben: 50`.", "Press **Run Tests**."],
   "sampleInput": "deposit 50", "expectedOutput": "Ben: 50",
   "hints": ["What is this when you call deposit(50) on its own?", "It is undefined: the method lost its object.", "Call acc.deposit(50), or bind it: acc.deposit.bind(acc)."],
   "solution": """
    class Account {
      constructor(owner) { this.owner = owner; this.balance = 0; }
      deposit(amount) { this.balance += amount; return this; }
    }
    const acc = new Account("Ben");
    acc.deposit(50);
    console.log(acc.owner + ": " + acc.balance);
   """,
   "tests": [{"name": "Prints Ben: 50", "kind": "output", "expect": ["Ben: 50"]}]},
  {"type": "B", "slug": "rectangle-class", "title": "A Rectangle class", "objective": "Write a class with a getter and a static method.",
   "starter": """
    // class Rectangle(width, height)
    //   get area     -> width * height
    //   scale(f)     -> a NEW Rectangle with both sides multiplied by f
    //   static square(side) -> a Rectangle with equal sides
    //   toString()   -> "3x4"
    const r = new Rectangle(3, 4);
    console.log(String(r), r.area);
    console.log(String(r.scale(2)), r.scale(2).area);
    console.log(String(Rectangle.square(5)), Rectangle.square(5).area);
   """,
   "instructions": ["Define `Rectangle` above the test lines.", "Use `get area()` (a getter, not a method) and `static square(side)`.", "Press **Run Tests**."],
   "sampleInput": "3x4", "expectedOutput": "3x4 12\n6x8 48\n5x5 25",
   "hints": ["class Rectangle { constructor(width, height) { ... } }", "get area() { return this.width * this.height; }", "static square(side) { return new Rectangle(side, side); }"],
   "solution": """
    class Rectangle {
      constructor(width, height) { this.width = width; this.height = height; }
      get area() { return this.width * this.height; }
      scale(f) { return new Rectangle(this.width * f, this.height * f); }
      static square(side) { return new Rectangle(side, side); }
      toString() { return this.width + "x" + this.height; }
    }
    const r = new Rectangle(3, 4);
    console.log(String(r), r.area);
    console.log(String(r.scale(2)), r.scale(2).area);
    console.log(String(Rectangle.square(5)), Rectangle.square(5).area);
   """,
   "tests": [{"name": "Prints three rectangles", "kind": "output", "expect": ["3x4 12", "6x8 48", "5x5 25"]}, {"name": "scale returns a new object", "kind": "value", "expr": "(() => { const a = new Rectangle(1, 2); const b = a.scale(3); return [a.width, b.width, b instanceof Rectangle]; })()", "expect": [1, 3, True]}]},
  {"type": "C", "slug": "notification-classes", "title": "Notification types", "objective": "Use extends, super and overriding.",
   "starter": """
    // class Notification(title)           format() -> "[info] <title>"
    // class Warning extends Notification   format() -> "[warning] <title>"
    // class Alert extends Warning(title, code) format() -> "[warning] <title> (code <code>)"
    //   Alert must reuse Warning's format with super.format().
    // Print the format() of: Notification("Saved"), Warning("Low disk"), Alert("Server down", 503)
   """,
   "instructions": ["Write the three classes; subclasses must call `super(...)` in their constructors.", "Give each class a `level` getter or field used by `format()` so the subclasses do not repeat the formatting.", "`Alert.format()` must call `super.format()`. Press **Run Tests**."],
   "sampleInput": "three notifications", "expectedOutput": "[info] Saved\n[warning] Low disk\n[warning] Server down (code 503)",
   "hints": ["Put format() once in Notification using this.level.", "get level() { return \"info\"; } in Notification and \"warning\" in Warning.", "Alert: format() { return super.format() + \" (code \" + this.code + \")\"; }"],
   "solution": """
    class Notification {
      constructor(title) { this.title = title; }
      get level() { return "info"; }
      format() { return "[" + this.level + "] " + this.title; }
    }
    class Warning extends Notification {
      get level() { return "warning"; }
    }
    class Alert extends Warning {
      constructor(title, code) { super(title); this.code = code; }
      format() { return super.format() + " (code " + this.code + ")"; }
    }
    for (const n of [new Notification("Saved"), new Warning("Low disk"), new Alert("Server down", 503)]) console.log(n.format());
   """,
   "tests": [{"name": "Prints three formats", "kind": "output", "expect": ["[info] Saved", "[warning] Low disk", "[warning] Server down (code 503)"]}, {"name": "Alert is a Notification", "kind": "value", "expr": "new Alert(\"x\", 1) instanceof Notification", "expect": True}, {"name": "Uses super.format", "kind": "check", "code": "return /super\\.format\\(/.test(__jspa.source)", "expectText": "super.format() is used"}]}
 ],
 "prediction": {"code": "class A { hi() { return \"A\"; } }\nclass B extends A { hi() { return super.hi() + \"B\"; } }\nconsole.log(new B().hi());\n", "question": "What is printed?", "options": ["A", "B", "AB", "BA"], "answer": 2, "explanation": "B.hi calls A.hi through super and appends B."},
 "debugging": "debug-087",
 "scenario": {"title": "Modelling a game's entities", "text": "A small game has players, enemies and items. A base Entity class holds position and a move method; Player and Enemy extend it and add their own update rules. Shared behaviour is written once, and each subclass only describes what is different.", "code": "class Entity { constructor(x) { this.x = x; } move(dx) { this.x += dx; return this; } }\nclass Player extends Entity {}\nconsole.log(new Player(1).move(2).x);\n"},
 "quiz": [
  Q("q-087-1", "Concept", "What does new do?", ["Copies the class", "Creates an object, links it to the class prototype and runs the constructor", "Calls a static method", "Nothing special"], 1, ["No copying happens.", "Correct.", "No.", "It does a lot."]),
  Q("q-087-2", "Predict the output", "What is printed?", ["true", "false", "undefined", "It throws"], 1, ["Methods live on the prototype.", "Correct.", "hasOwn returns a boolean.", "It is valid."], "class A { m() {} }\nconsole.log(Object.hasOwn(new A(), \"m\"));"),
  Q("q-087-3", "Identify the bug", "Why does this subclass throw a ReferenceError?", ["extends is wrong", "this is used before super()", "The class is not hoisted", "name is reserved"], 1, ["It is fine.", "Correct.", "Not the problem here.", "It is not."], "class B extends A {\n  constructor(name) { this.name = name; super(); }\n}"),
  Q("q-087-4", "Concept", "Where is a static method called?", ["On instances", "On the class itself", "Only inside the constructor", "On the prototype"], 1, ["Instances do not see it.", "Correct.", "Anywhere, via the class.", "It is on the class."]),
  Q("q-087-5", "Concept", "What is a getter?", ["A method called with ()", "A property whose value is computed when read", "A static field", "A constructor"], 1, ["Getters are read without ().", "Correct.", "No.", "No."]),
  Q("q-087-6", "Compare two solutions", "Two subclasses each copy the parent's format code. Better?", ["Keep the copies", "Override only what differs and call super for the rest", "Remove the subclasses", "Use global functions"], 1, ["Copies drift apart.", "Correct.", "They may be needed.", "Loses structure."])
 ],
 "summary": ["Classes define a constructor and shared methods.", "new creates instances linked to the class prototype.", "Getters, setters and static members shape a clean API.", "extends and super reuse a parent's behaviour."],
 "relatedProject": "project-39", "next": "lesson-088",
 "prompts": PR("JavaScript classes", "Explain classes, instances, extends and super using cookie cutters as the analogy.", "Give me five class snippets to predict.", "My subclass throws 'Must call super constructor'.", "Create three exercises on getters, static methods and inheritance.", "Review my classes for duplicated logic and misuse of this.")
}
D87 = {"id": "debug-087", "slug": "lost-this-callback", "lesson": "lesson-087", "level": 4, "category": "Classes", "title": "The timer never counts", "env": "worker",
 "problem": "A stopwatch class should count three ticks, but the count stays at 0 and an error appears.",
 "reproduce": ["Press **Run Code**.", "Read the error message.", "Look at how tick is passed to setTimeout."],
 "expected": "ticks: 3", "actual": "Uncaught TypeError … then ticks: 0",
 "broken": """
  class Stopwatch {
    constructor() { this.ticks = 0; }
    tick() { this.ticks++; }
    run(times) {
      for (let i = 0; i < times; i++) setTimeout(this.tick, 10 * i);
      setTimeout(() => console.log("ticks: " + this.ticks), 10 * times);
    }
  }
  new Stopwatch().run(3);
 """,
 "fixed": """
  class Stopwatch {
    constructor() { this.ticks = 0; }
    tick() { this.ticks++; }
    run(times) {
      for (let i = 0; i < times; i++) setTimeout(() => this.tick(), 10 * i);
      setTimeout(() => console.log("ticks: " + this.ticks), 10 * times);
    }
  }
  new Stopwatch().run(3);
 """,
 "hints": ["What is this when setTimeout calls tick?", "The method was passed on its own, so it lost its instance.", "Wrap it in an arrow function or use this.tick.bind(this)."],
 "tests": [{"name": "Counts three ticks", "kind": "output", "expect": ["ticks: 3"]}],
 "rootCause": "Passing this.tick as a callback detaches the method from its instance, so this is undefined when the timer calls it.",
 "prevention": ["Pass arrow functions that call the method.", "Or bind methods in the constructor.", "Watch for methods passed to timers and event listeners."]}

# ------------------------------------------------------------------ Lesson 88
L88 = {
 "number": 88,
 "openingQuestion": "Anyone can type account.balance = 1000000. How do you build an object whose important data can only change through the rules you wrote?",
 "objective": "Encapsulate state with private fields and methods (#), expose a small public API, and validate every change.",
 "prerequisites": ["lesson-087"], "estimatedMinutes": 45, "skills": ["encapsulation", "classes"],
 "starter": {"code": "class Wallet {\n  #balance = 0;\n  deposit(n) { this.#balance += n; }\n  get balance() { return this.#balance; }\n}\nconst w = new Wallet();\nw.deposit(20);\nconsole.log(w.balance);\ntry { w.balance = 1000; } catch (e) { console.log(e.name + \": \" + e.message); }\nconsole.log(w.balance);\n",
  "note": "There is no setter for balance, so the assignment fails (a TypeError in strict mode), and #balance cannot be reached from outside at all."},
 "beginner": [
  "**Encapsulation** means keeping an object's internal data hidden and letting other code change it only through methods that enforce the rules.",
  "A field whose name starts with `#` is **private**: only code inside the class body can read or write it. `w.#balance` outside the class is a syntax error.",
  "Private **methods** (`#validate()`) work the same way: helpers the outside world does not need to know about.",
  "Expose what callers need with ordinary methods and getters. If there is no setter, the value is read-only from outside."
 ],
 "professional": [
  "Private fields are truly private: they do not appear in `Object.keys`, JSON or the console's property list, and a subclass cannot reach the parent's `#fields` either.",
  "`#field in obj` checks whether an object was created by the class (a brand check), which is safer than `instanceof` across frames.",
  "Before `#`, developers used an `_underscore` naming convention or closures. The underscore is only a hint: anyone can still change `_balance`.",
  "Keep the public API small and validate in one place. Return copies (`[...this.#items]`) rather than internal arrays, or callers can change your state behind your back."
 ],
 "definitions": [
  {"term": "Encapsulation", "definition": "Hiding internal state and allowing changes only through the object's own methods."},
  {"term": "Private field", "definition": "A class field named with # that only code inside the class can access."},
  {"term": "Public API", "definition": "The methods and properties other code is meant to use."},
  {"term": "Invariant", "definition": "A rule that must always be true for an object, such as a balance never being negative."},
  {"term": "Defensive copy", "definition": "A copy returned instead of the internal data, so callers cannot change the original."}
 ],
 "visual": {"object": "object-071", "title": "Class instance explorer", "caption": "Compare public and private fields: see what the outside world can read and what stays hidden."},
 "examples": [
  EX("private-field", "A private field", "The balance can only change through deposit and withdraw, which enforce the rules.", """
    class BankAccount {
      #balance = 0;
      constructor(owner) { this.owner = owner; }
      deposit(amount) {
        if (amount <= 0) throw new RangeError("Deposit must be positive");
        this.#balance += amount;
      }
      withdraw(amount) {
        if (amount > this.#balance) throw new RangeError("Insufficient funds");
        this.#balance -= amount;
      }
      get balance() { return this.#balance; }
    }
    const acc = new BankAccount("Cy");
    acc.deposit(100);
    acc.withdraw(30);
    console.log(acc.balance);
    try { acc.withdraw(500); } catch (e) { console.log(e.message); }
    console.log(Object.keys(acc), JSON.stringify(acc));
   """, ["70", "Insufficient funds", "[\"owner\"] {\"owner\":\"Cy\"}"], ["Expecting private fields to appear in JSON or Object.keys."], "Add a history of transactions.", ["#private", "invariants"], "encapsulation", "banking app"),
  EX("private-method", "Private helper methods", "Validation lives in one private method that every public method uses.", """
    class Inventory {
      #stock = new Map();
      #check(name, qty) {
        if (!name) throw new TypeError("A name is required");
        if (!Number.isInteger(qty) || qty < 1) throw new RangeError("Quantity must be a whole number of at least 1");
      }
      add(name, qty) { this.#check(name, qty); this.#stock.set(name, (this.#stock.get(name) ?? 0) + qty); }
      remove(name, qty) {
        this.#check(name, qty);
        const have = this.#stock.get(name) ?? 0;
        if (qty > have) throw new RangeError("Only " + have + " " + name + " left");
        this.#stock.set(name, have - qty);
      }
      count(name) { return this.#stock.get(name) ?? 0; }
    }
    const inv = new Inventory();
    inv.add("mug", 5);
    inv.remove("mug", 2);
    console.log(inv.count("mug"));
    for (const bad of [["", 1], ["mug", 1.5], ["mug", 9]]) {
      try { inv.remove(...bad); } catch (e) { console.log(e.name + ": " + e.message); }
    }
   """, ["3", "TypeError: A name is required", "RangeError: Quantity must be a whole number of at least 1", "RangeError: Only 3 mug left"], ["Repeating the same validation in every method."], "Add a private #log method.", ["private methods", "validation"], "encapsulation", "inventory system", difficulty="intermediate"),
  EX("defensive-copy", "Return copies, not internals", "A getter that returns the internal array lets callers break the rules.", """
    class Playlist {
      #songs = [];
      add(title) { if (this.#songs.length >= 3) throw new Error("Playlist is full"); this.#songs.push(title); }
      get leakySongs() { return this.#songs; }
      get songs() { return [...this.#songs]; }
    }
    const p = new Playlist();
    p.add("Intro"); p.add("Theme");
    p.songs.push("Hacked 1");
    console.log(p.songs.length);
    p.leakySongs.push("Hacked 2", "Hacked 3");
    console.log(p.songs.length, p.songs.join(", "));
   """, ["2", "4 Intro, Theme, Hacked 2, Hacked 3"], ["Thinking a private field protects data you hand out by reference."], "Remove leakySongs and freeze the copy instead.", ["defensive copy", "references"], "encapsulation", "music player", difficulty="advanced"),
  EX("brand-check", "Brand checks with #field in", "Only objects created by the class have its private fields.", """
    class Token {
      #secret;
      constructor(s) { this.#secret = s; }
      static isToken(obj) { return #secret in obj; }
      matches(other) { return Token.isToken(other) && other.#secret === this.#secret; }
    }
    const a = new Token("x1"), b = new Token("x1");
    const fake = { secret: "x1" };
    console.log(Token.isToken(a), Token.isToken(fake));
    console.log(a.matches(b), a.matches(fake));
   """, ["true false", "true false"], ["Trusting an object because it has a property with the right name."], "Add a Token with a different secret and compare.", ["brand check", "#field in"], "encapsulation", "authentication", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "underscore-not-private", "title": "The score can be cheated", "objective": "Use a private field so the score only changes through the rules.",
   "starter": """
    class Score {
      constructor() { this._points = 0; }
      add(n) { if (n > 0 && n <= 10) this._points += n; }
      get points() { return this._points; }
    }
    const s = new Score();
    s.add(5);
    s._points = 9999;
    console.log(s.points);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["5", "9999", "undefined", "It throws"], "answer": 1, "explanation": "The underscore is only a naming convention; any code can still assign to _points."},
   "instructions": ["Predict, then run.", "Store the points in a private `#points` field so outside code cannot change them. The assignment to `_points` must have no effect on `points`.", "Press **Run Tests**."],
   "sampleInput": "add 5, then cheat", "expectedOutput": "5",
   "hints": ["Replace this._points with a private field.", "Declare #points = 0; at the top of the class.", "Use this.#points in add and in the getter."],
   "solution": """
    class Score {
      #points = 0;
      add(n) { if (n > 0 && n <= 10) this.#points += n; }
      get points() { return this.#points; }
    }
    const s = new Score();
    s.add(5);
    s._points = 9999;
    console.log(s.points);
   """,
   "tests": [{"name": "Prints 5", "kind": "output", "expect": ["5"]}, {"name": "Uses a private field", "kind": "check", "code": "return /#points/.test(__jspa.source)", "expectText": "#points is used"}]},
  {"type": "B", "slug": "temperature-range", "title": "A thermostat with limits", "objective": "Keep an invariant with a private field and a setter.",
   "starter": """
    // class Thermostat: private #target (default 20).
    // get target, set target(v): only whole numbers 10..30 are accepted;
    // anything else throws RangeError("Target must be 10 to 30").
    // up() and down() change the target by 1 but never leave the range (no error).
    const t = new Thermostat();
    t.target = 29; t.up(); t.up();
    console.log(t.target);
    try { t.target = 5; } catch (e) { console.log(e.message); }
    console.log(t.target);
   """,
   "instructions": ["Write the Thermostat class.", "All changes go through the setter's validation or clamp in up/down.", "Press **Run Tests**."],
   "sampleInput": "29, up, up, 5", "expectedOutput": "30\nTarget must be 10 to 30\n30",
   "hints": ["#target = 20;", "set target(v) { if (!Number.isInteger(v) || v < 10 || v > 30) throw new RangeError(...); this.#target = v; }", "up() { this.#target = Math.min(30, this.#target + 1); }"],
   "solution": """
    class Thermostat {
      #target = 20;
      get target() { return this.#target; }
      set target(v) {
        if (!Number.isInteger(v) || v < 10 || v > 30) throw new RangeError("Target must be 10 to 30");
        this.#target = v;
      }
      up() { this.#target = Math.min(30, this.#target + 1); }
      down() { this.#target = Math.max(10, this.#target - 1); }
    }
    const t = new Thermostat();
    t.target = 29; t.up(); t.up();
    console.log(t.target);
    try { t.target = 5; } catch (e) { console.log(e.message); }
    console.log(t.target);
   """,
   "tests": [{"name": "Prints the clamped target", "kind": "output", "expect": ["30", "Target must be 10 to 30", "30"]}, {"name": "down stops at 10", "kind": "value", "expr": "(() => { const x = new Thermostat(); x.target = 10; x.down(); return x.target; })()", "expect": 10}, {"name": "Rejects 20.5", "kind": "value", "expr": "(() => { try { new Thermostat().target = 20.5; return \"accepted\"; } catch (e) { return e.name; } })()", "expect": "RangeError"}]},
  {"type": "C", "slug": "todo-store", "title": "An encapsulated to-do store", "objective": "Design a small public API over private state.",
   "starter": """
    // class TodoStore with private #todos (array) and #nextId (starts at 1).
    //   add(title)   -> returns the new id; throws TypeError("Title is required") for empty titles
    //   toggle(id)   -> flips done; throws RangeError("No todo " + id) if missing
    //   get all      -> a COPY of the todos (array of { id, title, done } copies)
    //   get remaining -> number of todos not done
    // Then: add "Read", add "Write", toggle 1, print remaining and the titles of all.
   """,
   "instructions": ["Write `TodoStore` with the API above.", "`all` must return copies, so changing them does not change the store.", "Print `remaining: 1` and `Read (done), Write`. Press **Run Tests**."],
   "sampleInput": "two todos, toggle 1", "expectedOutput": "remaining: 1\nRead (done), Write",
   "hints": ["#todos = []; #nextId = 1;", "get all() { return this.#todos.map((t) => ({ ...t })); }", "Use this.#todos.find((t) => t.id === id) in toggle."],
   "solution": """
    class TodoStore {
      #todos = [];
      #nextId = 1;
      add(title) {
        if (!title || !title.trim()) throw new TypeError("Title is required");
        const id = this.#nextId++;
        this.#todos.push({ id, title: title.trim(), done: false });
        return id;
      }
      toggle(id) {
        const todo = this.#todos.find((t) => t.id === id);
        if (!todo) throw new RangeError("No todo " + id);
        todo.done = !todo.done;
      }
      get all() { return this.#todos.map((t) => ({ ...t })); }
      get remaining() { return this.#todos.filter((t) => !t.done).length; }
    }
    const store = new TodoStore();
    store.add("Read");
    store.add("Write");
    store.toggle(1);
    console.log("remaining: " + store.remaining);
    console.log(store.all.map((t) => t.title + (t.done ? " (done)" : "")).join(", "));
   """,
   "tests": [{"name": "Prints the summary", "kind": "output", "expect": ["remaining: 1", "Read (done), Write"]}, {"name": "all returns copies", "kind": "value", "expr": "(() => { const s = new TodoStore(); s.add(\"A\"); s.all[0].done = true; return s.remaining; })()", "expect": 1}, {"name": "Missing id throws", "kind": "value", "expr": "(() => { try { new TodoStore().toggle(7); } catch (e) { return e.message; } })()", "expect": "No todo 7"}]}
 ],
 "prediction": {"code": "class A { #x = 1; getX() { return this.#x; } }\nconst a = new A();\nconsole.log(a.getX(), a.x, Object.keys(a).length);\n", "question": "What is printed?", "options": ["1 1 1", "1 undefined 0", "1 undefined 1", "It throws"], "answer": 1, "explanation": "#x is only reachable inside the class. a.x is a different, missing property, and private fields are not listed as keys."},
 "debugging": "debug-088",
 "scenario": {"title": "Protecting a shopping cart", "text": "A checkout team found that one widget wrote cart.items = [] directly, skipping the code that recalculated discounts. Making items private and exposing add, remove and a copied items getter meant every change went through the discount logic again.", "code": "class Cart { #items = []; add(i) { this.#items.push(i); } get items() { return [...this.#items]; } }\nconst c = new Cart(); c.add(\"pen\"); c.items.length = 0;\nconsole.log(c.items.length);\n"},
 "quiz": [
  Q("q-088-1", "Concept", "What makes a class field private?", ["An underscore prefix", "A # prefix", "The private keyword", "Object.freeze"], 1, ["Only a convention.", "Correct.", "JavaScript has no private keyword.", "Freezing is different."]),
  Q("q-088-2", "Predict the output", "What happens?", ["It prints the value", "It prints undefined", "A SyntaxError: private fields cannot be used outside the class", "It prints null"], 2, ["Not reachable.", "It is not a lookup at all.", "Correct.", "No."], "class A { #x = 1; }\nconsole.log(new A().#x);"),
  Q("q-088-3", "Identify the bug", "Why can callers still break the playlist rules?", ["The field is not private", "The getter returns the internal array itself", "push is wrong", "The class needs a constructor"], 1, ["It is private.", "Correct: return a copy.", "It is not.", "Not needed."], "get songs() { return this.#songs; }"),
  Q("q-088-4", "Concept", "What is an invariant?", ["A constant", "A rule that must always hold for the object", "A static method", "A private method"], 1, ["Related but not the same.", "Correct.", "No.", "No."]),
  Q("q-088-5", "Concept", "Do private fields appear in JSON.stringify?", ["Yes", "No", "Only if public", "Only in strict mode"], 1, ["They do not.", "Correct.", "Private fields never do.", "No."]),
  Q("q-088-6", "Compare two solutions", "Where should validation live?", ["In every caller", "In one private method used by the public methods", "Nowhere", "In the getter"], 1, ["Callers forget.", "Correct.", "No.", "Getters read."])
 ],
 "summary": ["Encapsulation hides state behind a small public API.", "#fields and #methods are only reachable inside the class.", "Validate changes in one place to keep invariants true.", "Return copies, not internal arrays or objects."],
 "relatedProject": "project-38", "next": "lesson-089",
 "prompts": PR("private fields and encapsulation", "Explain encapsulation using a vending machine as the analogy.", "Give me five private-field snippets to predict.", "Other code keeps changing my object's data directly.", "Create three exercises on private fields, setters and defensive copies.", "Review my class for leaked internals and missing validation.")
}
D88 = {"id": "debug-088", "slug": "leaked-internal-array", "lesson": "lesson-088", "level": 4, "category": "Encapsulation", "title": "The team grew past its limit", "env": "worker",
 "problem": "A team allows at most 3 members, but after one caller edits the members list the team has 5.",
 "reproduce": ["Press **Run Code**.", "Find the line that changes the list from outside.", "Check what the members getter returns."],
 "expected": "3 members, add blocked: Team is full", "actual": "5 members, add blocked: Team is full",
 "broken": """
  class Team {
    #members = [];
    join(name) {
      if (this.#members.length >= 3) throw new Error("Team is full");
      this.#members.push(name);
    }
    get members() { return this.#members; }
  }
  const team = new Team();
  ["Ada", "Ben", "Cy"].forEach((n) => team.join(n));
  team.members.push("Dee", "Eve");
  let blocked = "";
  try { team.join("Fay"); } catch (e) { blocked = e.message; }
  console.log(team.members.length + " members, add blocked: " + blocked);
 """,
 "fixed": """
  class Team {
    #members = [];
    join(name) {
      if (this.#members.length >= 3) throw new Error("Team is full");
      this.#members.push(name);
    }
    get members() { return [...this.#members]; }
  }
  const team = new Team();
  ["Ada", "Ben", "Cy"].forEach((n) => team.join(n));
  team.members.push("Dee", "Eve");
  let blocked = "";
  try { team.join("Fay"); } catch (e) { blocked = e.message; }
  console.log(team.members.length + " members, add blocked: " + blocked);
 """,
 "hints": ["The field is private, so how did it change?", "The getter hands out the real array.", "Return a copy: [...this.#members]."],
 "tests": [{"name": "Limit holds", "kind": "output", "expect": ["3 members, add blocked: Team is full"]}],
 "rootCause": "The getter returned the private array by reference, so outside code could push into it and skip the join rule.",
 "prevention": ["Return copies or frozen arrays from getters.", "Keep every change behind a method that enforces the rules.", "Test that changing returned data does not change the object."]}

# ------------------------------------------------------------------ Lesson 89
L89 = {
 "number": 89,
 "openingQuestion": "A Duck class flies and swims. Then you need a RubberDuck that swims but cannot fly, and a Penguin that swims but is not a duck. Does inheritance still fit?",
 "objective": "Compare inheritance and composition, build objects from small behaviours and collaborating parts, and choose the right tool for a design.",
 "prerequisites": ["lesson-087", "lesson-088"], "estimatedMinutes": 45, "skills": ["composition", "oop"],
 "starter": {"code": "const canSwim = (o) => ({ swim: () => o.name + \" swims\" });\nconst canFly = (o) => ({ fly: () => o.name + \" flies\" });\nfunction makeDuck(name) {\n  const self = { name };\n  return Object.assign(self, canSwim(self), canFly(self));\n}\nconst d = makeDuck(\"Daisy\");\nconsole.log(d.swim(), \"|\", d.fly());\n",
  "note": "The duck is assembled from abilities instead of inheriting them from a parent class."},
 "beginner": [
  "**Inheritance** says \"is a\": a Circle *is a* Shape. The child gets everything the parent has.",
  "**Composition** says \"has a\" or \"can do\": a Car *has an* Engine; a Duck *can* swim. You build objects out of smaller parts.",
  "Deep inheritance trees become hard to change: a new kind of object that fits two branches at once has nowhere to go.",
  "With composition you pick only the behaviours you need and swap parts without changing the whole family."
 ],
 "professional": [
  "\"Favour composition over inheritance\" is a guideline, not a ban. Inheritance is a good fit for shallow, stable \"is a\" relationships such as custom Error classes.",
  "**Delegation**: an object holds a collaborator and forwards calls to it (`this.#logger.log(...)`). The collaborator can be replaced in tests with a fake.",
  "Mixins copy behaviour onto an object or class (`Object.assign`). They are convenient but can clash on names; prefer small, explicit parts.",
  "Passing dependencies into a constructor (`new OrderService(api, logger)`) instead of creating them inside makes each part testable on its own (Lesson 94)."
 ],
 "definitions": [
  {"term": "Inheritance", "definition": "Reusing behaviour by making one class extend another (an \"is a\" relationship)."},
  {"term": "Composition", "definition": "Building objects from smaller parts they contain or use (a \"has a\" relationship)."},
  {"term": "Delegation", "definition": "Forwarding work to a contained object instead of doing it yourself."},
  {"term": "Mixin", "definition": "A set of methods copied onto an object or class to add behaviour."},
  {"term": "Fragile base class", "definition": "The problem where changing a parent class unexpectedly breaks its many children."}
 ],
 "visual": {"object": "object-072", "title": "Composition laboratory", "caption": "Assemble objects from behaviours and compare the result with an inheritance tree."},
 "examples": [
  EX("tree-problem", "When the tree stops fitting", "A RubberDuck inherits fly, which is wrong for it.", """
    class Duck {
      constructor(name) { this.name = name; }
      swim() { return this.name + " swims"; }
      fly() { return this.name + " flies"; }
    }
    class RubberDuck extends Duck {
      fly() { throw new Error(this.name + " cannot fly"); }
    }
    const toys = [new Duck("Daisy"), new RubberDuck("Squeaky")];
    for (const d of toys) {
      try { console.log(d.swim() + ", " + d.fly()); }
      catch (e) { console.log("Error: " + e.message); }
    }
   """, ["Daisy swims, Daisy flies", "Error: Squeaky cannot fly"], ["Overriding a method just to throw: a sign the parent promised too much."], "Add a Penguin and decide where it belongs.", ["inheritance", "Liskov substitution"], "composition", "game characters"),
  EX("compose", "Composing abilities", "Each object gets exactly the abilities it needs.", """
    const swimmer = (self) => ({ swim: () => self.name + " swims" });
    const flyer = (self) => ({ fly: () => self.name + " flies" });
    const quacker = (self) => ({ speak: () => self.name + " quacks" });
    function create(name, ...abilities) {
      const self = { name };
      for (const ability of abilities) Object.assign(self, ability(self));
      return self;
    }
    const duck = create("Daisy", swimmer, flyer, quacker);
    const rubber = create("Squeaky", swimmer, quacker);
    const penguin = create("Pip", swimmer);
    for (const c of [duck, rubber, penguin]) console.log(c.name + ": " + Object.keys(c).filter((k) => k !== "name").join(", "));
    console.log(typeof penguin.fly);
   """, ["Daisy: swim, fly, speak", "Squeaky: swim, speak", "Pip: swim", "undefined"], ["Copying abilities that refer to the wrong object: pass self in."], "Add a diver ability and give it to the penguin.", ["composition", "factory functions"], "composition", "game characters", difficulty="intermediate"),
  EX("delegation", "Delegating to a collaborator", "The service holds a logger and forwards to it; tests can pass a fake.", """
    class ConsoleLogger { log(msg) { console.log("[log] " + msg); } }
    class MemoryLogger { constructor() { this.lines = []; } log(msg) { this.lines.push(msg); } }
    class Checkout {
      #logger;
      constructor(logger) { this.#logger = logger; }
      pay(total) {
        this.#logger.log("paid " + total.toFixed(2));
        return { paid: total };
      }
    }
    new Checkout(new ConsoleLogger()).pay(12);
    const memory = new MemoryLogger();
    new Checkout(memory).pay(5.5);
    console.log(memory.lines);
   """, ["[log] paid 12.00", "[\"paid 5.50\"]"], ["Creating the logger inside the class, so tests cannot replace it."], "Add a SilentLogger that ignores messages.", ["delegation", "dependency injection"], "composition", "checkout service", difficulty="intermediate"),
  EX("has-a", "Has-a versus is-a", "A Car is not an Engine; it has one, which can be swapped.", """
    class PetrolEngine { start() { return "vroom"; } get range() { return 600; } }
    class ElectricEngine { start() { return "hum"; } get range() { return 400; } }
    class Car {
      constructor(model, engine) { this.model = model; this.engine = engine; }
      start() { return this.model + " goes " + this.engine.start(); }
      swapEngine(engine) { this.engine = engine; return this; }
    }
    const car = new Car("Roadster", new PetrolEngine());
    console.log(car.start(), car.engine.range);
    car.swapEngine(new ElectricEngine());
    console.log(car.start(), car.engine.range);
   """, ["Roadster goes vroom 600", "Roadster goes hum 400"], ["Making Car extend Engine because it uses one."], "Add a HybridEngine.", ["has-a", "swappable parts"], "composition", "configurator", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "shared-self", "title": "Every robot says the same name", "objective": "Give each composed part the right object.",
   "starter": """
    const talker = { talk() { return "I am " + name; } };
    let name = "";
    function makeRobot(robotName) {
      name = robotName;
      return Object.assign({ name: robotName }, talker);
    }
    const r1 = makeRobot("R1");
    const r2 = makeRobot("R2");
    console.log(r1.talk());
    console.log(r2.talk());
   """,
   "prediction": {"question": "What does the starter print first?", "options": ["I am R1", "I am R2", "I am", "It throws"], "answer": 1, "explanation": "talk reads the shared outer variable name, which was overwritten by the second robot."},
   "instructions": ["Predict, then run.", "Make `talk` use each robot's own name, so the output is `I am R1` then `I am R2`.", "Press **Run Tests**."],
   "sampleInput": "two robots", "expectedOutput": "I am R1\nI am R2",
   "hints": ["Which name does talk read?", "The single outer variable, not the robot's property.", "Use this.name inside talk (or build talk from a self parameter)."],
   "solution": """
    const talker = { talk() { return "I am " + this.name; } };
    function makeRobot(robotName) {
      return Object.assign({ name: robotName }, talker);
    }
    const r1 = makeRobot("R1");
    const r2 = makeRobot("R2");
    console.log(r1.talk());
    console.log(r2.talk());
   """,
   "tests": [{"name": "Each robot has its own name", "kind": "output", "expect": ["I am R1", "I am R2"]}]},
  {"type": "B", "slug": "compose-abilities", "title": "Compose a character", "objective": "Build objects from ability functions.",
   "starter": """
    // Ability functions take self and return methods:
    //   canAttack(self) -> { attack(target) } returns "<name> hits <target> for <power>"
    //   canHeal(self)   -> { heal() } adds 10 to self.hp and returns the new hp
    // createCharacter(name, stats, ...abilities) returns { name, ...stats } with the abilities mixed in.
    const knight = createCharacter("Knight", { hp: 30, power: 7 }, canAttack);
    const cleric = createCharacter("Cleric", { hp: 20, power: 3 }, canAttack, canHeal);
    console.log(knight.attack("orc"));
    console.log(cleric.heal(), cleric.attack("bat"));
    console.log(typeof knight.heal);
   """,
   "instructions": ["Write `canAttack`, `canHeal` and `createCharacter` above the test lines.", "Abilities must use the `self` they are given.", "Press **Run Tests**."],
   "sampleInput": "knight and cleric", "expectedOutput": "Knight hits orc for 7\n30 Cleric hits bat for 3\nundefined",
   "hints": ["const canHeal = (self) => ({ heal() { self.hp += 10; return self.hp; } });", "const self = { name, ...stats };", "for (const a of abilities) Object.assign(self, a(self));"],
   "solution": """
    const canAttack = (self) => ({ attack(target) { return self.name + " hits " + target + " for " + self.power; } });
    const canHeal = (self) => ({ heal() { self.hp += 10; return self.hp; } });
    function createCharacter(name, stats, ...abilities) {
      const self = { name, ...stats };
      for (const ability of abilities) Object.assign(self, ability(self));
      return self;
    }
    const knight = createCharacter("Knight", { hp: 30, power: 7 }, canAttack);
    const cleric = createCharacter("Cleric", { hp: 20, power: 3 }, canAttack, canHeal);
    console.log(knight.attack("orc"));
    console.log(cleric.heal(), cleric.attack("bat"));
    console.log(typeof knight.heal);
   """,
   "tests": [{"name": "Prints the actions", "kind": "output", "expect": ["Knight hits orc for 7", "30 Cleric hits bat for 3", "undefined"]}, {"name": "No abilities", "kind": "value", "expr": "Object.keys(createCharacter(\"Rock\", { hp: 1 }))", "expect": ["name", "hp"]}]},
  {"type": "C", "slug": "notifier", "title": "A notifier with swappable channels", "objective": "Use delegation to swap behaviour.",
   "starter": """
    // Channels are objects with send(message) returning a string:
    //   emailChannel -> "email: <message>", smsChannel -> "sms: <message>" (only the first 20 characters of the message)
    // class Notifier(channels): notify(message) returns the array of results from every channel.
    //   addChannel(channel) adds one more; it returns this.
    const n = new Notifier([emailChannel]);
    console.log(n.notify("Your order shipped"));
    n.addChannel(smsChannel);
    console.log(n.notify("Your order is out for delivery today"));
   """,
   "instructions": ["Write the two channel objects and the `Notifier` class.", "The Notifier must not know about email or SMS: it only calls `send` on each channel.", "Press **Run Tests**."],
   "sampleInput": "two messages", "expectedOutput": "[\"email: Your order shipped\"]\n[\"email: Your order is out for delivery today\", \"sms: Your order is out fo\"]",
   "hints": ["const smsChannel = { send: (m) => \"sms: \" + m.slice(0, 20) };", "Store channels in a private array copy.", "notify(message) { return this.#channels.map((c) => c.send(message)); }"],
   "solution": """
    const emailChannel = { send: (m) => "email: " + m };
    const smsChannel = { send: (m) => "sms: " + m.slice(0, 20) };
    class Notifier {
      #channels;
      constructor(channels = []) { this.#channels = [...channels]; }
      addChannel(channel) { this.#channels.push(channel); return this; }
      notify(message) { return this.#channels.map((c) => c.send(message)); }
    }
    const n = new Notifier([emailChannel]);
    console.log(n.notify("Your order shipped"));
    n.addChannel(smsChannel);
    console.log(n.notify("Your order is out for delivery today"));
   """,
   "tests": [{"name": "Prints both results", "kind": "output", "expect": ["[\"email: Your order shipped\"]", "[\"email: Your order is out for delivery today\", \"sms: Your order is out fo\"]"]}, {"name": "Works with a fake channel", "kind": "value", "expr": "new Notifier([{ send: (m) => m.length }]).notify(\"abc\")", "expect": [3]}]}
 ],
 "prediction": {"code": "const a = { hi() { return \"A\"; } };\nconst b = { hi() { return \"B\"; } };\nconst o = Object.assign({}, a, b);\nconsole.log(o.hi());\n", "question": "What is printed?", "options": ["A", "B", "AB", "It throws"], "answer": 1, "explanation": "Object.assign copies left to right, so b's hi overwrites a's. Name clashes are a known risk of mixins."},
 "debugging": "debug-089",
 "scenario": {"title": "Payment providers", "text": "A shop first wrote StripeCheckout and PaypalCheckout as subclasses of Checkout. Adding gift cards meant a third copy of the subclass logic. Switching to one Checkout that receives a payment provider object let the team add providers without touching the checkout, and test it with a fake provider.", "code": "class Checkout { constructor(provider) { this.provider = provider; } pay(n) { return this.provider.charge(n); } }\nconsole.log(new Checkout({ charge: (n) => \"charged \" + n }).pay(10));\n"},
 "quiz": [
  Q("q-089-1", "Concept", "Which relationship suits composition?", ["A Circle is a Shape", "A Car has an Engine", "A TypeError is an Error", "None"], 1, ["That is inheritance.", "Correct.", "Inheritance.", "Composition fits has-a."]),
  Q("q-089-2", "Concept", "What is a sign that inheritance is the wrong tool?", ["A subclass overrides a method only to throw", "The class has a constructor", "There are two methods", "The class uses getters"], 0, ["Correct: the parent promised too much.", "Normal.", "Normal.", "Normal."]),
  Q("q-089-3", "Predict the output", "What is printed?", ["fly", "undefined", "function", "It throws"], 1, ["Not given.", "Correct: the penguin never got fly.", "It was not copied.", "Reading is safe."], "const penguin = create(\"Pip\", swimmer);\nconsole.log(typeof penguin.fly);"),
  Q("q-089-4", "Identify the bug", "Why do tests send real emails?", ["The Notifier creates its own EmailClient inside the constructor", "send is async", "Tests are wrong", "Nothing"], 0, ["Correct: inject the client.", "Not the cause.", "The design is.", "It is a problem."], "class Notifier { constructor() { this.client = new EmailClient(); } }"),
  Q("q-089-5", "Concept", "What is delegation?", ["Copying methods", "Forwarding work to a contained object", "Extending a class", "Deleting methods"], 1, ["That is a mixin.", "Correct.", "Inheritance.", "No."]),
  Q("q-089-6", "Compare two solutions", "You need custom error types. Better?", ["class ValidationError extends Error", "Compose an error from abilities", "Use strings", "Use numbers"], 0, ["Correct: a stable is-a relationship.", "Overkill.", "Loses stack traces.", "Loses meaning."])
 ],
 "summary": ["Inheritance models is-a; composition models has-a and can-do.", "Deep inheritance trees are hard to change.", "Compose objects from small parts and pass collaborators in.", "Use inheritance for shallow, stable relationships."],
 "relatedProject": "project-39", "next": "lesson-090",
 "prompts": PR("composition versus inheritance", "Explain composition and inheritance using LEGO and family trees as the analogy.", "Give me five designs and ask whether each should use inheritance or composition.", "My subclass has to override methods just to disable them.", "Create three exercises on composing objects and delegating.", "Review my class hierarchy and suggest where composition would be simpler.")
}
D89 = {"id": "debug-089", "slug": "mixin-name-clash", "lesson": "lesson-089", "level": 4, "category": "Composition", "title": "The widget forgot how to save", "env": "worker",
 "problem": "A form widget mixes in validation and saving. Saving should report the stored data, but it returns the validation result instead.",
 "reproduce": ["Press **Run Code**.", "List the method names of each mixin.", "Check the order of Object.assign."],
 "expected": "valid: true\nsaved: {\"title\":\"Notes\"}", "actual": "valid: true\nsaved: true",
 "broken": """
  const validating = { run(data) { return Boolean(data.title); } };
  const saving = { run(data) { return JSON.stringify(data); } };
  const widget = Object.assign({}, saving, validating);
  const data = { title: "Notes" };
  console.log("valid: " + widget.run(data));
  console.log("saved: " + widget.run(data));
 """,
 "fixed": """
  const validating = { validate(data) { return Boolean(data.title); } };
  const saving = { save(data) { return JSON.stringify(data); } };
  const widget = Object.assign({}, saving, validating);
  const data = { title: "Notes" };
  console.log("valid: " + widget.validate(data));
  console.log("saved: " + widget.save(data));
 """,
 "hints": ["Both mixins define a method with the same name.", "Object.assign overwrites earlier properties with later ones.", "Give each behaviour a distinct, descriptive method name."],
 "tests": [{"name": "Validates and saves", "kind": "output", "expect": ["valid: true", "saved: {\"title\":\"Notes\"}"]}],
 "rootCause": "Both mixins used the method name run, so the later one silently replaced the earlier one when they were combined.",
 "prevention": ["Give mixin methods specific names.", "Prefer delegation to named collaborators over mixing in many methods.", "Test each behaviour after composing."]}

# ------------------------------------------------------------------ Lesson 90
L90 = {
 "number": 90,
 "openingQuestion": "for...of works on arrays, strings, Maps and Sets. Could it work on your own objects too, or on a sequence that never ends?",
 "objective": "Use the iteration protocol, make custom objects iterable with Symbol.iterator, and write generator functions for lazy and infinite sequences.",
 "prerequisites": ["lesson-087", "lesson-049"], "estimatedMinutes": 50, "skills": ["iterators", "generators"],
 "starter": {"code": "function* countdown(from) {\n  while (from > 0) yield from--;\n  return \"liftoff\";\n}\nconst it = countdown(2);\nconsole.log(it.next());\nconsole.log(it.next());\nconsole.log(it.next());\nconsole.log([...countdown(3)]);\n",
  "note": "Each next() runs the generator until the next yield and pauses there."},
 "beginner": [
  "An **iterator** is an object with a `next()` method that returns `{ value, done }` each time you call it.",
  "An **iterable** is anything with a `[Symbol.iterator]()` method that returns an iterator. `for...of`, spread `[...x]` and destructuring all use it.",
  "A **generator function** (`function*`) makes iterators easily: each `yield value` hands out one value and pauses until the next `next()` call.",
  "Arrays, strings, Maps, Sets and `arguments` are built-in iterables. Plain objects are not, unless you add `Symbol.iterator`."
 ],
 "professional": [
  "Generators are **lazy**: values are computed only when asked for. That makes infinite sequences and huge data sets practical, as long as the consumer stops (`break`, `take`).",
  "A generator's `return value` is not included by `for...of` or spread; it appears only as the final `{ value, done: true }` from `next()`.",
  "`yield*` delegates to another iterable, which is how you walk trees and combine sequences.",
  "Small helpers (`take`, `map`, `filter` over iterables) build pipelines that process one item at a time without creating intermediate arrays."
 ],
 "definitions": [
  {"term": "Iterator", "definition": "An object whose next() method returns { value, done } results one at a time."},
  {"term": "Iterable", "definition": "An object with a Symbol.iterator method that returns an iterator."},
  {"term": "Generator function", "definition": "A function* that can pause at each yield and resume on the next call to next()."},
  {"term": "yield", "definition": "Produces one value from a generator and pauses it."},
  {"term": "Lazy evaluation", "definition": "Computing values only when they are needed."}
 ],
 "visual": {"object": "object-074", "title": "Generator execution explorer", "caption": "Step through a generator one next() at a time and watch where it pauses."},
 "examples": [
  EX("manual-iterator", "The protocol by hand", "for...of calls Symbol.iterator, then next() until done.", """
    const letters = ["a", "b"];
    const it = letters[Symbol.iterator]();
    console.log(it.next());
    console.log(it.next());
    console.log(it.next());
    const range = {
      from: 1, to: 3,
      [Symbol.iterator]() {
        let current = this.from;
        const last = this.to;
        return { next: () => current <= last ? { value: current++, done: false } : { value: undefined, done: true } };
      }
    };
    console.log([...range], Math.max(...range));
   """, ["{value: \"a\", done: false}", "{value: \"b\", done: false}", "{value: undefined, done: true}", "[1, 2, 3] 3"], ["Returning the values directly from next() instead of { value, done } objects."], "Make range count down when from > to.", ["Symbol.iterator", "iteration protocol"], "iterators", "language internals"),
  EX("generator-class", "An iterable class with a generator", "A generator method is the easiest way to make a class iterable.", """
    class Playlist {
      #songs;
      constructor(...songs) { this.#songs = songs; }
      *[Symbol.iterator]() {
        for (const song of this.#songs) yield song;
      }
      *shuffleFrom(start) {
        for (let i = 0; i < this.#songs.length; i++) yield this.#songs[(start + i) % this.#songs.length];
      }
    }
    const list = new Playlist("Intro", "Theme", "Outro");
    for (const s of list) console.log("play " + s);
    console.log([...list.shuffleFrom(1)].join(" > "));
    const [first, ...rest] = list;
    console.log(first, rest);
   """, ["play Intro", "play Theme", "play Outro", "Theme > Outro > Intro", "Intro [\"Theme\", \"Outro\"]"], ["Forgetting the * on the generator method."], "Add a *reversed() generator.", ["generator methods", "iterable classes"], "iterators", "music player", difficulty="intermediate"),
  EX("infinite", "Infinite sequences, taken lazily", "Nothing runs until a value is requested, so infinity is fine.", """
    function* ids(prefix) {
      let n = 1;
      while (true) yield prefix + "-" + String(n++).padStart(3, "0");
    }
    function* take(iterable, count) {
      if (count <= 0) return;
      for (const item of iterable) {
        yield item;
        if (--count === 0) return;
      }
    }
    console.log([...take(ids("ord"), 3)]);
    const gen = ids("u");
    gen.next();
    console.log(gen.next().value);
   """, ["[\"ord-001\", \"ord-002\", \"ord-003\"]", "u-002"], ["Spreading an infinite generator without take: the page freezes."], "Write a skip(iterable, n) helper.", ["lazy evaluation", "infinite sequences"], "iterators", "ID generator", difficulty="advanced"),
  EX("yield-star", "Walking a tree with yield*", "yield* hands over to another generator, which makes recursion simple.", """
    const menu = { label: "Home", children: [
      { label: "Shop", children: [{ label: "Lamps", children: [] }, { label: "Pens", children: [] }] },
      { label: "About", children: [] }
    ] };
    function* walk(node, depth = 0) {
      yield "  ".repeat(depth) + node.label;
      for (const child of node.children) yield* walk(child, depth + 1);
    }
    for (const line of walk(menu)) console.log(line);
   """, ["Home", "  Shop", "    Lamps", "    Pens", "  About"], ["Writing yield walk(child) without the star, which yields the generator object itself."], "Yield only the leaf labels.", ["yield*", "recursion"], "iterators", "site navigation", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "plain-object-not-iterable", "title": "The scores cannot be looped", "objective": "Make an object iterable.",
   "starter": """
    const scores = { ana: 7, bo: 9, cy: 4 };
    try {
      for (const s of scores) console.log(s);
    } catch (e) {
      console.log(e.name);
    }
   """,
   "prediction": {"question": "What does the starter print?", "options": ["7 9 4", "ana bo cy", "TypeError", "Nothing"], "answer": 2, "explanation": "Plain objects have no Symbol.iterator, so for...of throws a TypeError."},
   "instructions": ["Predict, then run.", "Add a `[Symbol.iterator]` generator method to `scores` that yields strings like `ana: 7` for each entry (not including the method itself).", "Press **Run Tests**."],
   "sampleInput": "three scores", "expectedOutput": "ana: 7\nbo: 9\ncy: 4",
   "hints": ["Add *[Symbol.iterator]() { ... } to the object.", "Symbol-keyed methods are not listed by Object.entries.", "for (const [name, n] of Object.entries(this)) yield name + \": \" + n;"],
   "solution": """
    const scores = {
      ana: 7, bo: 9, cy: 4,
      *[Symbol.iterator]() {
        for (const [name, n] of Object.entries(this)) yield name + ": " + n;
      }
    };
    try {
      for (const s of scores) console.log(s);
    } catch (e) {
      console.log(e.name);
    }
   """,
   "tests": [{"name": "Prints each score", "kind": "output", "expect": ["ana: 7", "bo: 9", "cy: 4"]}, {"name": "Spread works", "kind": "value", "expr": "[...scores].length", "expect": 3}]},
  {"type": "B", "slug": "range-generator", "title": "A range generator", "objective": "Write a generator with parameters.",
   "starter": """
    // range(start, end, step = 1) yields start, start + step, ... while below end.
    // A negative step counts down while above end. A step of 0 throws RangeError("step cannot be 0").
    console.log([...range(0, 5)]);
    console.log([...range(10, 0, -3)]);
    console.log([...range(2, 3, 0.5)]);
   """,
   "instructions": ["Write `function* range(start, end, step = 1)` above the test lines.", "Throw the RangeError when step is 0 (it is fine for the error to appear when iteration starts).", "Press **Run Tests**."],
   "sampleInput": "three ranges", "expectedOutput": "[0, 1, 2, 3, 4]\n[10, 7, 4, 1]\n[2, 2.5]",
   "hints": ["if (step === 0) throw new RangeError(\"step cannot be 0\");", "Choose the condition by the sign of step.", "for (let n = start; step > 0 ? n < end : n > end; n += step) yield n;"],
   "solution": """
    function* range(start, end, step = 1) {
      if (step === 0) throw new RangeError("step cannot be 0");
      for (let n = start; step > 0 ? n < end : n > end; n += step) yield n;
    }
    console.log([...range(0, 5)]);
    console.log([...range(10, 0, -3)]);
    console.log([...range(2, 3, 0.5)]);
   """,
   "tests": [{"name": "Prints three ranges", "kind": "output", "expect": ["[0, 1, 2, 3, 4]", "[10, 7, 4, 1]", "[2, 2.5]"]}, {"name": "Step 0 throws", "kind": "value", "expr": "(() => { try { [...range(0, 1, 0)]; return \"no error\"; } catch (e) { return e.message; } })()", "expect": "step cannot be 0"}, {"name": "Is a generator", "kind": "value", "expr": "typeof range(0, 1).next", "expect": "function"}]},
  {"type": "C", "slug": "lazy-pipeline", "title": "A lazy data pipeline", "objective": "Combine generator helpers into a pipeline.",
   "starter": """
    // Write generator helpers: map(iterable, fn), filter(iterable, fn), take(iterable, n).
    // naturals() yields 1, 2, 3, ... forever.
    // Using them, print the first 4 square numbers that are even: [4, 16, 36, 64]
    // Also count how many naturals were actually read: "read 8 numbers"
   """,
   "instructions": ["Write the four generators.", "Build the pipeline `take(filter(map(naturals(), square), isEven), 4)`.", "Count reads by incrementing a counter inside `naturals`. Print the array, then `read <n> numbers`. Press **Run Tests**."],
   "sampleInput": "infinite naturals", "expectedOutput": "[4, 16, 36, 64]\nread 8 numbers",
   "hints": ["function* map(it, fn) { for (const x of it) yield fn(x); }", "take must stop BEFORE asking for one more value: return as soon as it has n items.", "let reads = 0; function* naturals() { for (let n = 1; ; n++) { reads++; yield n; } }"],
   "solution": """
    let reads = 0;
    function* naturals() { for (let n = 1; ; n++) { reads++; yield n; } }
    function* map(it, fn) { for (const x of it) yield fn(x); }
    function* filter(it, fn) { for (const x of it) if (fn(x)) yield x; }
    function* take(it, n) {
      if (n <= 0) return;
      for (const x of it) { yield x; if (--n === 0) return; }
    }
    const result = [...take(filter(map(naturals(), (n) => n * n), (n) => n % 2 === 0), 4)];
    console.log(result);
    console.log("read " + reads + " numbers");
   """,
   "tests": [{"name": "Prints squares and reads", "kind": "output", "expect": ["[4, 16, 36, 64]", "read 8 numbers"]}, {"name": "take is lazy", "kind": "value", "expr": "[...take(naturals(), 2)]", "expect": [1, 2]}, {"name": "filter works on arrays", "kind": "value", "expr": "[...filter([1, 2, 3, 4], (n) => n > 2)]", "expect": [3, 4]}]}
 ],
 "prediction": {"code": "function* g() { yield 1; yield 2; return 3; }\nconsole.log([...g()]);\n", "question": "What is printed?", "options": ["[1, 2, 3]", "[1, 2]", "[3]", "[]"], "answer": 1, "explanation": "Spread stops when done is true and ignores the returned value 3."},
 "debugging": "debug-090",
 "scenario": {"title": "Paging through a large list", "text": "A reporting page needs rows in batches of 50 from a list of 100,000 records. A generator that yields one batch at a time lets the page render the first batch immediately and ask for the next only when the user scrolls, instead of building every batch up front.", "code": "function* batches(rows, size) { for (let i = 0; i < rows.length; i += size) yield rows.slice(i, i + size); }\nconst b = batches([1, 2, 3, 4, 5], 2);\nconsole.log(b.next().value, b.next().value);\n"},
 "quiz": [
  Q("q-090-1", "Concept", "What does an iterator's next() return?", ["The next value only", "An object { value, done }", "An array", "A promise"], 1, ["It is wrapped.", "Correct.", "No.", "Only async iterators do."]),
  Q("q-090-2", "Concept", "What makes an object usable in for...of?", ["A length property", "A Symbol.iterator method", "Being an object", "A next property"], 1, ["Not enough.", "Correct.", "Plain objects are not iterable.", "That makes it an iterator, not an iterable."]),
  Q("q-090-3", "Predict the output", "What is printed?", ["1", "2", "undefined", "{value: 1, done: false}"], 3, ["next returns an object.", "No.", "No.", "Correct."], "function* g() { yield 1; }\nconsole.log(g().next());"),
  Q("q-090-4", "Identify the bug", "Why does the page freeze?", ["yield is wrong", "Spreading an infinite generator never finishes", "Generators are slow", "Missing return"], 1, ["It is valid.", "Correct: take a limited number.", "Not the cause.", "An infinite one never returns."], "function* forever() { let n = 0; while (true) yield n++; }\nconst all = [...forever()];"),
  Q("q-090-5", "Concept", "What does yield* do?", ["Yields a star", "Delegates to another iterable, yielding each of its values", "Ends the generator", "Multiplies"], 1, ["No.", "Correct.", "That is return.", "No."]),
  Q("q-090-6", "Compare two solutions", "Filtering the first 3 matches from a million items. Better?", ["items.filter(fn).slice(0, 3)", "A lazy take(filter(items, fn), 3)", "Both are the same", "Neither works"], 1, ["Checks every item.", "Correct: stops after 3 matches.", "Different work.", "Both work."])
 ],
 "summary": ["Iterators return { value, done } from next().", "Symbol.iterator makes any object work with for...of and spread.", "Generators pause at each yield and make iterators easy.", "Lazy pipelines process only what is needed."],
 "relatedProject": "project-33", "next": "lesson-091",
 "prompts": PR("iterators and generators", "Explain iterators and generators using a ticket dispenser as the analogy.", "Give me five generator snippets with next() calls to predict.", "My generator spread never finishes.", "Create three exercises on Symbol.iterator, generators and lazy helpers.", "Review my data processing for places a lazy generator would help.")
}
D90 = {"id": "debug-090", "slug": "reused-iterator", "lesson": "lesson-090", "level": 4, "category": "Iterators", "title": "The second report is empty", "env": "worker",
 "problem": "Two reports should both list the orders, but the second report always prints nothing.",
 "reproduce": ["Press **Run Code**.", "Count the lines in each report.", "Check what orders holds and how many times it can be read."],
 "expected": "count: 3\ntotal: 60", "actual": "count: 3\ntotal: 0",
 "broken": """
  function* loadOrders() {
    yield { id: 1, total: 10 };
    yield { id: 2, total: 20 };
    yield { id: 3, total: 30 };
  }
  const orders = loadOrders();
  let count = 0;
  for (const o of orders) count++;
  console.log("count: " + count);
  let total = 0;
  for (const o of orders) total += o.total;
  console.log("total: " + total);
 """,
 "fixed": """
  function* loadOrders() {
    yield { id: 1, total: 10 };
    yield { id: 2, total: 20 };
    yield { id: 3, total: 30 };
  }
  const orders = [...loadOrders()];
  let count = 0;
  for (const o of orders) count++;
  console.log("count: " + count);
  let total = 0;
  for (const o of orders) total += o.total;
  console.log("total: " + total);
 """,
 "hints": ["What is orders: an array or a generator object?", "A generator object can be iterated only once; afterwards it is done.", "Collect it into an array, or call loadOrders() again for each pass."],
 "tests": [{"name": "Both reports have data", "kind": "output", "expect": ["count: 3", "total: 60"]}],
 "rootCause": "A generator object is a one-shot iterator. The first loop used it up, so the second loop received no values.",
 "prevention": ["Spread a generator into an array if you need several passes.", "Or create a fresh generator for each pass.", "Make reusable classes iterable with a Symbol.iterator generator method, which creates a new iterator each time."]}

if __name__ == "__main__":
    for L in (L86, L87, L88, L89, L90): write_lesson(L)
    for D in (D86, D87, D88, D89, D90): write_debug(D)
    print("module 18 written")
