"""Module 15 · Browser Application Architecture (Lessons 71–75)."""
from authoring import write_lesson, write_debug
from module_02 import Q
from lv2 import PR
from lv3 import DEX

# ------------------------------------------------------------------ Lesson 71
L71 = {
 "number": 71,
 "openingQuestion": "Your app works, but every function reads the DOM, changes data and formats text at the same time. What happens when you need to change one of those?",
 "objective": "Split a browser app into data, logic and presentation layers, so rules can be tested without a page and the UI can change without touching the rules.",
 "prerequisites": ["lesson-070", "lesson-067"], "estimatedMinutes": 45, "skills": ["architecture", "separation-of-concerns"],
 "starter": {"code": "// data\nconst products = [{ name: \"Lamp\", price: 30 }, { name: \"Mug\", price: 8 }];\n// logic (no DOM)\nconst cheap = (list, max) => list.filter((p) => p.price <= max);\n// presentation (no rules)\nconst label = (p) => `${p.name} ($${p.price})`;\nconsole.log(cheap(products, 10).map(label).join(\", \"));\n",
  "note": "Three small pieces: data, a rule that knows nothing about the page, and formatting that knows nothing about the rules."},
 "beginner": [
  "**Separation of concerns** means each part of the code has one job. A common split for browser apps is **data**, **logic** and **presentation**.",
  "The **data** layer holds and saves information (state, storage, network). The **logic** layer holds the rules (totals, filters, validation) as plain functions.",
  "The **presentation** layer reads from the DOM, writes to the DOM, and wires up events. It calls the logic; it does not contain the rules.",
  "Logic functions that do not touch the page can be tested with a few `console.log` checks, or later with a test runner, without opening a browser."
 ],
 "professional": [
  "Dependencies point one way: presentation → logic → data shapes. Logic never imports DOM code, which keeps it reusable in Node.js, workers and other UIs.",
  "Pass data into functions instead of reading globals (`total(cart)` rather than `total()` reading `window.cart`). Explicit inputs make behaviour obvious and tests trivial.",
  "A thin \"controller\" (event handlers) translates events into logic calls and state updates, then asks the view to render. Most bugs then fall clearly into one layer.",
  "In larger codebases each layer becomes a module or folder (Lesson 91 covers ES modules), and frameworks follow the same split under names like services, stores and components."
 ],
 "definitions": [
  {"term": "Separation of concerns", "definition": "Organising code so each part has one responsibility, such as data, rules or display."},
  {"term": "Data layer", "definition": "Code that holds, loads and saves the application's data."},
  {"term": "Logic layer", "definition": "Plain functions with the app's rules, such as calculations, filters and validation, without DOM access."},
  {"term": "Presentation layer", "definition": "Code that renders the interface and handles user events."},
  {"term": "Pure function", "definition": "A function whose result depends only on its inputs and that changes nothing outside itself."}
 ],
 "visual": {"object": "object-045", "title": "Application state visualizer", "caption": "Follow one click through the layers: the event handler calls a rule, the rule returns new state, and the view renders it."},
 "examples": [
  DEX("tangled", "Tangled versus separated", "The same feature written twice: once mixed, once in layers.", """
    <p id="a"></p>
    <p id="b"></p>
   """, """
    // Tangled: rule, data and display in one function
    function showTotalTangled() {
      const prices = [...document.querySelectorAll(".price")].map((el) => Number(el.textContent));
      document.querySelector("#a").textContent = "Total: " + prices.reduce((s, p) => s + p, 0);
    }
    showTotalTangled();
    // Separated
    const cart = [12, 30];                                   // data
    const total = (prices) => prices.reduce((s, p) => s + p, 0); // logic
    const renderTotal = (el, value) => { el.textContent = "Total: " + value; }; // presentation
    renderTotal(document.querySelector("#b"), total(cart));
    console.log(document.querySelector("#a").textContent, "|", document.querySelector("#b").textContent);
    console.log(total([1, 2, 3]));
   """, ["Total: 0 | Total: 42", "6"], ["Reading numbers out of the page inside a calculation, which silently returns 0 when the markup changes."], "Add a discount rule to the logic layer only.", ["layers", "pure functions"], "app architecture", "checkout"),
  DEX("logic-module", "A logic layer with no DOM", "Rules as pure functions are easy to check with quick tests.", """
    <p>Rules run without the page.</p>
   """, """
    const rules = {
      lineTotal: (line) => line.price * line.qty,
      cartTotal: (lines) => lines.reduce((s, l) => s + rules.lineTotal(l), 0),
      freeShipping: (lines) => rules.cartTotal(lines) >= 50
    };
    const check = (name, actual, expected) => console.log(actual === expected ? "pass" : "FAIL", name);
    const lines = [{ price: 20, qty: 2 }, { price: 5, qty: 1 }];
    check("cart total", rules.cartTotal(lines), 45);
    check("no free shipping under 50", rules.freeShipping(lines), false);
    check("free shipping at 50", rules.freeShipping([...lines, { price: 5, qty: 1 }]), true);
   """, ["pass cart total", "pass no free shipping under 50", "pass free shipping at 50"], ["Putting document.querySelector inside cartTotal, which makes it impossible to test without a page."], "Add a rule for a 10% discount over 100.", ["logic layer", "testing"], "app architecture", "shop", difficulty="intermediate"),
  DEX("controller", "Event handlers as a thin controller", "The handler reads input, calls logic, updates state and renders. Nothing else.", """
    <form id="f"><input name="amount" value="40"><button>Add expense</button></form>
    <p id="total"></p>
   """, """
    // data
    const state = { expenses: [] };
    // logic
    const parseAmount = (text) => { const n = Number(text); return Number.isFinite(n) && n > 0 ? n : null; };
    const addExpense = (s, amount) => ({ ...s, expenses: [...s.expenses, amount] });
    const sum = (s) => s.expenses.reduce((a, b) => a + b, 0);
    // presentation
    const form = document.querySelector("#f");
    let current = state;
    function render() { document.querySelector("#total").textContent = "Spent: $" + sum(current); }
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const amount = parseAmount(form.elements.amount.value);
      if (amount === null) return;
      current = addExpense(current, amount);
      render();
    });
    form.requestSubmit();
    form.elements.amount.value = "abc";
    form.requestSubmit();
    console.log(document.querySelector("#total").textContent, current.expenses.length);
   """, ["Spent: $40 1", ], ["Validating, calculating and formatting all inside the submit handler."], "Add a Clear button that resets state through a logic function.", ["controller", "data flow"], "app architecture", "budget tracker", difficulty="intermediate"),
  DEX("view-swap", "Changing the view without touching rules", "Two different views render the same data with the same logic.", """
    <ul id="list"></ul>
    <table><tbody id="table"></tbody></table>
   """, """
    const tasks = [{ title: "Report", done: true }, { title: "Slides", done: false }];
    const pending = (list) => list.filter((t) => !t.done);
    function renderList(el, items) {
      el.replaceChildren(...items.map((t) => Object.assign(document.createElement("li"), { textContent: t.title })));
    }
    function renderTable(el, items) {
      el.replaceChildren(...items.map((t) => {
        const tr = document.createElement("tr");
        tr.append(Object.assign(document.createElement("td"), { textContent: t.title }), Object.assign(document.createElement("td"), { textContent: "pending" }));
        return tr;
      }));
    }
    renderList(document.querySelector("#list"), pending(tasks));
    renderTable(document.querySelector("#table"), pending(tasks));
    console.log(document.querySelector("#list").textContent, "|", document.querySelector("#table").textContent);
   """, ["Slides | Slidespending"], ["Copying the filtering rule into each view, so the two views drift apart."], "Add a card view that uses the same pending rule.", ["views", "reuse"], "app architecture", "task manager", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "extract-rule", "title": "Pull the rule out of the handler", "objective": "Move logic into a pure function.", "env": "dom",
   "html": """
    <input id="age" value="17">
    <button id="check" type="button">Check</button>
    <p id="out"></p>
   """,
   "starter": """
    document.querySelector("#check").addEventListener("click", () => {
      const age = Number(document.querySelector("#age").value);
      document.querySelector("#out").textContent = age >= 18 ? "Welcome" : "Sorry, adults only";
    });
    document.querySelector("#check").click();
    console.log(typeof canEnter === "function" ? canEnter(18) : "no rule");
   """,
   "prediction": {"question": "What does the starter print?", "options": ["true", "no rule", "Welcome", "It throws"], "answer": 1, "explanation": "There is no canEnter function yet; typeof on an undeclared name gives \"undefined\" without throwing."},
   "instructions": ["Predict, then run.", "Create a pure function `canEnter(age)` that returns `true` for 18 or more, and use it inside the handler.", "Press **Run Tests**."],
   "sampleInput": "17", "expectedOutput": "true",
   "hints": ["const canEnter = (age) => age >= 18; (or a function declaration)", "The handler calls canEnter(age).", "canEnter must not read the DOM."],
   "solution": """
    function canEnter(age) {
      return age >= 18;
    }
    document.querySelector("#check").addEventListener("click", () => {
      const age = Number(document.querySelector("#age").value);
      document.querySelector("#out").textContent = canEnter(age) ? "Welcome" : "Sorry, adults only";
    });
    document.querySelector("#check").click();
    console.log(typeof canEnter === "function" ? canEnter(18) : "no rule");
   """,
   "tests": [{"name": "Prints true", "kind": "output", "expect": ["true"]}, {"name": "The page still works", "kind": "value", "expr": "document.querySelector(\"#out\").textContent", "expect": "Sorry, adults only"}, {"name": "canEnter(17) is false", "kind": "value", "expr": "canEnter(17)", "expect": False}]},
  {"type": "B", "slug": "grade-report", "title": "Three layers for a grade report", "objective": "Write the logic and presentation separately.", "env": "dom",
   "html": """
    <ul id="report"></ul>
   """,
   "starter": """
    const students = [{ name: "Ana", score: 91 }, { name: "Ben", score: 68 }, { name: "Cy", score: 79 }];
    // logic: grade(score) -> "A" (90+), "B" (75+), "C" otherwise
    function grade(score) {
      // TODO
    }
    // presentation: render(list) -> one li per student: "Ana: A"
    function render(list) {
      // TODO
    }
    render(students);
    console.log(document.querySelector("#report").textContent);
   """,
   "instructions": ["Complete `grade(score)` (pure) and `render(list)` (DOM only, calling grade).", "Each li reads `Name: Grade`.", "Press **Run Tests**."],
   "sampleInput": "three students", "expectedOutput": "Ana: ABen: CCy: B",
   "hints": ["if (score >= 90) return \"A\";", "replaceChildren with a map of li elements.", "li.textContent = s.name + \": \" + grade(s.score);"],
   "solution": """
    const students = [{ name: "Ana", score: 91 }, { name: "Ben", score: 68 }, { name: "Cy", score: 79 }];
    function grade(score) {
      if (score >= 90) return "A";
      if (score >= 75) return "B";
      return "C";
    }
    function render(list) {
      document.querySelector("#report").replaceChildren(...list.map((s) => {
        const li = document.createElement("li");
        li.textContent = s.name + ": " + grade(s.score);
        return li;
      }));
    }
    render(students);
    console.log(document.querySelector("#report").textContent);
   """,
   "tests": [{"name": "Prints the report", "kind": "output", "expect": ["Ana: ABen: CCy: B"]}, {"name": "Boundaries", "kind": "value", "expr": "[grade(90), grade(75), grade(74)]", "expect": ["A", "B", "C"]}, {"name": "grade does not use the DOM", "kind": "check", "code": r"const m = __jspa.source.match(/function grade[\s\S]*?\n\}/); return !!m && !/document/.test(m[0])", "expectText": "no document inside grade"}]},
  {"type": "C", "slug": "layered-converter", "title": "A layered unit converter", "objective": "Build a small app with clear layers.", "env": "dom",
   "html": """
    <form id="conv">
      <input name="km" value="5">
      <button>Convert</button>
    </form>
    <p id="result" role="status"></p>
   """,
   "starter": """
    // logic:    kmToMiles(km) -> miles rounded to 2 decimals (1 km = 0.621371 mi)
    //           parseKm(text) -> a number >= 0, or null
    // view:     showResult(text) -> writes into #result
    // controller: on submit (preventDefault) parse, convert or show "Enter a distance"
    // Submit "5", then "-1", logging #result each time.
   """,
   "instructions": ["Write the logic functions `kmToMiles` and `parseKm`, the view function `showResult`, and a submit handler that connects them.", "Show `5 km = 3.11 mi` for valid input and `Enter a distance` otherwise.", "Submit `5`, then `-1`, log `#result` after each, and press **Run Tests**."],
   "sampleInput": "5, then -1", "expectedOutput": "5 km = 3.11 mi\nEnter a distance",
   "hints": ["Math.round(km * 0.621371 * 100) / 100", "const n = Number(text); return text.trim() !== \"\" && n >= 0 ? n : null;", "The handler is the only place that touches both."],
   "solution": """
    const kmToMiles = (km) => Math.round(km * 0.621371 * 100) / 100;
    const parseKm = (text) => { const n = Number(text); return text.trim() !== "" && Number.isFinite(n) && n >= 0 ? n : null; };
    const showResult = (text) => { document.querySelector("#result").textContent = text; };
    const form = document.querySelector("#conv");
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const km = parseKm(form.elements.km.value);
      showResult(km === null ? "Enter a distance" : `${km} km = ${kmToMiles(km)} mi`);
    });
    form.requestSubmit();
    console.log(document.querySelector("#result").textContent);
    form.elements.km.value = "-1";
    form.requestSubmit();
    console.log(document.querySelector("#result").textContent);
   """,
   "tests": [{"name": "Prints both results", "kind": "output", "expect": ["5 km = 3.11 mi", "Enter a distance"]}, {"name": "Logic: conversion", "kind": "value", "expr": "kmToMiles(10)", "expect": 6.21}, {"name": "Logic: parsing", "kind": "value", "expr": "[parseKm(\"\"), parseKm(\"abc\"), parseKm(\"0\")]", "expect": [None, None, 0]}]}
 ],
 "prediction": {"code": "const applyDiscount = (price, pct) => price - price * pct / 100;\nconst prices = [100, 40];\nconsole.log(prices.map((p) => applyDiscount(p, 10)).join(\" \"), prices.join(\" \"));\n", "question": "What is printed?", "options": ["90 36 90 36", "90 36 100 40", "10 4 100 40", "90 36"], "answer": 1, "explanation": "The pure function returns new values; map builds a new array and the original prices are unchanged."},
 "debugging": "debug-071",
 "scenario": {"title": "Redesigns without rewrites", "text": "A team redesigns its booking app's interface. Because pricing, availability and validation live in plain logic modules with tests, the new UI is built on top of the same functions, and the rules are untouched.", "code": "const layers = { data: \"state + storage\", logic: \"rules (tested)\", presentation: \"new design\" };\nfor (const [k, v] of Object.entries(layers)) console.log(k + \": \" + v);\n"},
 "quiz": [
  Q("q-071-1", "Concept", "Which layer should hold a rule like \"free shipping over $50\"?", ["Presentation", "Logic", "CSS", "HTML"], 1, ["It only displays.", "Correct.", "No.", "No."]),
  Q("q-071-2", "Concept", "Why keep logic functions free of DOM access?", ["They run faster", "They can be tested and reused without a page", "The DOM is read-only", "It is required by browsers"], 1, ["Not the reason.", "Correct.", "It is not.", "It is not."]),
  Q("q-071-3", "Identify the bug", "Why does total() return 0 after the page was redesigned?", ["It reads prices from elements whose class changed", "reduce is broken", "Number fails", "The cart is empty"], 0, ["Correct: compute from data, not markup.", "It works.", "It works.", "The data is fine."], 'const total = () => [...document.querySelectorAll(".price")].reduce((s, el) => s + Number(el.textContent), 0);'),
  Q("q-071-4", "Concept", "What should an event handler do in a layered app?", ["Contain all the rules", "Read input, call logic, update state, render", "Store data in the DOM", "Nothing"], 1, ["Rules go in logic.", "Correct.", "No.", "It connects the layers."]),
  Q("q-071-5", "Predict the output", "What is printed?", ["2", "4", "undefined", "NaN"], 1, ["Doubled.", "Correct.", "It returns.", "Numbers."], "const double = (n) => n * 2;\nconsole.log(double(2));"),
  Q("q-071-6", "Compare two solutions", "Two views show the same filtered list. Which is better?", ["Each view filters in its own way", "Both views call one shared filter function", "Store the filtered list in the HTML", "Filter with CSS"], 1, ["They drift apart.", "Correct.", "Fragile.", "Hides but keeps data."])
 ],
 "summary": ["Split apps into data, logic and presentation.", "Logic is plain functions with no DOM access.", "Handlers connect layers: input → logic → state → render.", "Layered code is easier to test, change and reuse."],
 "relatedProject": "project-09", "next": "lesson-072",
 "prompts": PR("separating data, logic and presentation", "Explain data, logic and presentation layers with a small shopping cart.", "Give me six small functions and ask which layer each belongs to and why.", "My total calculation broke when a designer renamed a CSS class.", "Create three refactoring exercises that move rules out of event handlers.", "Review my app and point out where DOM code, rules and data are mixed.")
}
D71 = {"id": "debug-071", "slug": "rule-reads-dom", "lesson": "lesson-071", "level": 3, "category": "Separation of concerns", "title": "Shipping is free for everyone", "env": "dom",
 "html": """
  <p>Subtotal: <span id="subtotal">$32.00</span></p>
 """,
 "problem": "Free shipping should start at $50, but every order gets it. The rule reads the subtotal from the page.",
 "reproduce": ["Press **Run Code**.", "Log the number the rule computes.", "Ask what Number(\"$32.00\") gives."],
 "expected": "free shipping: false", "actual": "free shipping: true",
 "broken": """
  function freeShipping() {
    const subtotal = Number(document.getElementById("subtotal").textContent);
    return !(subtotal < 50);
  }
  console.log("free shipping: " + freeShipping());
 """,
 "fixed": """
  const cart = [{ price: 20, qty: 1 }, { price: 6, qty: 2 }];
  const subtotal = (lines) => lines.reduce((s, l) => s + l.price * l.qty, 0);
  function freeShipping(lines) {
    return subtotal(lines) >= 50;
  }
  document.getElementById("subtotal").textContent = "$" + subtotal(cart).toFixed(2);
  console.log("free shipping: " + freeShipping(cart));
 """,
 "hints": ["What is Number(\"$32.00\")?", "NaN < 50 is false, so the negated check is true.", "Compute the rule from data passed in, not from formatted text."],
 "tests": [{"name": "Prints free shipping: false", "kind": "output", "expect": ["free shipping: false"]}, {"name": "Free at $50", "kind": "value", "expr": "freeShipping([{ price: 50, qty: 1 }])", "expect": True}],
 "rootCause": "The rule parsed a formatted price (\"$32.00\") from the page, got NaN, and the negated comparison treated NaN as eligible.",
 "prevention": ["Keep rules in the logic layer and pass data in.", "Never parse values back out of formatted display text.", "Write quick checks for boundary values."]}

# ------------------------------------------------------------------ Lesson 72
L72 = {
 "number": 72,
 "openingQuestion": "You built a great card for one product. Now you need fifty, each with different data. Copy and paste?",
 "objective": "Write reusable UI components as functions that take data and options and return elements, with events reported through callbacks.",
 "prerequisites": ["lesson-071", "lesson-060"], "estimatedMinutes": 45, "skills": ["architecture", "ui-components"],
 "starter": {"code": "function Badge(text, tone = \"info\") {\n  const span = document.createElement(\"span\");\n  span.className = \"badge \" + tone;\n  span.textContent = text;\n  return span;\n}\ndocument.querySelector(\"#host\").append(Badge(\"New\"), Badge(\"Sold out\", \"danger\"));\nconsole.log(document.querySelector(\"#host\").innerHTML);\n",
  "html": "<div id=\"host\"></div>\n",
  "note": "A component function takes data (and options) and returns an element. Call it as often as you like with different data."},
 "beginner": [
  "A **reusable component** is a function that builds one piece of interface from the data you give it: `ProductCard(product)` returns a card element.",
  "Options with defaults (`tone = \"info\"`) let the same component cover small variations without copies.",
  "Components can contain other components: a `ProductList` calls `ProductCard` for each product.",
  "To report clicks, accept a **callback** such as `onSelect`. The component calls it; the page decides what selection means."
 ],
 "professional": [
  "Return elements rather than HTML strings: callers can append them anywhere, listeners can be attached safely, and user text never becomes markup.",
  "Keep components free of global state: everything they need comes in through parameters (\"props\"). That is what makes them reusable and testable.",
  "Accessibility belongs inside the component (labels, roles, keyboard support), so every use is accessible by default.",
  "Web Components (`customElements.define`) package the same idea as a native HTML tag with lifecycle callbacks; the function approach here is the simplest form and maps directly onto frameworks' components."
 ],
 "definitions": [
  {"term": "Reusable component", "definition": "A function or class that builds a piece of interface from data and options so it can be used many times."},
  {"term": "Props", "definition": "The data and options passed into a component."},
  {"term": "Callback prop", "definition": "A function passed into a component that it calls to report events, such as onSelect."},
  {"term": "Composition", "definition": "Building larger components from smaller ones."},
  {"term": "Web Component", "definition": "A custom HTML element defined with customElements.define."}
 ],
 "visual": {"object": "object-053", "title": "Component lifecycle model", "caption": "Create, update and remove component instances and watch props flow in, callbacks flow out and listeners being cleaned up."},
 "examples": [
  DEX("card", "A product card component", "One function, many cards, each built from its own data.", """
    <div id="grid"></div>
   """, """
    function ProductCard({ name, price, sale = false }) {
      const card = document.createElement("article");
      card.className = "card";
      const title = document.createElement("h3");
      title.textContent = name;
      const p = document.createElement("p");
      p.textContent = "$" + price + (sale ? " (sale)" : "");
      card.append(title, p);
      return card;
    }
    const products = [{ name: "Lamp", price: 30 }, { name: "Mug", price: 8, sale: true }];
    document.querySelector("#grid").append(...products.map(ProductCard));
    console.log(document.querySelectorAll(".card").length, document.querySelector("#grid").textContent);
   """, ["2 Lamp$30Mug$8 (sale)"], ["Copying the card markup for each product and fixing a bug in only one copy."], "Add an optional image URL prop.", ["components", "props"], "reusable components", "online shop", css=".card { border: 1px solid #ccc; padding: 8px; margin: 4px 0; }"),
  DEX("callback", "Reporting events with callbacks", "The component calls onSelect; the page decides what happens.", """
    <ul id="list"></ul>
    <p id="chosen"></p>
   """, """
    function SelectableList(items, { onSelect }) {
      const ul = document.createElement("ul");
      for (const item of items) {
        const li = document.createElement("li");
        const button = document.createElement("button");
        button.type = "button";
        button.textContent = item.label;
        button.addEventListener("click", () => onSelect(item));
        li.append(button);
        ul.append(li);
      }
      return ul;
    }
    const list = SelectableList([{ id: "s", label: "Small" }, { id: "l", label: "Large" }], {
      onSelect: (item) => { document.querySelector("#chosen").textContent = "Chosen: " + item.id; }
    });
    document.querySelector("#list").replaceWith(list);
    list.querySelectorAll("button")[1].click();
    console.log(document.querySelector("#chosen").textContent);
   """, ["Chosen: l"], ["Making the component write to #chosen itself, so it only works on one page."], "Mark the chosen button with aria-pressed.", ["callbacks", "inversion of control"], "reusable components", "size picker", difficulty="intermediate"),
  DEX("composition", "Composing components", "Small components combine into bigger ones.", """
    <div id="app"></div>
   """, """
    const el = (tag, props = {}, ...children) => {
      const node = Object.assign(document.createElement(tag), props);
      node.append(...children);
      return node;
    };
    const Avatar = (name) => el("span", { className: "avatar", textContent: name[0] });
    const UserRow = (user) => el("li", {}, Avatar(user.name), " " + user.name);
    const UserList = (users) => el("ul", {}, ...users.map(UserRow));
    document.querySelector("#app").append(UserList([{ name: "Ada" }, { name: "Lin" }]));
    console.log(document.querySelector("#app ul").children.length, document.querySelector("#app").textContent);
   """, ["2 A AdaL Lin"], ["Writing one giant function that builds the whole page."], "Add a Badge component for admins.", ["composition", "helper functions"], "reusable components", "team directory", difficulty="intermediate"),
  DEX("custom-element", "A native custom element", "customElements.define turns a class into a real HTML tag.", """
    <price-tag amount="12.5" currency="CAD"></price-tag>
   """, """
    class PriceTag extends HTMLElement {
      connectedCallback() {
        const amount = Number(this.getAttribute("amount"));
        const currency = this.getAttribute("currency") || "USD";
        this.textContent = new Intl.NumberFormat("en-CA", { style: "currency", currency }).format(amount);
      }
    }
    customElements.define("price-tag", PriceTag);
    console.log(document.querySelector("price-tag").textContent);
    const extra = document.createElement("price-tag");
    extra.setAttribute("amount", "3");
    extra.setAttribute("currency", "CAD");
    document.body.append(extra);
    console.log(extra.textContent);
   """, ["$12.50", "$3.00"], ["Forgetting that custom element names must contain a hyphen."], "Re-render when the amount attribute changes with attributeChangedCallback.", ["Web Components", "custom elements"], "reusable components", "pricing page", difficulty="advanced", api="CustomElementRegistry.define")
 ],
 "exercises": [
  {"type": "A", "slug": "global-in-component", "title": "The component only works once", "objective": "Use props instead of globals.", "env": "dom",
   "html": """
    <div id="host"></div>
   """,
   "starter": """
    const user = { name: "Ada" };
    function Greeting() {
      const p = document.createElement("p");
      p.textContent = "Hello, " + user.name;
      return p;
    }
    document.querySelector("#host").append(Greeting({ name: "Lin" }));
    console.log(document.querySelector("#host").textContent);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Hello, Lin", "Hello, Ada", "Hello, undefined", "It throws"], "answer": 1, "explanation": "Greeting ignores its argument and reads the global user."},
   "instructions": ["Predict, then run.", "Make Greeting use the data passed to it.", "Press **Run Tests**."],
   "sampleInput": "{ name: \"Lin\" }", "expectedOutput": "Hello, Lin",
   "hints": ["Add a parameter.", "function Greeting(person) { ... person.name ... }", "Or destructure: function Greeting({ name })."],
   "solution": """
    const user = { name: "Ada" };
    function Greeting({ name }) {
      const p = document.createElement("p");
      p.textContent = "Hello, " + name;
      return p;
    }
    document.querySelector("#host").append(Greeting({ name: "Lin" }));
    console.log(document.querySelector("#host").textContent);
   """,
   "tests": [{"name": "Prints Hello, Lin", "kind": "output", "expect": ["Hello, Lin"]}, {"name": "Works with other data", "kind": "value", "expr": "Greeting({ name: \"Sam\" }).textContent", "expect": "Hello, Sam"}]},
  {"type": "B", "slug": "alert-component", "title": "An alert component", "objective": "Build a component with options and defaults.", "env": "dom",
   "html": """
    <div id="host"></div>
   """,
   "starter": """
    function Alert(message, { tone = "info", dismissible = false } = {}) {
      // TODO: return a div with class "alert <tone>", role "status",
      // the message as text, and (if dismissible) a button "Dismiss"
      // that removes the div
    }
    const host = document.querySelector("#host");
    host.append(Alert("Saved"), Alert("Payment failed", { tone: "error", dismissible: true }));
    host.querySelector("button").click();
    console.log(host.children.length, host.firstElementChild.className);
   """,
   "instructions": ["Complete `Alert(message, options)`.", "It returns a div with class `alert <tone>`, `role=\"status\"`, the message text, and a Dismiss button (when dismissible) that removes the alert.", "Press **Run Tests**."],
   "sampleInput": "two alerts, dismiss one", "expectedOutput": "1 alert info",
   "hints": ["div.className = \"alert \" + tone;", "div.setAttribute(\"role\", \"status\");", "button.addEventListener(\"click\", () => div.remove());"],
   "solution": """
    function Alert(message, { tone = "info", dismissible = false } = {}) {
      const div = document.createElement("div");
      div.className = "alert " + tone;
      div.setAttribute("role", "status");
      div.append(message);
      if (dismissible) {
        const button = document.createElement("button");
        button.type = "button";
        button.textContent = "Dismiss";
        button.addEventListener("click", () => div.remove());
        div.append(" ", button);
      }
      return div;
    }
    const host = document.querySelector("#host");
    host.append(Alert("Saved"), Alert("Payment failed", { tone: "error", dismissible: true }));
    host.querySelector("button").click();
    console.log(host.children.length, host.firstElementChild.className);
   """,
   "tests": [{"name": "Prints 1 alert info", "kind": "output", "expect": ["1 alert info"]}, {"name": "Has role status", "kind": "value", "expr": "Alert(\"x\").getAttribute(\"role\")", "expect": "status"}, {"name": "No button unless dismissible", "kind": "value", "expr": "Alert(\"x\").querySelector(\"button\")", "expect": None}]},
  {"type": "C", "slug": "todo-components", "title": "A to-do list from components", "objective": "Compose components with callbacks.", "env": "dom",
   "html": """
    <div id="app"></div>
   """,
   "starter": """
    // TodoItem(todo, { onToggle }) -> li with a checkbox (checked = todo.done)
    //   and the text; changing the checkbox calls onToggle(todo.id)
    // TodoList(todos, { onToggle }) -> ul of TodoItem
    // App: state = [{id:1,text:"Read",done:false},{id:2,text:"Cook",done:false}]
    //   render() replaces #app's content with TodoList(state, { onToggle })
    //   onToggle flips done and re-renders.
    // Click the second checkbox, then log the done flags joined with ",".
   """,
   "instructions": ["Write `TodoItem`, `TodoList` and a small app as the starter describes.", "Components get everything through parameters; only the app owns state.", "Click the second checkbox, log `state.map((t) => t.done).join(\",\")`, then press **Run Tests**."],
   "sampleInput": "click Cook", "expectedOutput": "false,true",
   "hints": ["checkbox.addEventListener(\"change\", () => onToggle(todo.id));", "document.querySelector(\"#app\").replaceChildren(TodoList(state, { onToggle }));", "Query the checkboxes again after each render."],
   "solution": """
    function TodoItem(todo, { onToggle }) {
      const li = document.createElement("li");
      const box = document.createElement("input");
      box.type = "checkbox";
      box.checked = todo.done;
      box.addEventListener("change", () => onToggle(todo.id));
      li.append(box, " " + todo.text);
      return li;
    }
    function TodoList(todos, props) {
      const ul = document.createElement("ul");
      ul.append(...todos.map((t) => TodoItem(t, props)));
      return ul;
    }
    const state = [{ id: 1, text: "Read", done: false }, { id: 2, text: "Cook", done: false }];
    function onToggle(id) {
      const todo = state.find((t) => t.id === id);
      todo.done = !todo.done;
      render();
    }
    function render() {
      document.querySelector("#app").replaceChildren(TodoList(state, { onToggle }));
    }
    render();
    document.querySelectorAll("#app input")[1].click();
    console.log(state.map((t) => t.done).join(","));
   """,
   "tests": [{"name": "Prints false,true", "kind": "output", "expect": ["false,true"]}, {"name": "The checkbox reflects state", "kind": "value", "expr": "document.querySelectorAll(\"#app input\")[1].checked", "expect": True}, {"name": "TodoItem works alone", "kind": "value", "expr": "(() => { let got = null; const li = TodoItem({ id: 9, text: \"X\", done: true }, { onToggle: (id) => { got = id; } }); li.querySelector(\"input\").dispatchEvent(new Event(\"change\")); return [got, li.textContent.trim()]; })()", "expect": [9, "X"]}]}
 ],
 "prediction": {"code": "function Tag(text, { upper = false } = {}) {\n  return upper ? text.toUpperCase() : text;\n}\nconsole.log(Tag(\"new\"), Tag(\"sale\", { upper: true }));\n", "question": "What is printed?", "options": ["new SALE", "NEW SALE", "new sale", "It throws"], "answer": 0, "explanation": "The default options object gives upper = false for the first call; the second passes upper: true."},
 "debugging": "debug-072",
 "scenario": {"title": "Component libraries", "text": "A company's design system publishes Button, Alert, Card and Modal components. Product teams pass data and callbacks in and never copy markup, so a fix to Modal's focus handling reaches every page at once.", "code": "const uses = { Button: 140, Card: 85, Modal: 23 };\nconsole.log(\"Fix Modal once, update\", uses.Modal, \"screens\");\n"},
 "quiz": [
  Q("q-072-1", "Concept", "What makes a component reusable?", ["It reads global variables", "Everything it needs comes in through parameters", "It is long", "It uses innerHTML"], 1, ["Globals tie it to one page.", "Correct.", "No.", "Not related."]),
  Q("q-072-2", "Concept", "Why accept an onSelect callback instead of changing the page inside the component?", ["Callbacks are faster", "The page decides what selection means, so the component works anywhere", "It is required by the DOM", "To avoid events"], 1, ["Not the reason.", "Correct.", "No.", "It uses events."]),
  Q("q-072-3", "Identify the bug", "Why do all cards show the same title?", ["The component ignores its parameter and reads a global", "map is broken", "append copies", "h3 cannot change"], 0, ["Correct.", "It works.", "It does not copy.", "It can."], "const current = { title: \"Lamp\" };\nfunction Card(item) {\n  return Object.assign(document.createElement(\"h3\"), { textContent: current.title });\n}"),
  Q("q-072-4", "Predict the output", "Badge(\"Hi\") with default tone \"info\" gives className?", ["badge", "badge info", "info", "undefined"], 1, ["The tone is added.", "Correct.", "Both classes.", "It has a default."], 'function Badge(text, tone = "info") { const s = document.createElement("span"); s.className = "badge " + tone; return s; }'),
  Q("q-072-5", "Concept", "Why return elements instead of HTML strings?", ["Strings are not allowed", "Elements can carry listeners and user text stays text", "Elements are smaller", "Strings cannot be appended"], 1, ["They are allowed.", "Correct.", "Not the point.", "They can, with innerHTML."]),
  Q("q-072-6", "Compare two solutions", "Where should keyboard support for a dropdown live?", ["In every page that uses it", "Inside the dropdown component", "In CSS", "Nowhere"], 1, ["Easily forgotten.", "Correct: every use gets it.", "CSS cannot handle keys.", "Excludes keyboard users."])
 ],
 "summary": ["Components are functions from data and options to elements.", "Defaults cover variations; composition builds bigger pieces.", "Callbacks report events without tying the component to a page.", "Keep components free of globals and accessible by default."],
 "relatedProject": "project-09", "next": "lesson-073",
 "prompts": PR("reusable UI components", "Explain function components with props, defaults, callbacks and composition.", "Give me six component functions and calls and ask what each renders.", "My card component shows the same product everywhere.", "Create three exercises that build components and compose them.", "Review my components for globals, HTML strings with user data and missing accessibility.")
}
D72 = {"id": "debug-072", "slug": "shared-default-options", "lesson": "lesson-072", "level": 3, "category": "Component props", "title": "Every chip turns selected", "env": "dom",
 "html": """
  <div id="chips"></div>
 """,
 "problem": "Selecting one filter chip marks all chips as selected, including ones created later.",
 "reproduce": ["Press **Run Code**.", "Log each chip's options object.", "Ask whether the chips share anything."],
 "expected": "true false", "actual": "true true",
 "broken": """
  const defaults = { selected: false };
  function Chip(label, options = defaults) {
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = label;
    button.addEventListener("click", () => {
      options.selected = !options.selected;
      button.setAttribute("aria-pressed", String(options.selected));
    });
    button.isSelected = () => options.selected;
    return button;
  }
  const a = Chip("Red");
  const b = Chip("Blue");
  document.getElementById("chips").append(a, b);
  a.click();
  console.log(a.isSelected(), b.isSelected());
 """,
 "fixed": """
  function Chip(label, { selected = false } = {}) {
    let isOn = selected;
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = label;
    button.addEventListener("click", () => {
      isOn = !isOn;
      button.setAttribute("aria-pressed", String(isOn));
    });
    button.isSelected = () => isOn;
    return button;
  }
  const a = Chip("Red");
  const b = Chip("Blue");
  document.getElementById("chips").append(a, b);
  a.click();
  console.log(a.isSelected(), b.isSelected());
 """,
 "hints": ["Which object does options point to when no options are passed?", "Both chips share the single defaults object and mutate it.", "Give each chip its own state variable; never mutate props."],
 "tests": [{"name": "Only Red is selected", "kind": "output", "expect": ["true false"]}, {"name": "New chips start unselected", "kind": "value", "expr": "Chip(\"Green\").isSelected()", "expect": False}],
 "rootCause": "Every chip without options used the same defaults object and mutated it, so they shared one selected flag.",
 "prevention": ["Treat props as read-only input.", "Keep instance state in local variables.", "Use destructured defaults instead of a shared default object."]}

# ------------------------------------------------------------------ Lesson 73
L73 = {
 "number": 73,
 "openingQuestion": "Several components show the same data. When it changes, how does each one find out?",
 "objective": "Connect components to one store so every state change re-renders the views that depend on it, and keep updates predictable with actions.",
 "prerequisites": ["lesson-072", "lesson-066"], "estimatedMinutes": 50, "skills": ["architecture", "state-driven-ui"],
 "starter": {"code": "const store = createStore({ count: 0 });\nfunction createStore(state) {\n  const subs = new Set();\n  return {\n    get: () => state,\n    dispatch(action) {\n      if (action.type === \"inc\") state = { ...state, count: state.count + 1 };\n      subs.forEach((f) => f(state));\n    },\n    subscribe: (f) => { subs.add(f); f(state); }\n  };\n}\nstore.subscribe((s) => { document.querySelector(\"#a\").textContent = s.count; });\nstore.subscribe((s) => { document.querySelector(\"#b\").textContent = s.count > 0 ? \"busy\" : \"idle\"; });\nstore.dispatch({ type: \"inc\" });\nconsole.log(document.querySelector(\"#a\").textContent, document.querySelector(\"#b\").textContent);\n",
  "html": "<p id=\"a\"></p>\n<p id=\"b\"></p>\n",
  "note": "Two views subscribe to one store. One dispatched action updates the state, and both views re-render from it."},
 "beginner": [
  "In **state-driven rendering**, the interface is always calculated from state. You never edit the page directly in response to a click; you change the state.",
  "A **store** holds the state. Views **subscribe** to it and re-render whenever it changes.",
  "Changes are described as **actions**: small objects such as `{ type: \"add\", text: \"Milk\" }`. One function, the **reducer**, turns the old state and an action into the new state.",
  "Because every change goes through one place, you can log every action and see exactly how the app got into its current state."
 ],
 "professional": [
  "A reducer is pure: `(state, action) => newState`. No DOM, no storage, no time or randomness. That makes it trivially testable and replayable.",
  "Side effects (saving to storage, fetching) run in subscribers or in code around `dispatch`, never inside the reducer.",
  "Re-render only what depends on the part of state that changed (compare old and new slices) when rendering is expensive; for small apps re-rendering everything is fine.",
  "This is the pattern behind Redux, Vuex/Pinia and React's useReducer. Writing it by hand once makes those libraries much easier to understand."
 ],
 "definitions": [
  {"term": "State-driven rendering", "definition": "Rendering the interface entirely from state, and changing the interface only by changing state."},
  {"term": "Action", "definition": "An object describing a change, usually with a type and data."},
  {"term": "Reducer", "definition": "A pure function that takes the current state and an action and returns the new state."},
  {"term": "Dispatch", "definition": "Sending an action to the store so the reducer can apply it."},
  {"term": "Subscriber", "definition": "A function the store calls after each change, typically a view's render."}
 ],
 "visual": {"object": "object-050", "title": "Dynamic list rendering laboratory", "caption": "Dispatch actions to a list app and watch the reducer produce new state and the list re-render, with an action log you can replay."},
 "examples": [
  DEX("reducer", "A reducer", "All changes to a to-do list in one pure function.", """
    <p>Reducer</p>
   """, """
    function todos(state, action) {
      switch (action.type) {
        case "add":
          return [...state, { id: state.length + 1, text: action.text, done: false }];
        case "toggle":
          return state.map((t) => (t.id === action.id ? { ...t, done: !t.done } : t));
        case "clearDone":
          return state.filter((t) => !t.done);
        default:
          return state;
      }
    }
    let s = [];
    for (const a of [{ type: "add", text: "Read" }, { type: "add", text: "Run" }, { type: "toggle", id: 1 }, { type: "clearDone" }]) {
      s = todos(s, a);
      console.log(a.type, JSON.stringify(s.map((t) => t.text + (t.done ? "*" : ""))));
    }
   """, ["add [\"Read\"]", "add [\"Read\",\"Run\"]", "toggle [\"Read*\",\"Run\"]", "clearDone [\"Run\"]"], ["Mutating state inside the reducer (state.push), which breaks change detection and replay."], "Add an \"edit\" action that changes a todo's text.", ["reducer", "actions"], "state-driven rendering", "to-do app", difficulty="intermediate"),
  DEX("connected-views", "Several views, one store", "A list and a counter both re-render from the same state.", """
    <ul id="list"></ul>
    <p id="count"></p>
    <button id="add" type="button">Add</button>
   """, """
    function createStore(reducer, state) {
      const subs = new Set();
      return {
        get: () => state,
        dispatch(action) { state = reducer(state, action); subs.forEach((f) => f(state)); },
        subscribe(f) { subs.add(f); f(state); return () => subs.delete(f); }
      };
    }
    const reducer = (s, a) => (a.type === "add" ? { items: [...s.items, "Item " + (s.items.length + 1)] } : s);
    const store = createStore(reducer, { items: [] });
    store.subscribe((s) => document.querySelector("#list").replaceChildren(...s.items.map((t) => Object.assign(document.createElement("li"), { textContent: t }))));
    store.subscribe((s) => { document.querySelector("#count").textContent = s.items.length + " items"; });
    document.querySelector("#add").addEventListener("click", () => store.dispatch({ type: "add" }));
    document.querySelector("#add").click();
    document.querySelector("#add").click();
    console.log(document.querySelector("#list").children.length, document.querySelector("#count").textContent);
   """, ["2 2 items"], ["Updating the count in the click handler and forgetting it in another place that adds items."], "Add a Remove last button.", ["store", "subscribe"], "state-driven rendering", "inventory", difficulty="intermediate"),
  DEX("effects", "Side effects in subscribers", "Saving belongs next to the store, not inside the reducer.", """
    <p id="theme"></p>
   """, """
    const reducer = (s, a) => (a.type === "setTheme" ? { ...s, theme: a.theme } : s);
    let state = { theme: localStorage.getItem("theme") ?? "light" };
    const subs = [
      (s) => { document.querySelector("#theme").textContent = "Theme: " + s.theme; },
      (s) => localStorage.setItem("theme", s.theme)
    ];
    const dispatch = (a) => { state = reducer(state, a); subs.forEach((f) => f(state)); };
    dispatch({ type: "setTheme", theme: "dark" });
    console.log(document.querySelector("#theme").textContent, localStorage.getItem("theme"));
   """, ["Theme: dark dark"], ["Calling localStorage.setItem inside the reducer, so tests of the reducer write to storage."], "Only save when the theme actually changed.", ["side effects", "persistence"], "state-driven rendering", "settings", difficulty="advanced"),
  DEX("action-log", "Logging and replaying actions", "A log of actions can rebuild any state.", """
    <p>Replay</p>
   """, """
    const reducer = (n, a) => (a.type === "add" ? n + a.by : a.type === "reset" ? 0 : n);
    const log = [];
    let state = 0;
    function dispatch(action) {
      log.push(action);
      state = reducer(state, action);
    }
    dispatch({ type: "add", by: 5 });
    dispatch({ type: "add", by: 2 });
    dispatch({ type: "reset" });
    dispatch({ type: "add", by: 4 });
    console.log("state:", state, "actions:", log.length);
    const replayed = log.slice(0, 2).reduce(reducer, 0);
    console.log("after 2 actions:", replayed);
   """, ["state: 4 actions: 4", "after 2 actions: 7"], ["Changing state outside dispatch, which makes the log incomplete."], "Add an undo that replays all but the last action.", ["replay", "debugging"], "state-driven rendering", "drawing app", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "mutating-reducer", "title": "The reducer changes the old state", "objective": "Return new state instead of mutating.", "env": "dom",
   "html": """
    <p>Reducer</p>
   """,
   "starter": """
    function cart(state, action) {
      if (action.type === "add") {
        state.push(action.item);
        return state;
      }
      return state;
    }
    const before = ["tea"];
    const after = cart(before, { type: "add", item: "mug" });
    console.log(before.length, after.length, before === after);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["1 2 false", "2 2 true", "1 1 true", "2 1 false"], "answer": 1, "explanation": "push changes the original array and the same array is returned, so before and after are one object."},
   "instructions": ["Predict, then run.", "Make the reducer return a new array and leave the old one unchanged.", "Press **Run Tests**."],
   "sampleInput": "[\"tea\"] + mug", "expectedOutput": "1 2 false",
   "hints": ["Do not call push on state.", "Spread into a new array.", "return [...state, action.item];"],
   "solution": """
    function cart(state, action) {
      if (action.type === "add") {
        return [...state, action.item];
      }
      return state;
    }
    const before = ["tea"];
    const after = cart(before, { type: "add", item: "mug" });
    console.log(before.length, after.length, before === after);
   """,
   "tests": [{"name": "Prints 1 2 false", "kind": "output", "expect": ["1 2 false"]}, {"name": "Unknown actions return the same state", "kind": "value", "expr": "(() => { const s = [1]; return cart(s, { type: \"nope\" }) === s; })()", "expect": True}]},
  {"type": "B", "slug": "counter-reducer", "title": "A counter reducer", "objective": "Write a reducer with several actions.", "env": "dom",
   "html": """
    <p>Counter</p>
   """,
   "starter": """
    function counter(state, action) {
      // TODO: "inc" adds action.by (default 1), "dec" subtracts 1 but never
      // below 0, "reset" returns 0; anything else returns state
    }
    const actions = [{ type: "inc" }, { type: "inc", by: 5 }, { type: "dec" }, { type: "dec" }, { type: "reset" }, { type: "dec" }];
    let n = 0;
    const seen = [];
    for (const a of actions) { n = counter(n, a); seen.push(n); }
    console.log(seen.join(" "));
   """,
   "instructions": ["Complete the `counter` reducer as described.", "It must be pure: no DOM, no outside variables.", "Press **Run Tests**."],
   "sampleInput": "inc, inc 5, dec, dec, reset, dec", "expectedOutput": "1 6 5 4 0 0",
   "hints": ["switch (action.type) { ... }", "case \"inc\": return state + (action.by ?? 1);", "case \"dec\": return Math.max(0, state - 1);"],
   "solution": """
    function counter(state, action) {
      switch (action.type) {
        case "inc": return state + (action.by ?? 1);
        case "dec": return Math.max(0, state - 1);
        case "reset": return 0;
        default: return state;
      }
    }
    const actions = [{ type: "inc" }, { type: "inc", by: 5 }, { type: "dec" }, { type: "dec" }, { type: "reset" }, { type: "dec" }];
    let n = 0;
    const seen = [];
    for (const a of actions) { n = counter(n, a); seen.push(n); }
    console.log(seen.join(" "));
   """,
   "tests": [{"name": "Prints the sequence", "kind": "output", "expect": ["1 6 5 4 0 0"]}, {"name": "Unknown action", "kind": "value", "expr": "counter(7, { type: \"other\" })", "expect": 7}]},
  {"type": "C", "slug": "store-app", "title": "A store-driven shopping list", "objective": "Wire a reducer, a store and two views.", "env": "dom",
   "html": """
    <form id="f"><input name="item"><button>Add</button></form>
    <ul id="list"></ul>
    <p id="summary"></p>
   """,
   "starter": """
    // reducer(state, action): "add" appends action.text (trimmed, ignored if empty),
    //   "remove" deletes by index. State shape: { items: [] }
    // createStore(reducer, initial) with get, dispatch, subscribe
    // Views: #list (li per item) and #summary ("N items")
    // The form dispatches "add". Add "Milk", "  ", "Eggs", then dispatch
    // { type: "remove", index: 0 } and log the list text and summary.
   """,
   "instructions": ["Write the reducer and `createStore`, subscribe two views (`#list` and `#summary`), and make the form dispatch `add` on submit (preventDefault).", "Submit `Milk`, `  ` and `Eggs`, dispatch a remove of index 0, then log `#list` text and `#summary` text.", "Press **Run Tests**."],
   "sampleInput": "Milk, blank, Eggs, remove first", "expectedOutput": "Eggs 1 items",
   "hints": ["case \"add\": { const t = action.text.trim(); return t ? { items: [...s.items, t] } : s; }", "case \"remove\": return { items: s.items.filter((_, i) => i !== action.index) };", "Keep the store in a variable named store."],
   "solution": """
    function reducer(s, action) {
      switch (action.type) {
        case "add": {
          const text = action.text.trim();
          return text ? { items: [...s.items, text] } : s;
        }
        case "remove":
          return { items: s.items.filter((_, i) => i !== action.index) };
        default:
          return s;
      }
    }
    function createStore(reducer, state) {
      const subs = new Set();
      return {
        get: () => state,
        dispatch(action) { state = reducer(state, action); subs.forEach((f) => f(state)); },
        subscribe(f) { subs.add(f); f(state); return () => subs.delete(f); }
      };
    }
    const store = createStore(reducer, { items: [] });
    store.subscribe((s) => document.querySelector("#list").replaceChildren(...s.items.map((t) => Object.assign(document.createElement("li"), { textContent: t }))));
    store.subscribe((s) => { document.querySelector("#summary").textContent = s.items.length + " items"; });
    const form = document.querySelector("#f");
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      store.dispatch({ type: "add", text: form.elements.item.value });
      form.reset();
    });
    for (const text of ["Milk", "  ", "Eggs"]) {
      form.elements.item.value = text;
      form.requestSubmit();
    }
    store.dispatch({ type: "remove", index: 0 });
    console.log(document.querySelector("#list").textContent, document.querySelector("#summary").textContent);
   """,
   "tests": [{"name": "Prints Eggs 1 items", "kind": "output", "expect": ["Eggs 1 items"]}, {"name": "Reducer is pure", "kind": "value", "expr": "(() => { const s = { items: [\"a\"] }; const t = reducer(s, { type: \"add\", text: \"b\" }); return [s.items.length, t.items.length]; })()", "expect": [1, 2]}, {"name": "Store state matches", "kind": "value", "expr": "store.get().items", "expect": ["Eggs"]}]}
 ],
 "prediction": {"code": "const reducer = (s, a) => (a.type === \"add\" ? s + 1 : s);\nconst actions = [{ type: \"add\" }, { type: \"noop\" }, { type: \"add\" }];\nconsole.log(actions.reduce(reducer, 10));\n", "question": "What is printed?", "options": ["13", "12", "10", "11"], "answer": 1, "explanation": "Two add actions increase 10 to 12; the unknown action returns the state unchanged."},
 "debugging": "debug-073",
 "scenario": {"title": "Undo in editors", "text": "Drawing and spreadsheet apps keep every change as an action. Undo replays all actions except the last one through the reducer, and collaborative editors send the same actions to other people's browsers to keep everyone in sync.", "code": "const reducer = (s, a) => s + a;\nconst actions = [3, 4, -2];\nconsole.log(\"now:\", actions.reduce(reducer, 0), \"after undo:\", actions.slice(0, -1).reduce(reducer, 0));\n"},
 "quiz": [
  Q("q-073-1", "Concept", "What is a reducer?", ["A function that shrinks arrays", "A pure function (state, action) => new state", "A DOM method", "A storage API"], 1, ["Not specifically.", "Correct.", "No.", "No."]),
  Q("q-073-2", "Concept", "Where should saving to localStorage happen?", ["Inside the reducer", "In a subscriber or around dispatch", "In the action object", "In CSS"], 1, ["Keeps the reducer impure.", "Correct.", "Actions are data.", "No."]),
  Q("q-073-3", "Identify the bug", "Why does the view not update after dispatch?", ["The reducer mutated and returned the same object, and the view skips unchanged state", "dispatch is async", "Arrays cannot be state", "Views cannot subscribe"], 0, ["Correct: return a new object.", "It is synchronous here.", "They can.", "They can."], "case \"add\": state.items.push(action.item); return state;"),
  Q("q-073-4", "Predict the output", "Two views subscribe; one action is dispatched. How many times does each view render, counting the initial render on subscribe?", ["Once", "Twice", "Three times", "Never"], 1, ["Plus the initial render.", "Correct.", "Only one action.", "They render."]),
  Q("q-073-5", "Concept", "What does an action usually contain?", ["DOM elements", "A type and the data needed for the change", "The whole new state", "A function"], 1, ["No.", "Correct.", "That is the reducer's job.", "Actions are plain data."]),
  Q("q-073-6", "Compare two solutions", "A counter appears in the header and the sidebar. Which is more reliable?", ["Each click handler updates both elements", "Both views subscribe to one store and render from state", "The sidebar copies the header's text", "A timer syncs them"], 1, ["Easy to miss one.", "Correct.", "Fragile.", "Wasteful."])
 ],
 "summary": ["The UI is a function of state; change state, not the page.", "Actions describe changes; a pure reducer applies them.", "Views subscribe to a store and re-render.", "Side effects run outside the reducer."],
 "relatedProject": "project-09", "next": "lesson-074",
 "prompts": PR("state-driven rendering", "Explain stores, actions, reducers and subscribers with a small list app.", "Give me six reducers and action lists and ask what the final state is.", "My view does not update after I dispatch an action.", "Create three exercises with reducers and connected views.", "Review my store and reducer for mutation and side effects.")
}
D73 = {"id": "debug-073", "slug": "view-skips-update", "lesson": "lesson-073", "level": 3, "category": "Immutability", "title": "The list never shows new items", "env": "dom",
 "html": """
  <ul id="list"></ul>
 """,
 "problem": "Dispatching add changes the state, but the list keeps showing only the first item. The view skips rendering when the items array has not changed.",
 "reproduce": ["Press **Run Code**.", "Compare the old and new items arrays with ===.", "Ask how the reducer changes the array."],
 "expected": "rendered: 2", "actual": "rendered: 1",
 "broken": """
  function reducer(state, action) {
    if (action.type === "add") {
      state.items.push(action.text);
      return { ...state };
    }
    return state;
  }
  let state = { items: ["Tea"] };
  let lastItems = null;
  function view(s) {
    if (s.items === lastItems) return;
    lastItems = s.items;
    document.getElementById("list").replaceChildren(...s.items.map((t) => Object.assign(document.createElement("li"), { textContent: t })));
  }
  view(state);
  state = reducer(state, { type: "add", text: "Mug" });
  view(state);
  console.log("rendered: " + document.getElementById("list").children.length);
 """,
 "fixed": """
  function reducer(state, action) {
    if (action.type === "add") {
      return { ...state, items: [...state.items, action.text] };
    }
    return state;
  }
  let state = { items: ["Tea"] };
  let lastItems = null;
  function view(s) {
    if (s.items === lastItems) return;
    lastItems = s.items;
    document.getElementById("list").replaceChildren(...s.items.map((t) => Object.assign(document.createElement("li"), { textContent: t })));
  }
  view(state);
  state = reducer(state, { type: "add", text: "Mug" });
  view(state);
  console.log("rendered: " + document.getElementById("list").children.length);
 """,
 "hints": ["The state object is new, but is the items array new?", "push changes the existing array, so items === lastItems is still true.", "Create a new items array in the reducer."],
 "tests": [{"name": "Prints rendered: 2", "kind": "output", "expect": ["rendered: 2"]}, {"name": "The reducer does not mutate", "kind": "value", "expr": "(() => { const s = { items: [] }; reducer(s, { type: \"add\", text: \"x\" }); return s.items.length; })()", "expect": 0}],
 "rootCause": "The reducer mutated the items array and only copied the outer object. The view compared arrays by reference and concluded nothing changed.",
 "prevention": ["Copy every level you change in a reducer.", "Never mutate state; return new arrays and objects.", "Test that reducers leave their input unchanged."]}

# ------------------------------------------------------------------ Lesson 74
L74 = {
 "number": 74,
 "openingQuestion": "A catalogue has 240 products. How do people find the six they care about?",
 "objective": "Implement search, filters, sorting and pagination as pure functions over state, and render the visible page with counts and accessible controls.",
 "prerequisites": ["lesson-073", "lesson-033"], "estimatedMinutes": 50, "skills": ["architecture", "search-filter-pagination"],
 "starter": {"code": "const products = [\"Desk lamp\", \"Floor lamp\", \"Mug\", \"Lamp shade\", \"Desk\"];\nconst search = (list, q) => list.filter((p) => p.toLowerCase().includes(q.trim().toLowerCase()));\nconst page = (list, n, size) => list.slice((n - 1) * size, n * size);\nconst found = search(products, \"lamp\");\nconsole.log(found.length, page(found, 1, 2), page(found, 2, 2));\n",
  "note": "Search and pagination are just array functions: filter the full list, then slice out one page."},
 "beginner": [
  "**Search** keeps items whose text includes the query, usually ignoring case and surrounding spaces.",
  "**Filters** keep items matching chosen options (category, price range). **Sorting** orders the result.",
  "**Pagination** shows one slice at a time: page `n` of size `s` is `list.slice((n - 1) * s, n * s)`. The number of pages is `Math.ceil(total / s)`.",
  "Keep the query, filters, sort and page number in **state**, and compute the visible items from the full list every time."
 ],
 "professional": [
  "Apply steps in a fixed order: search → filter → sort → paginate. Always reset to page 1 when the query or filters change, or people land on an empty page.",
  "Clamp the page number between 1 and the page count, and handle zero results with a helpful empty state.",
  "Sort a copy (`[...list].sort(...)` or `toSorted`) so the source data is never reordered, and use `localeCompare` for text.",
  "Announce result counts in a live region (\"12 results\"), mark the current page with `aria-current=\"page\"`, and keep state in the URL (`?q=lamp&page=2`) so results can be shared and survive reloads."
 ],
 "definitions": [
  {"term": "Search", "definition": "Keeping only items whose text matches a query."},
  {"term": "Filter", "definition": "Keeping only items that match chosen criteria, such as a category."},
  {"term": "Pagination", "definition": "Splitting a long list into pages and showing one page at a time."},
  {"term": "Page count", "definition": "The number of pages, Math.ceil(total / pageSize)."},
  {"term": "aria-current", "definition": "An attribute marking the current item in a set, such as the current page link."}
 ],
 "visual": {"object": "object-051", "title": "Search and filter interface", "caption": "Type a query, pick filters and change pages on a sample catalogue, and see each step of the pipeline: all, searched, filtered, sorted, paged."},
 "examples": [
  DEX("pipeline", "The search → filter → sort → page pipeline", "Each step is a small pure function; together they compute the view.", """
    <p>Pipeline</p>
   """, """
    const products = [
      { name: "Desk lamp", cat: "lighting", price: 35 },
      { name: "Floor lamp", cat: "lighting", price: 80 },
      { name: "Oak desk", cat: "furniture", price: 220 },
      { name: "Lamp shade", cat: "lighting", price: 15 },
      { name: "Desk mat", cat: "office", price: 20 }
    ];
    const bySearch = (list, q) => list.filter((p) => p.name.toLowerCase().includes(q.trim().toLowerCase()));
    const byCat = (list, cat) => (cat === "all" ? list : list.filter((p) => p.cat === cat));
    const byPrice = (list) => [...list].sort((a, b) => a.price - b.price);
    const paginate = (list, page, size) => list.slice((page - 1) * size, page * size);
    const state = { q: "lamp", cat: "lighting", page: 1, size: 2 };
    const results = byPrice(byCat(bySearch(products, state.q), state.cat));
    console.log(results.length, Math.ceil(results.length / state.size));
    console.log(paginate(results, state.page, state.size).map((p) => p.name).join(", "));
   """, ["3 2", "Lamp shade, Desk lamp"], ["Paginating before filtering, so page 1 shows only the matches that happened to be in the first slice."], "Add a maximum price filter.", ["filter", "sort", "slice"], "search and pagination", "online store", difficulty="intermediate"),
  DEX("live-search", "Rendering live search results", "State holds the query; render shows the matches and a count.", """
    <label for="q">Search</label> <input id="q">
    <p id="count" role="status"></p>
    <ul id="results"></ul>
   """, """
    const cities = ["Toronto", "Tokyo", "Lima", "Tallinn", "Oslo"];
    const state = { q: "" };
    function render() {
      const q = state.q.trim().toLowerCase();
      const matches = cities.filter((c) => c.toLowerCase().includes(q));
      document.querySelector("#count").textContent = matches.length ? matches.length + " results" : "No results";
      document.querySelector("#results").replaceChildren(...matches.map((c) => Object.assign(document.createElement("li"), { textContent: c })));
    }
    const input = document.querySelector("#q");
    input.addEventListener("input", () => { state.q = input.value; render(); });
    render();
    for (const text of ["to", "xyz"]) {
      input.value = text;
      input.dispatchEvent(new Event("input"));
      console.log(document.querySelector("#count").textContent, document.querySelector("#results").textContent);
    }
   """, ["2 results TorontoTokyo", "No results "], ["Showing an empty list with no message when nothing matches."], "Highlight the matching part of each city name with a mark element.", ["live search", "empty states"], "search and pagination", "travel site", difficulty="intermediate", api="HTMLElement input event"),
  DEX("pager", "A pager component", "Previous/Next buttons and page numbers, with the current page marked.", """
    <nav id="pager" aria-label="Pagination"></nav>
   """, """
    function Pager({ page, pages, onChange }) {
      const nav = document.createElement("div");
      const button = (label, target, disabled) => {
        const b = document.createElement("button");
        b.type = "button";
        b.textContent = label;
        b.disabled = disabled;
        if (label === String(page)) b.setAttribute("aria-current", "page");
        b.addEventListener("click", () => onChange(target));
        return b;
      };
      nav.append(button("Prev", page - 1, page === 1));
      for (let p = 1; p <= pages; p++) nav.append(button(String(p), p, false));
      nav.append(button("Next", page + 1, page === pages));
      return nav;
    }
    let page = 1;
    function render() {
      document.querySelector("#pager").replaceChildren(Pager({ page, pages: 3, onChange: (p) => { page = p; render(); } }));
    }
    render();
    const next = () => [...document.querySelectorAll("#pager button")].find((b) => b.textContent === "Next");
    next().click();
    next().click();
    console.log(page, next().disabled, document.querySelector('[aria-current="page"]').textContent);
   """, ["3 true 3"], ["Letting Next go past the last page and rendering an empty list."], "Show at most five page numbers with ellipses.", ["pagination", "aria-current"], "search and pagination", "search results", difficulty="advanced", api="aria-current"),
  DEX("reset-page", "Reset to page 1 when filters change", "Changing the query keeps the page valid.", """
    <p>Page reset</p>
   """, """
    const items = Array.from({ length: 23 }, (_, i) => "Item " + (i + 1));
    const state = { q: "", page: 3, size: 10 };
    const visible = (s) => {
      const found = items.filter((x) => x.includes(s.q));
      const pages = Math.max(1, Math.ceil(found.length / s.size));
      const page = Math.min(s.page, pages);
      return { found: found.length, pages, page, shown: found.slice((page - 1) * s.size, page * s.size) };
    };
    console.log(JSON.stringify(visible(state)).length > 0, visible(state).shown.length);
    const setQuery = (q) => { state.q = q; state.page = 1; };
    setQuery("2");
    const v = visible(state);
    console.log(v.found, v.pages, v.page, v.shown.slice(0, 3).join(", "));
   """, ["true 3", "6 1 1 Item 2, Item 12, Item 20"], ["Keeping page 3 after a search that only has one page of results."], "Also clamp the page when items are deleted.", ["state rules", "clamping"], "search and pagination", "admin table", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "off-by-one-page", "title": "Page 1 skips the first items", "objective": "Compute slice bounds correctly.", "env": "dom",
   "html": """
    <p>Pages</p>
   """,
   "starter": """
    const items = ["a", "b", "c", "d", "e"];
    function getPage(list, page, size) {
      return list.slice(page * size, page * size + size);
    }
    console.log(getPage(items, 1, 2).join(","));
   """,
   "prediction": {"question": "What does the starter print for page 1?", "options": ["a,b", "c,d", "b,c", "e"], "answer": 1, "explanation": "Pages are numbered from 1, but the code treats page 1 as the second slice: indexes 2 and 3."},
   "instructions": ["Predict, then run.", "Fix `getPage` so page 1 is the first page.", "Press **Run Tests**."],
   "sampleInput": "page 1, size 2", "expectedOutput": "a,b",
   "hints": ["Page 1 should start at index 0.", "start = (page - 1) * size", "list.slice((page - 1) * size, page * size)"],
   "solution": """
    const items = ["a", "b", "c", "d", "e"];
    function getPage(list, page, size) {
      return list.slice((page - 1) * size, page * size);
    }
    console.log(getPage(items, 1, 2).join(","));
   """,
   "tests": [{"name": "Prints a,b", "kind": "output", "expect": ["a,b"]}, {"name": "Last page is partial", "kind": "value", "expr": "getPage(items, 3, 2)", "expect": ["e"]}]},
  {"type": "B", "slug": "filter-sort", "title": "Filter and sort books", "objective": "Combine search, filter and sort without mutating.", "env": "dom",
   "html": """
    <p>Books</p>
   """,
   "starter": """
    const books = [
      { title: "Dune", year: 1965, genre: "sci-fi" },
      { title: "Emma", year: 1815, genre: "classic" },
      { title: "Neuromancer", year: 1984, genre: "sci-fi" },
      { title: "Dracula", year: 1897, genre: "classic" }
    ];
    function query(list, { q = "", genre = "all", sort = "title" }) {
      // TODO: search titles (case-insensitive), filter by genre unless "all",
      // sort by "title" (A-Z) or "year" (oldest first) on a copy
    }
    console.log(query(books, { genre: "sci-fi", sort: "year" }).map((b) => b.title).join(", "));
    console.log(query(books, { q: "d" }).map((b) => b.title).join(", "));
   """,
   "instructions": ["Complete `query(list, options)`.", "Search titles ignoring case, filter by genre unless `all`, then sort a copy by title (A–Z) or year (oldest first).", "Press **Run Tests**."],
   "sampleInput": "two queries", "expectedOutput": "Dune, Neuromancer\nDracula, Dune",
   "hints": ["list.filter((b) => b.title.toLowerCase().includes(q.toLowerCase()))", "genre === \"all\" || b.genre === genre", "[...result].sort((a, b) => sort === \"year\" ? a.year - b.year : a.title.localeCompare(b.title))"],
   "solution": """
    const books = [
      { title: "Dune", year: 1965, genre: "sci-fi" },
      { title: "Emma", year: 1815, genre: "classic" },
      { title: "Neuromancer", year: 1984, genre: "sci-fi" },
      { title: "Dracula", year: 1897, genre: "classic" }
    ];
    function query(list, { q = "", genre = "all", sort = "title" }) {
      const needle = q.trim().toLowerCase();
      const found = list.filter((b) => b.title.toLowerCase().includes(needle) && (genre === "all" || b.genre === genre));
      return [...found].sort((a, b) => (sort === "year" ? a.year - b.year : a.title.localeCompare(b.title)));
    }
    console.log(query(books, { genre: "sci-fi", sort: "year" }).map((b) => b.title).join(", "));
    console.log(query(books, { q: "d" }).map((b) => b.title).join(", "));
   """,
   "tests": [{"name": "Prints both queries", "kind": "output", "expect": ["Dune, Neuromancer", "Dracula, Dune"]}, {"name": "Does not reorder the source", "kind": "value", "expr": "(query(books, { sort: \"year\" }), books[0].title)", "expect": "Dune"}, {"name": "No matches gives []", "kind": "value", "expr": "query(books, { q: \"zzz\" })", "expect": []}]},
  {"type": "C", "slug": "paged-table", "title": "A searchable, paged list", "objective": "Build state, a pipeline and a render with counts.", "env": "dom",
   "html": """
    <input id="q" aria-label="Search">
    <p id="status" role="status"></p>
    <ul id="list"></ul>
    <button id="prev" type="button">Prev</button>
    <button id="next" type="button">Next</button>
   """,
   "starter": """
    const names = ["Ada", "Alan", "Grace", "Linus", "Margaret", "Barbara", "Ken", "Dennis", "Anita", "Radia"];
    // state = { q: "", page: 1 }, page size 3.
    // render(): search names (case-insensitive), clamp page, show the page in
    //   #list, #status "Page P of N (T results)", disable Prev/Next at the ends.
    // Typing in #q sets q and resets page to 1. Prev/Next change page.
    // Click Next twice, then type "a" and click Next once; log #status.
   """,
   "instructions": ["Implement the state, `render()`, and the three listeners described in the starter (page size 3).", "When there are no results, show `Page 1 of 1 (0 results)`.", "Click Next twice, type `a` (dispatch input), click Next once, log `#status` text, then press **Run Tests**."],
   "sampleInput": "Next, Next, type a, Next", "expectedOutput": "Page 2 of 3 (7 results)",
   "hints": ["const found = names.filter((n) => n.toLowerCase().includes(state.q.trim().toLowerCase()));", "const pages = Math.max(1, Math.ceil(found.length / 3)); state.page = Math.min(Math.max(1, state.page), pages);", "prev.disabled = state.page === 1; next.disabled = state.page === pages;"],
   "solution": """
    const names = ["Ada", "Alan", "Grace", "Linus", "Margaret", "Barbara", "Ken", "Dennis", "Anita", "Radia"];
    const SIZE = 3;
    const state = { q: "", page: 1 };
    const $ = (s) => document.querySelector(s);
    function render() {
      const q = state.q.trim().toLowerCase();
      const found = names.filter((n) => n.toLowerCase().includes(q));
      const pages = Math.max(1, Math.ceil(found.length / SIZE));
      state.page = Math.min(Math.max(1, state.page), pages);
      const shown = found.slice((state.page - 1) * SIZE, state.page * SIZE);
      $("#list").replaceChildren(...shown.map((n) => Object.assign(document.createElement("li"), { textContent: n })));
      $("#status").textContent = `Page ${state.page} of ${pages} (${found.length} results)`;
      $("#prev").disabled = state.page === 1;
      $("#next").disabled = state.page === pages;
    }
    $("#q").addEventListener("input", () => { state.q = $("#q").value; state.page = 1; render(); });
    $("#prev").addEventListener("click", () => { state.page--; render(); });
    $("#next").addEventListener("click", () => { state.page++; render(); });
    render();
    $("#next").click();
    $("#next").click();
    $("#q").value = "a";
    $("#q").dispatchEvent(new Event("input"));
    $("#next").click();
    console.log($("#status").textContent);
   """,
   "tests": [{"name": "Prints the status", "kind": "output", "expect": ["Page 2 of 3 (7 results)"]}, {"name": "No results", "kind": "value", "expr": "(document.querySelector(\"#q\").value = \"zz\", document.querySelector(\"#q\").dispatchEvent(new Event(\"input\")), [document.querySelector(\"#status\").textContent, document.querySelector(\"#next\").disabled])", "expect": ["Page 1 of 1 (0 results)", True]}]}
 ],
 "prediction": {"code": "const n = 23, size = 10;\nconsole.log(Math.ceil(n / size), Math.floor(n / size), n % size);\n", "question": "What is printed?", "options": ["3 2 3", "2 2 3", "3 3 3", "2 3 2"], "answer": 0, "explanation": "23 items need 3 pages of 10; 2 pages are full and the last page has 3 items."},
 "debugging": "debug-074",
 "scenario": {"title": "Catalogue search that can be shared", "text": "An online store keeps the search box, category filter and page number in the URL (?q=lamp&cat=lighting&page=2). Reloading or sharing the link shows exactly the same results, because the page rebuilds its state from the URL and runs the same search, filter and pagination functions.", "code": "const params = new URLSearchParams(\"q=lamp&cat=lighting&page=2\");\nconsole.log(params.get(\"q\"), params.get(\"cat\"), Number(params.get(\"page\")));\n"},
 "quiz": [
  Q("q-074-1", "Concept", "Which expression gives page n (from 1) of size s?", ["list.slice(n * s, n * s + s)", "list.slice((n - 1) * s, n * s)", "list.slice(n, s)", "list.splice((n - 1) * s, s)"], 1, ["Off by one page.", "Correct.", "Not pages.", "splice changes the list."]),
  Q("q-074-2", "Predict the output", "How many pages do 21 items need at 5 per page?", ["4", "5", "4.2", "6"], 1, ["One item would be missing.", "Correct: Math.ceil(21 / 5).", "Pages are whole.", "Too many."]),
  Q("q-074-3", "Concept", "What should happen to the page number when the search query changes?", ["Stay the same", "Reset to 1", "Go to the last page", "Become 0"], 1, ["May show an empty page.", "Correct.", "Confusing.", "Pages start at 1."]),
  Q("q-074-4", "Identify the bug", "Why is the original product list reordered after sorting results?", ["sort sorts the array in place", "filter reorders", "slice changes the original", "map sorts"], 0, ["Correct: sort a copy.", "It does not.", "It does not.", "It does not."], "const results = products.sort((a, b) => a.price - b.price);"),
  Q("q-074-5", "Concept", "In what order should the steps run?", ["page → sort → filter → search", "search → filter → sort → page", "sort → page → search", "Any order"], 1, ["Paging first loses results.", "Correct.", "Pages before searching.", "Order matters."]),
  Q("q-074-6", "Compare two solutions", "How should the result count be shown?", ["Only in the page title", "In a status live region near the results", "In the console", "Not at all"], 1, ["Easy to miss.", "Correct: announced and visible.", "Not for users.", "People need feedback."])
 ],
 "summary": ["Search, filter, sort and paginate with small pure functions.", "Run them in order: search → filter → sort → page.", "Reset to page 1 when the query changes and clamp the page.", "Show counts and empty states, and mark the current page accessibly."],
 "relatedProject": "project-09", "next": "lesson-075",
 "prompts": PR("filtering, searching and pagination", "Explain a search, filter, sort and pagination pipeline with a product list.", "Give me six pipeline questions with lists, queries and page sizes, and ask what is shown.", "After searching, my list is empty although there are matches.", "Create three exercises that build search, filters and pagination with exact expected output.", "Review my list code for in-place sorting, missing page resets and empty states.")
}
D74 = {"id": "debug-074", "slug": "empty-page-after-search", "lesson": "lesson-074", "level": 3, "category": "Pagination state", "title": "Search shows \"no results\" although there are matches", "env": "dom",
 "html": """
  <input id="q">
  <ul id="list"></ul>
  <p id="status"></p>
 """,
 "problem": "On page 3 of all products, searching for \"lamp\" shows an empty list, although two lamps exist.",
 "reproduce": ["Press **Run Code**.", "Log state.page after the search.", "Ask which page of the search results is being shown."],
 "expected": "2 shown", "actual": "0 shown",
 "broken": """
  const products = ["Desk lamp", "Mug", "Chair", "Floor lamp", "Rug", "Vase", "Clock"];
  const state = { q: "", page: 3, size: 3 };
  function render() {
    const found = products.filter((p) => p.toLowerCase().includes(state.q.toLowerCase()));
    const shown = found.slice((state.page - 1) * state.size, state.page * state.size);
    document.getElementById("list").replaceChildren(...shown.map((p) => Object.assign(document.createElement("li"), { textContent: p })));
    document.getElementById("status").textContent = shown.length + " shown";
  }
  const q = document.getElementById("q");
  q.addEventListener("input", () => {
    state.q = q.value;
    render();
  });
  q.value = "lamp";
  q.dispatchEvent(new Event("input"));
  console.log(document.getElementById("status").textContent);
 """,
 "fixed": """
  const products = ["Desk lamp", "Mug", "Chair", "Floor lamp", "Rug", "Vase", "Clock"];
  const state = { q: "", page: 3, size: 3 };
  function render() {
    const found = products.filter((p) => p.toLowerCase().includes(state.q.toLowerCase()));
    const pages = Math.max(1, Math.ceil(found.length / state.size));
    state.page = Math.min(state.page, pages);
    const shown = found.slice((state.page - 1) * state.size, state.page * state.size);
    document.getElementById("list").replaceChildren(...shown.map((p) => Object.assign(document.createElement("li"), { textContent: p })));
    document.getElementById("status").textContent = shown.length + " shown";
  }
  const q = document.getElementById("q");
  q.addEventListener("input", () => {
    state.q = q.value;
    state.page = 1;
    render();
  });
  q.value = "lamp";
  q.dispatchEvent(new Event("input"));
  console.log(document.getElementById("status").textContent);
 """,
 "hints": ["Which page is shown after the search?", "The search results fit on one page, but state.page is still 3.", "Reset the page to 1 when the query changes, and clamp it in render."],
 "tests": [{"name": "Prints 2 shown", "kind": "output", "expect": ["2 shown"]}, {"name": "Page is valid", "kind": "value", "expr": "state.page", "expect": 1}],
 "rootCause": "Changing the query did not reset the page number, so the app showed page 3 of a one-page result set.",
 "prevention": ["Reset to page 1 whenever the query or filters change.", "Clamp the page to the available range in render.", "Test searches from later pages."]}

# ------------------------------------------------------------------ Lesson 75
L75 = {
 "number": 75,
 "openingQuestion": "Your browser app works today. Will you, or a teammate, still understand and safely change it in six months?",
 "objective": "Organise a complete browser application with configuration, a store, pure logic, components, persistence and error handling, and apply a maintainability checklist.",
 "prerequisites": ["lesson-074", "lesson-071", "lesson-072", "lesson-073"], "estimatedMinutes": 55, "skills": ["architecture", "maintainable-apps"],
 "starter": {"code": "const App = {\n  config: { storageKey: \"notes:v1\", pageSize: 5 },\n  logic: { count: (notes) => notes.length },\n  start(root) {\n    root.textContent = \"Notes app ready (\" + this.logic.count([]) + \" notes)\";\n  }\n};\nApp.start(document.querySelector(\"#app\"));\nconsole.log(document.querySelector(\"#app\").textContent);\n",
  "html": "<div id=\"app\"></div>\n",
  "note": "A maintainable app has a clear shape: configuration in one place, logic separate from views, and a single start-up function."},
 "beginner": [
  "Maintainable code is code that is easy to **read**, **change** and **check**. It matters more than clever code, because most time is spent changing existing programs.",
  "Give the app a clear structure: **config** (constants), **state/store**, **logic** (pure rules), **components** (views), **persistence** (storage) and a **start** function that wires them together.",
  "Use descriptive names, small functions with one job, and no \"magic numbers\": put values like the page size or storage key in config.",
  "Handle failure: storage may be unavailable, saved data may be invalid, and user input may be odd. The app should keep working and tell the person what happened."
 ],
 "professional": [
  "Make dependencies explicit: pass the store, storage and root element into the parts that need them. That keeps modules testable with fakes (a memory storage object, a detached element).",
  "Version persisted data and migrate it on load. Validate everything that crosses a boundary: storage, URL parameters, network responses and form input.",
  "Write quick checks for the logic layer now, and a real test runner later (Level 5 covers automated testing). Keep a short README describing structure, commands and decisions.",
  "Consistency beats preference: one way to render, one way to name events, one place for configuration. Linters and formatters enforce this automatically in a team."
 ],
 "definitions": [
  {"term": "Maintainability", "definition": "How easily code can be understood, changed and verified over time."},
  {"term": "Configuration", "definition": "Named constants and settings kept in one place instead of scattered literal values."},
  {"term": "Dependency injection", "definition": "Passing the things a function or module needs as parameters instead of reaching for globals."},
  {"term": "Data migration", "definition": "Converting saved data from an older format to the current one when it is loaded."},
  {"term": "Magic number", "definition": "An unexplained literal value in code whose meaning is not obvious from its context."}
 ],
 "visual": {"object": "object-055", "title": "Responsive application preview", "caption": "Run a small complete app at phone, tablet and desktop widths and inspect its layers: config, store, logic, components and storage."},
 "examples": [
  DEX("structure", "The shape of a small app", "Each part has one job; start wires them together.", """
    <div id="app"></div>
   """, """
    const config = { storageKey: "tasks:v1" };
    const logic = {
      add: (tasks, title) => [...tasks, { id: tasks.length + 1, title, done: false }],
      remaining: (tasks) => tasks.filter((t) => !t.done).length
    };
    function createStorage(store, key) {
      return {
        load() { try { return JSON.parse(store.getItem(key)) ?? []; } catch { return []; } },
        save(value) { try { store.setItem(key, JSON.stringify(value)); } catch {} }
      };
    }
    function TaskSummary(tasks) {
      return Object.assign(document.createElement("p"), { textContent: logic.remaining(tasks) + " remaining" });
    }
    function start(root, storage) {
      let tasks = storage.load();
      tasks = logic.add(tasks, "Write README");
      storage.save(tasks);
      root.replaceChildren(TaskSummary(tasks));
    }
    start(document.querySelector("#app"), createStorage(localStorage, config.storageKey));
    console.log(document.querySelector("#app").textContent, localStorage.getItem(config.storageKey));
   """, ["1 remaining [{\"id\":1,\"title\":\"Write README\",\"done\":false}]"], ["Reaching for localStorage directly inside every function, which makes testing and changing storage hard."], "Pass a fake storage object into start and check what it saved.", ["structure", "dependency injection"], "maintainable apps", "task manager", difficulty="intermediate"),
  DEX("fake-deps", "Testing with fake dependencies", "Because storage is passed in, a memory fake can stand in for it.", """
    <div id="app"></div>
   """, """
    function createCounterApp(root, storage) {
      let n = Number(storage.getItem("n") ?? 0);
      const render = () => { root.textContent = "Count: " + n; };
      return {
        inc() { n++; storage.setItem("n", String(n)); render(); },
        render
      };
    }
    const memory = new Map();
    const fakeStorage = { getItem: (k) => memory.get(k) ?? null, setItem: (k, v) => memory.set(k, v) };
    const root = document.createElement("div");
    const app = createCounterApp(root, fakeStorage);
    app.render();
    app.inc();
    app.inc();
    console.log(root.textContent, memory.get("n"), localStorage.length);
   """, ["Count: 2 2 0"], ["Hard-coding document.querySelector and localStorage inside the app, so the only way to test it is a real page."], "Create two independent apps with two fake storages.", ["fakes", "testability"], "maintainable apps", "counter widget", difficulty="advanced"),
  DEX("migration", "Versioned data and migration", "Old saved data is upgraded on load instead of breaking the app.", """
    <p>Migration</p>
   """, """
    const CURRENT = 2;
    function migrate(data) {
      if (Array.isArray(data)) data = { version: 1, notes: data };
      if (data.version === 1) data = { version: 2, notes: data.notes.map((text) => ({ text, pinned: false })) };
      return data.version === CURRENT ? data : { version: CURRENT, notes: [] };
    }
    function load(key) {
      try { return migrate(JSON.parse(localStorage.getItem(key)) ?? { version: CURRENT, notes: [] }); }
      catch { return { version: CURRENT, notes: [] }; }
    }
    localStorage.setItem("notes", JSON.stringify(["Buy milk", "Call Li"]));
    console.log(JSON.stringify(load("notes")));
    localStorage.setItem("notes", "{broken");
    console.log(JSON.stringify(load("notes")));
   """, ["{\"version\":2,\"notes\":[{\"text\":\"Buy milk\",\"pinned\":false},{\"text\":\"Call Li\",\"pinned\":false}]}", "{\"version\":2,\"notes\":[]}"], ["Changing the saved format in a new release without handling data saved by the old one."], "Add version 3, which adds a createdAt field.", ["migrations", "versioning"], "maintainable apps", "notes app", difficulty="advanced"),
  DEX("errors", "Failing gracefully", "One error boundary keeps the app usable and tells the person what happened.", """
    <div id="app"></div>
    <p id="error" role="alert"></p>
   """, """
    function safely(fn, onError) {
      return (...args) => {
        try {
          return fn(...args);
        } catch (error) {
          onError(error);
        }
      };
    }
    const showError = (error) => {
      document.querySelector("#error").textContent = "Something went wrong: " + error.message;
      console.log("logged:", error.name);
    };
    const renderPrice = safely((product) => {
      document.querySelector("#app").textContent = product.name + ": $" + product.price.toFixed(2);
    }, showError);
    renderPrice({ name: "Lamp", price: 30 });
    renderPrice({ name: "Mystery" });
    console.log(document.querySelector("#app").textContent, "|", document.querySelector("#error").textContent);
   """, ["logged: TypeError", "Lamp: $30.00 | Something went wrong: Cannot read properties of undefined (reading 'toFixed')"], ["Letting one bad record throw and leave the whole page blank."], "Validate the product before rendering instead of relying on the catch.", ["error handling", "resilience"], "maintainable apps", "product page", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "magic-numbers", "title": "Name the magic numbers", "objective": "Move literals into configuration.", "env": "dom",
   "html": """
    <p id="out"></p>
   """,
   "starter": """
    function shippingCost(subtotal) {
      return subtotal >= 75 ? 0 : 9.5;
    }
    console.log(shippingCost(80), shippingCost(20));
    console.log(typeof CONFIG === "object" ? CONFIG.freeShippingFrom : "no config");
   """,
   "prediction": {"question": "What does the second line print?", "options": ["75", "no config", "undefined", "It throws"], "answer": 1, "explanation": "There is no CONFIG yet; typeof on an undeclared name gives \"undefined\"."},
   "instructions": ["Predict, then run.", "Create `const CONFIG = { freeShippingFrom: 75, shippingFee: 9.5 }` and use it inside `shippingCost`.", "Press **Run Tests**."],
   "sampleInput": "80 and 20", "expectedOutput": "0 9.5\n75",
   "hints": ["Declare CONFIG before it is used.", "subtotal >= CONFIG.freeShippingFrom", "return ... ? 0 : CONFIG.shippingFee;"],
   "solution": """
    const CONFIG = { freeShippingFrom: 75, shippingFee: 9.5 };
    function shippingCost(subtotal) {
      return subtotal >= CONFIG.freeShippingFrom ? 0 : CONFIG.shippingFee;
    }
    console.log(shippingCost(80), shippingCost(20));
    console.log(typeof CONFIG === "object" ? CONFIG.freeShippingFrom : "no config");
   """,
   "tests": [{"name": "Prints the costs and config", "kind": "output", "expect": ["0 9.5", "75"]}, {"name": "Uses CONFIG", "kind": "value", "expr": "(CONFIG.freeShippingFrom = 100, shippingCost(80))", "expect": 9.5}]},
  {"type": "B", "slug": "inject-storage", "title": "Inject the storage", "objective": "Pass a dependency instead of using a global.", "env": "dom",
   "html": """
    <p>Recent searches</p>
   """,
   "starter": """
    function createRecent(storage, key, max) {
      // TODO: return { add(term), list() } using only the storage passed in.
      // list() returns the saved array (newest first) or [].
      // add(term) puts term first, removes duplicates and keeps at most max.
    }
    const memory = {};
    const fake = { getItem: (k) => memory[k] ?? null, setItem: (k, v) => { memory[k] = v; } };
    const recent = createRecent(fake, "recent", 3);
    for (const t of ["lamp", "mug", "lamp", "desk", "rug"]) recent.add(t);
    console.log(recent.list().join(", "), memory.recent);
   """,
   "instructions": ["Complete `createRecent(storage, key, max)` using only the `storage` argument and JSON.", "`add(term)` moves the term to the front without duplicates and keeps at most `max` items.", "Press **Run Tests**."],
   "sampleInput": "lamp, mug, lamp, desk, rug", "expectedOutput": "rug, desk, lamp [\"rug\",\"desk\",\"lamp\"]",
   "hints": ["list: try { return JSON.parse(storage.getItem(key)) ?? []; } catch { return []; }", "const next = [term, ...list().filter((t) => t !== term)].slice(0, max);", "storage.setItem(key, JSON.stringify(next));"],
   "solution": """
    function createRecent(storage, key, max) {
      const list = () => {
        try { return JSON.parse(storage.getItem(key)) ?? []; } catch { return []; }
      };
      return {
        list,
        add(term) {
          const next = [term, ...list().filter((t) => t !== term)].slice(0, max);
          storage.setItem(key, JSON.stringify(next));
        }
      };
    }
    const memory = {};
    const fake = { getItem: (k) => memory[k] ?? null, setItem: (k, v) => { memory[k] = v; } };
    const recent = createRecent(fake, "recent", 3);
    for (const t of ["lamp", "mug", "lamp", "desk", "rug"]) recent.add(t);
    console.log(recent.list().join(", "), memory.recent);
   """,
   "tests": [{"name": "Prints the recent list", "kind": "output", "expect": ["rug, desk, lamp [\"rug\",\"desk\",\"lamp\"]"]}, {"name": "Does not touch localStorage", "kind": "value", "expr": "localStorage.length", "expect": 0}, {"name": "Bad stored data gives []", "kind": "value", "expr": "createRecent({ getItem: () => \"{bad\", setItem() {} }, \"k\", 3).list()", "expect": []}]},
  {"type": "C", "slug": "mini-app", "title": "A complete mini app", "objective": "Assemble config, logic, store, components and persistence.", "env": "dom",
   "html": """
    <div id="app"></div>
   """,
   "starter": """
    // Build startApp(root, storage):
    //  config: key "habits:v1"
    //  logic:  toggle(habits, id) -> new array with done flipped;
    //          progress(habits) -> "2/3 done"
    //  persistence: load (JSON, [] on error) and save via the storage passed in
    //  view: a ul of buttons (one per habit, text "✓ Name" or "○ Name",
    //        aria-pressed) and a p with progress; one delegated click listener
    //  start: if nothing is saved, use [{id:1,name:"Walk"},{id:2,name:"Read"},
    //        {id:3,name:"Water"}] all not done.
    // Run with localStorage, click Walk and Water, log the p text and the
    // saved JSON's length (number of habits).
   """,
   "instructions": ["Write `startApp(root, storage)` following the structure in the starter.", "All rules are pure functions; the view only renders and forwards clicks; state is saved after every change.", "Start it on `#app` with `localStorage`, click Walk and Water, then log the progress text and the number of saved habits. Press **Run Tests**."],
   "sampleInput": "click Walk and Water", "expectedOutput": "2/3 done 3",
   "hints": ["const toggle = (habits, id) => habits.map((h) => (h.id === id ? { ...h, done: !h.done } : h));", "button.dataset.id = h.id; later Number(button.dataset.id)", "root.replaceChildren(ul, p) in render; delegate clicks on root."],
   "solution": """
    function startApp(root, storage) {
      const config = { key: "habits:v1" };
      const defaults = [{ id: 1, name: "Walk", done: false }, { id: 2, name: "Read", done: false }, { id: 3, name: "Water", done: false }];
      const logic = {
        toggle: (habits, id) => habits.map((h) => (h.id === id ? { ...h, done: !h.done } : h)),
        progress: (habits) => habits.filter((h) => h.done).length + "/" + habits.length + " done"
      };
      const persistence = {
        load() { try { return JSON.parse(storage.getItem(config.key)) ?? defaults; } catch { return defaults; } },
        save(habits) { try { storage.setItem(config.key, JSON.stringify(habits)); } catch {} }
      };
      let habits = persistence.load();
      function render() {
        const ul = document.createElement("ul");
        ul.append(...habits.map((h) => {
          const li = document.createElement("li");
          const b = document.createElement("button");
          b.type = "button";
          b.dataset.id = h.id;
          b.textContent = (h.done ? "✓ " : "○ ") + h.name;
          b.setAttribute("aria-pressed", String(h.done));
          li.append(b);
          return li;
        }));
        const p = document.createElement("p");
        p.textContent = logic.progress(habits);
        root.replaceChildren(ul, p);
      }
      root.addEventListener("click", (event) => {
        const b = event.target.closest("button[data-id]");
        if (!b) return;
        habits = logic.toggle(habits, Number(b.dataset.id));
        persistence.save(habits);
        render();
      });
      render();
    }
    const root = document.querySelector("#app");
    startApp(root, localStorage);
    const click = (name) => [...root.querySelectorAll("button")].find((b) => b.textContent.endsWith(name)).click();
    click("Walk");
    click("Water");
    console.log(root.querySelector("p").textContent, JSON.parse(localStorage.getItem("habits:v1")).length);
   """,
   "tests": [{"name": "Prints 2/3 done 3", "kind": "output", "expect": ["2/3 done 3"]}, {"name": "Buttons show state", "kind": "value", "expr": "[...document.querySelectorAll(\"#app button\")].map((b) => b.getAttribute(\"aria-pressed\"))", "expect": ["true", "false", "true"]}, {"name": "Works with a fake storage", "kind": "value", "expr": "(() => { const m = {}; const r = document.createElement(\"div\"); startApp(r, { getItem: (k) => m[k] ?? null, setItem: (k, v) => { m[k] = v; } }); r.querySelector(\"button\").click(); return [r.querySelector(\"p\").textContent, Object.keys(m)]; })()", "expect": ["1/3 done", ["habits:v1"]]}]}
 ],
 "prediction": {"code": "const config = Object.freeze({ pageSize: 10 });\ntry {\n  config.pageSize = 50;\n} catch (e) {\n  console.log(e.name);\n}\nconsole.log(config.pageSize);\n", "question": "What is printed (the code runs in strict mode)?", "options": ["50", "TypeError, then 10", "10 only", "undefined"], "answer": 1, "explanation": "In strict mode, assigning to a frozen object's property throws a TypeError, and the value stays 10."},
 "debugging": "debug-075",
 "scenario": {"title": "Handing over a project", "text": "A developer leaves a team. Because the app has a README, a config file, pure logic with checks, components that receive their dependencies, and versioned storage with migrations, the next developer ships a new feature in their first week instead of rewriting the app.", "code": "const checklist = [\"README\", \"config\", \"pure logic + checks\", \"components\", \"injected deps\", \"versioned storage\", \"error handling\"];\nconsole.log(checklist.map((c, i) => i + 1 + \". \" + c).join(\"\\n\"));\n"},
 "quiz": [
  Q("q-075-1", "Concept", "What does maintainability mean?", ["Code runs fast", "Code is easy to understand, change and verify over time", "Code is short", "Code uses many libraries"], 1, ["Not the definition.", "Correct.", "Short can be cryptic.", "Not related."]),
  Q("q-075-2", "Concept", "Why pass storage into a module instead of using localStorage directly?", ["localStorage is slow", "It allows fakes in tests and other storage later", "It is required", "It saves memory"], 1, ["Not the point.", "Correct.", "It is not required.", "No."]),
  Q("q-075-3", "Identify the bug", "Why does the app crash for people who used the old version?", ["Saved data is in an old format and is not migrated", "JSON.parse is broken", "The key is too long", "Storage is full"], 0, ["Correct: version and migrate.", "It works.", "Not a problem.", "Not indicated."], "const notes = JSON.parse(localStorage.getItem(\"notes\"));\nnotes.items.forEach(render); // old versions saved a plain array"),
  Q("q-075-4", "Concept", "What is a magic number?", ["A random number", "An unexplained literal value whose meaning is not obvious", "A constant in CONFIG", "A large number"], 1, ["Not about randomness.", "Correct.", "Named values are the fix.", "Not about size."]),
  Q("q-075-5", "Predict the output", "safely(fn, onError) wraps a function that throws TypeError. What happens when it is called?", ["The page crashes", "onError receives the error and the app keeps running", "Nothing is logged", "The error is rethrown"], 1, ["It is caught.", "Correct.", "onError can log it.", "Not in this wrapper."]),
  Q("q-075-6", "Compare two solutions", "Which is easier for a new teammate?", ["One 900-line script with globals", "Config, logic, components, persistence and a start function, with a README", "Many files with copied code", "Code with no comments or names"], 1, ["Hard to change safely.", "Correct.", "Duplication causes drift.", "Hard to read."])
 ],
 "summary": ["Structure apps into config, state, logic, components, persistence and start-up.", "Inject dependencies so parts can be tested and replaced.", "Version stored data and fail gracefully.", "Names, small functions and one consistent style make code easy to change."],
 "relatedProject": "project-09", "next": "lesson-076",
 "prompts": PR("maintainable browser applications", "Explain how to structure a small browser app into config, logic, components, persistence and start-up.", "Give me six code snippets and ask what makes each easy or hard to maintain.", "My app breaks for returning users after I changed the saved data format.", "Create three exercises that refactor a small app for maintainability.", "Review my browser app's structure and give me a prioritised maintainability checklist.")
}
D75 = {"id": "debug-075", "slug": "hidden-global-dependency", "lesson": "lesson-075", "level": 3, "category": "Dependencies", "title": "The second widget shows the first widget's data", "env": "dom",
 "html": """
  <div id="w1"></div>
  <div id="w2"></div>
 """,
 "problem": "Two favourite-list widgets should each save their own data. Adding to the second widget changes what the first one shows.",
 "reproduce": ["Press **Run Code**.", "Look at the storage keys that are written.", "Ask which key each widget uses."],
 "expected": "w1: Tea | w2: Mug", "actual": "w1: Tea, Mug | w2: Tea, Mug",
 "broken": """
  function createFavourites(root) {
    const load = () => JSON.parse(localStorage.getItem("favourites") ?? "[]");
    function render() { root.textContent = root.id + ": " + load().join(", "); }
    return {
      add(item) {
        localStorage.setItem("favourites", JSON.stringify([...load(), item]));
        render();
      },
      render
    };
  }
  const a = createFavourites(document.getElementById("w1"));
  const b = createFavourites(document.getElementById("w2"));
  a.add("Tea");
  b.add("Mug");
  a.render();
  console.log(document.getElementById("w1").textContent + " | " + document.getElementById("w2").textContent);
 """,
 "fixed": """
  function createFavourites(root, storage, key) {
    const load = () => JSON.parse(storage.getItem(key) ?? "[]");
    function render() { root.textContent = root.id + ": " + load().join(", "); }
    return {
      add(item) {
        storage.setItem(key, JSON.stringify([...load(), item]));
        render();
      },
      render
    };
  }
  const a = createFavourites(document.getElementById("w1"), localStorage, "fav:w1");
  const b = createFavourites(document.getElementById("w2"), localStorage, "fav:w2");
  a.add("Tea");
  b.add("Mug");
  a.render();
  console.log(document.getElementById("w1").textContent + " | " + document.getElementById("w2").textContent);
 """,
 "hints": ["Which storage key does each widget use?", "Both widgets hard-code the same global key.", "Pass the storage and a key into each widget."],
 "tests": [{"name": "Each widget keeps its own data", "kind": "output", "expect": ["w1: Tea | w2: Mug"]}],
 "rootCause": "The widget hid a dependency on a global storage key, so every instance read and wrote the same data.",
 "prevention": ["Pass storage and keys into components and modules.", "Avoid hidden globals inside reusable code.", "Test two instances side by side."]}

if __name__ == "__main__":
    for L in (L71, L72, L73, L74, L75): write_lesson(L)
    for D in (D71, D72, D73, D74, D75): write_debug(D)
    print("module 15 written")
