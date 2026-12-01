"""Module 14 · Application State and Persistence (Lessons 66–70)."""
from authoring import write_lesson, write_debug
from module_02 import Q
from lv2 import PR
from lv3 import DEX

# ------------------------------------------------------------------ Lesson 66
L66 = {
 "number": 66,
 "openingQuestion": "Where does your app keep the truth: in the page, or in your variables?",
 "objective": "Identify an application's state, keep it in one JavaScript object instead of scattered across the DOM, and change it through small, named update functions.",
 "prerequisites": ["lesson-065", "lesson-040"], "estimatedMinutes": 40, "skills": ["state", "app-state"],
 "starter": {"code": "const state = { items: [\"Milk\"], filter: \"all\" };\nfunction addItem(name) {\n  state.items = [...state.items, name];\n}\naddItem(\"Bread\");\nconsole.log(state.items.length, state.items.join(\", \"));\n",
  "note": "State is the data that decides what the app shows. Keeping it in one object, changed only by named functions, makes the app predictable."},
 "beginner": [
  "**State** is the data your app needs to remember right now: the items in a cart, which tab is open, what the person typed in the search box.",
  "If the truth lives only in the page (reading counts back from text, checking classes to see what is selected), it is easy for parts of the page to disagree.",
  "Instead, keep state in **one JavaScript object** (`const state = { ... }`) and treat the page as a picture of it.",
  "Change state only through small, named functions (`addItem`, `setFilter`). Then there is one place to look when something goes wrong."
 ],
 "professional": [
  "Separate **source state** (what you must store: the items) from **derived values** (what you can compute: the total, the visible items). Store the first, compute the second, so they cannot drift.",
  "Updating immutably (`state.items = [...state.items, x]`) makes changes easy to detect and to undo; mutating in place is fine for small apps if every change still goes through an update function.",
  "A tiny store pattern (`getState`, `update(fn)`, `subscribe(listener)`) notifies the UI after every change. Libraries such as Redux formalise this idea.",
  "UI-only state (is the menu open?) can stay inside a component; shared state (the signed-in user, the cart) belongs in the app's store."
 ],
 "definitions": [
  {"term": "Application state", "definition": "The data an app keeps in memory that decides what it shows and how it behaves."},
  {"term": "Source of truth", "definition": "The single place where a piece of data is stored and from which everything else is derived."},
  {"term": "Derived value", "definition": "A value computed from state, such as a total or a filtered list, rather than stored separately."},
  {"term": "Update function", "definition": "A named function that is the only way a particular part of the state changes."},
  {"term": "Store", "definition": "An object that holds state, applies updates and notifies subscribers about changes."}
 ],
 "visual": {"object": "object-045", "title": "Application state visualizer", "caption": "Dispatch actions on a small cart and watch the state object change step by step, with derived values recomputed beside it."},
 "examples": [
  DEX("dom-as-state", "The page is not the source of truth", "Reading numbers back from text is fragile; a variable is reliable.", """
    <p>Items: <span id="count">2</span></p>
   """, """
    const count = document.querySelector("#count");
    count.textContent = Number(count.textContent) + 1;
    count.textContent = "three";
    console.log(Number(count.textContent) + 1);
    const state = { count: 2 };
    state.count++;
    count.textContent = state.count;
    console.log(state.count + 1);
   """, ["NaN", "4"], ["Reading state back from text the user (or another script) can change."], "Store the items themselves and derive the count.", ["state", "source of truth"], "app state", "shopping list"),
  DEX("derived", "Store sources, derive the rest", "The total is computed from items, so it can never be out of date.", """
    <p id="total"></p>
   """, """
    const state = { items: [{ name: "Tea", price: 4 }, { name: "Mug", price: 12 }] };
    const total = (s) => s.items.reduce((sum, i) => sum + i.price, 0);
    console.log(total(state));
    state.items.push({ name: "Spoon", price: 3 });
    console.log(total(state));
    document.querySelector("#total").textContent = "$" + total(state);
    console.log(document.querySelector("#total").textContent);
   """, ["16", "19", "$19"], ["Keeping a separate total variable and forgetting to update it when items change."], "Add a derived itemCount.", ["derived values", "reduce"], "app state", "checkout", difficulty="intermediate"),
  DEX("update-functions", "Named update functions", "Every change goes through a function, so rules live in one place.", """
    <p>Cart</p>
   """, """
    const state = { cart: [] };
    function addToCart(id) {
      const line = state.cart.find((l) => l.id === id);
      if (line) line.qty++;
      else state.cart.push({ id, qty: 1 });
    }
    function removeFromCart(id) {
      state.cart = state.cart.filter((l) => l.id !== id);
    }
    addToCart("lamp"); addToCart("lamp"); addToCart("desk"); removeFromCart("desk");
    console.log(JSON.stringify(state.cart));
   """, ["[{\"id\":\"lamp\",\"qty\":2}]"], ["Pushing to state.cart from many places, each with slightly different rules."], "Add setQty(id, qty) that removes the line when qty is 0.", ["update functions", "encapsulation"], "app state", "shopping cart", difficulty="intermediate"),
  DEX("store", "A tiny store with subscribers", "Subscribers run after every update, which is how the UI stays in sync.", """
    <output id="out"></output>
   """, """
    function createStore(initial) {
      let state = initial;
      const listeners = [];
      return {
        get: () => state,
        update(fn) {
          state = fn(state);
          listeners.forEach((l) => l(state));
        },
        subscribe: (l) => listeners.push(l)
      };
    }
    const store = createStore({ likes: 0 });
    store.subscribe((s) => { document.querySelector("#out").textContent = s.likes; });
    store.subscribe((s) => console.log("likes is now", s.likes));
    store.update((s) => ({ ...s, likes: s.likes + 1 }));
    store.update((s) => ({ ...s, likes: s.likes + 1 }));
    console.log(document.querySelector("#out").textContent);
   """, ["likes is now 1", "likes is now 2", "2"], ["Changing state directly with store.get().likes++, which skips the subscribers."], "Return an unsubscribe function from subscribe.", ["store", "subscribe"], "app state", "social app", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "stale-total", "title": "The total is out of date", "objective": "Derive instead of storing a copy.", "env": "dom",
   "html": """
    <p id="total"></p>
   """,
   "starter": """
    const state = { prices: [5, 10], total: 15 };
    function addPrice(p) {
      state.prices.push(p);
    }
    addPrice(20);
    console.log("Total:", state.total);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Total: 35", "Total: 15", "Total: undefined", "It throws"], "answer": 1, "explanation": "total was stored once and never updated when a price was added."},
   "instructions": ["Predict, then run.", "Remove the stored total and write `getTotal()` that computes it from `state.prices`; print `Total:` with its result.", "Press **Run Tests**."],
   "sampleInput": "5, 10, then 20", "expectedOutput": "Total: 35",
   "hints": ["The total can always be computed.", "reduce adds up an array.", "const getTotal = () => state.prices.reduce((a, b) => a + b, 0);"],
   "solution": """
    const state = { prices: [5, 10] };
    function addPrice(p) {
      state.prices.push(p);
    }
    const getTotal = () => state.prices.reduce((a, b) => a + b, 0);
    addPrice(20);
    console.log("Total:", getTotal());
   """,
   "tests": [{"name": "Prints Total: 35", "kind": "output", "expect": ["Total: 35"]}, {"name": "Stays correct", "kind": "value", "expr": "(addPrice(1), getTotal())", "expect": 36}, {"name": "No stored total", "kind": "value", "expr": "\"total\" in state", "expect": False}]},
  {"type": "B", "slug": "todo-state", "title": "To-do state functions", "objective": "Write update functions for a list.", "env": "dom",
   "html": """
    <p>To-do</p>
   """,
   "starter": """
    const state = { todos: [], nextId: 1 };
    function addTodo(text) {
      // TODO: push { id, text, done: false } and increase nextId
    }
    function toggleTodo(id) {
      // TODO: flip done for the todo with this id
    }
    addTodo("Read");
    addTodo("Run");
    toggleTodo(2);
    console.log(JSON.stringify(state.todos));
   """,
   "instructions": ["Complete `addTodo(text)` and `toggleTodo(id)`.", "Ids start at 1 and increase.", "Press **Run Tests**."],
   "sampleInput": "Read, Run, toggle 2", "expectedOutput": "[{\"id\":1,\"text\":\"Read\",\"done\":false},{\"id\":2,\"text\":\"Run\",\"done\":true}]",
   "hints": ["state.todos.push({ id: state.nextId++, text, done: false });", "Find the todo with find.", "if (todo) todo.done = !todo.done;"],
   "solution": """
    const state = { todos: [], nextId: 1 };
    function addTodo(text) {
      state.todos.push({ id: state.nextId++, text, done: false });
    }
    function toggleTodo(id) {
      const todo = state.todos.find((t) => t.id === id);
      if (todo) todo.done = !todo.done;
    }
    addTodo("Read");
    addTodo("Run");
    toggleTodo(2);
    console.log(JSON.stringify(state.todos));
   """,
   "tests": [{"name": "Prints the todos", "kind": "output", "expect": ["[{\"id\":1,\"text\":\"Read\",\"done\":false},{\"id\":2,\"text\":\"Run\",\"done\":true}]"]}, {"name": "Unknown ids are ignored", "kind": "noError", "code": "toggleTodo(99)"}, {"name": "Toggle twice restores", "kind": "value", "expr": "(toggleTodo(1), toggleTodo(1), state.todos[0].done)", "expect": False}]},
  {"type": "C", "slug": "store-unsubscribe", "title": "A store with unsubscribe", "objective": "Build a small store.", "env": "dom",
   "html": """
    <p id="view"></p>
   """,
   "starter": """
    // Write createStore(initial) returning { get, update(fn), subscribe(listener) }.
    // update replaces the state with fn(state) and calls every listener with it.
    // subscribe returns a function that removes that listener.
   """,
   "instructions": ["Write `createStore(initial)` with `get()`, `update(fn)` and `subscribe(listener)`; `subscribe` returns an unsubscribe function.", "Create a store `{ n: 0 }`, subscribe a listener that logs `n`, update twice (+1 each), unsubscribe, update once more, then log `store.get().n`.", "Press **Run Tests**."],
   "sampleInput": "three updates, unsubscribe after two", "expectedOutput": "1\n2\n3",
   "hints": ["Keep listeners in a Set or array.", "return () => listeners.delete(listener);", "update: state = fn(state); then call each listener."],
   "solution": """
    function createStore(initial) {
      let state = initial;
      const listeners = new Set();
      return {
        get: () => state,
        update(fn) {
          state = fn(state);
          for (const l of listeners) l(state);
        },
        subscribe(listener) {
          listeners.add(listener);
          return () => listeners.delete(listener);
        }
      };
    }
    const store = createStore({ n: 0 });
    const stop = store.subscribe((s) => console.log(s.n));
    store.update((s) => ({ n: s.n + 1 }));
    store.update((s) => ({ n: s.n + 1 }));
    stop();
    store.update((s) => ({ n: s.n + 1 }));
    console.log(store.get().n);
   """,
   "tests": [{"name": "Logs 1, 2, then 3", "kind": "output", "expect": ["1", "2", "3"]}, {"name": "A fresh store works", "kind": "value", "expr": "(() => { const s = createStore({ a: 1 }); const seen = []; s.subscribe((x) => seen.push(x.a)); s.update((x) => ({ a: x.a * 5 })); return [s.get().a, seen]; })()", "expect": [5, [5]]}]}
 ],
 "prediction": {"code": "const state = { items: [\"a\"] };\nconst copy = state.items;\nstate.items = [...state.items, \"b\"];\nconsole.log(copy.length, state.items.length);\n", "question": "What is printed?", "options": ["2 2", "1 2", "1 1", "2 1"], "answer": 1, "explanation": "The update created a new array; copy still points to the old one."},
 "debugging": "debug-066",
 "scenario": {"title": "Shopping carts across a site", "text": "An online shop shows the cart count in the header, a mini cart in a drawer and the full cart on checkout. All three read one cart state and re-render when it changes, so they can never disagree.", "code": "const cart = [{ id: \"lamp\", qty: 2 }, { id: \"mug\", qty: 1 }];\nconst count = cart.reduce((n, l) => n + l.qty, 0);\nconsole.log(\"header:\", count, \"drawer:\", count, \"checkout:\", count);\n"},
 "quiz": [
  Q("q-066-1", "Concept", "What is application state?", ["The CSS of the page", "The data the app keeps that decides what it shows", "The HTML file", "The browser version"], 1, ["Not state.", "Correct.", "Not state.", "Not state."]),
  Q("q-066-2", "Concept", "Why compute a total instead of storing it?", ["It is faster always", "A derived value cannot get out of sync with its source", "Totals cannot be stored", "JSON cannot hold numbers"], 1, ["Not the reason.", "Correct.", "They can.", "It can."]),
  Q("q-066-3", "Identify the bug", "Why does the header show the old count after adding an item?", ["count was stored separately and not updated", "push is broken", "length is wrong", "The header is read-only"], 0, ["Correct: derive count from items.", "It works.", "It is right.", "Not related."], "state.items.push(item);\nheader.textContent = state.count;"),
  Q("q-066-4", "Predict the output", "What is printed?", ["1", "2", "undefined", "NaN"], 1, ["The update ran twice.", "Correct.", "It is set.", "It is a number."], "const s = { n: 0 };\nconst inc = () => { s.n++; };\ninc(); inc();\nconsole.log(s.n);"),
  Q("q-066-5", "Concept", "What does a store's subscribe let you do?", ["Change state", "Run code after every state change", "Save to disk", "Create a component"], 1, ["That is update.", "Correct.", "Not by itself.", "Not directly."]),
  Q("q-066-6", "Compare two solutions", "Which is easier to debug?", ["Any code can change state anywhere", "State changes only through named update functions", "State kept only in the DOM", "Global variables per feature"], 1, ["Hard to trace.", "Correct.", "Fragile.", "Scattered."])
 ],
 "summary": ["State is the data that decides what the app shows.", "Keep it in one object, not in the page.", "Store sources; compute derived values.", "Change state through named update functions, and notify the UI after each change."],
 "relatedProject": "project-09", "next": "lesson-067",
 "prompts": PR("application state", "Explain application state, derived values and update functions with a small cart example.", "Give me six small state-update programs and ask what the state is afterwards.", "My cart count in the header shows a different number from the cart page.", "Create three exercises about state objects, update functions and a small store.", "Review my app for state stored in the DOM or duplicated in several variables.")
}
D66 = {"id": "debug-066", "slug": "count-drifts", "lesson": "lesson-066", "level": 3, "category": "Duplicated state", "title": "The unread count goes negative", "env": "dom",
 "html": """
  <p>Unread: <span id="unread"></span></p>
 """,
 "problem": "Marking the same message as read twice makes the unread count go below the number of unread messages, eventually negative.",
 "reproduce": ["Press **Run Code**.", "Compare state.unread with the messages that are actually unread.", "Ask why the two can disagree."],
 "expected": "Unread: 1", "actual": "Unread: 0",
 "broken": """
  const state = {
    messages: [{ id: 1, read: false }, { id: 2, read: false }],
    unread: 2
  };
  function markRead(id) {
    state.messages.find((m) => m.id === id).read = true;
    state.unread--;
  }
  const unreadCount = () => state.unread;
  markRead(1);
  markRead(1);
  document.querySelector("#unread").textContent = unreadCount();
  console.log("Unread: " + unreadCount());
 """,
 "fixed": """
  const state = {
    messages: [{ id: 1, read: false }, { id: 2, read: false }]
  };
  function markRead(id) {
    state.messages.find((m) => m.id === id).read = true;
  }
  const unreadCount = () => state.messages.filter((m) => !m.read).length;
  markRead(1);
  markRead(1);
  document.querySelector("#unread").textContent = unreadCount();
  console.log("Unread: " + unreadCount());
 """,
 "hints": ["Is unread a source of truth or something that can be computed?", "Marking an already-read message still decreases the counter.", "Remove the stored counter and compute it from messages."],
 "tests": [{"name": "Prints Unread: 1", "kind": "output", "expect": ["Unread: 1"]}, {"name": "The count follows the messages", "kind": "value", "expr": "(markRead(2), unreadCount())", "expect": 0}],
 "rootCause": "The unread count was stored separately from the messages and changed by hand, so repeating an action made the two disagree.",
 "prevention": ["Derive counts and totals from the source data.", "If you must cache a value, recompute it from the source after every update.", "Test repeated and out-of-order actions."]}

# ------------------------------------------------------------------ Lesson 67
L67 = {
 "number": 67,
 "openingQuestion": "After the state changes, which parts of the page need updating? What if you just redrew all of it?",
 "objective": "Write render functions that build the interface from state, re-render after every change, and escape user content safely.",
 "prerequisites": ["lesson-066", "lesson-054"], "estimatedMinutes": 45, "skills": ["state", "rendering"],
 "starter": {"code": "const state = { items: [\"Tea\", \"Mug\"] };\nfunction render() {\n  const list = document.querySelector(\"#list\");\n  list.replaceChildren(...state.items.map((name) => {\n    const li = document.createElement(\"li\");\n    li.textContent = name;\n    return li;\n  }));\n}\nrender();\nstate.items.push(\"Spoon\");\nrender();\nconsole.log(document.querySelector(\"#list\").children.length);\n",
  "html": "<ul id=\"list\"></ul>\n",
  "note": "render reads the state and rebuilds the list. Call it after every change and the page always matches the data."},
 "beginner": [
  "A **render function** takes the current state and makes the page match it. It does not decide what changed; it simply redraws its part.",
  "The pattern is: an event happens, an update function changes state, then `render()` runs.",
  "`list.replaceChildren(...nodes)` swaps all the old children for new ones in one step, so items are never duplicated.",
  "Build elements with `createElement` and `textContent`. Never put user text into `innerHTML`, because it can contain HTML or scripts."
 ],
 "professional": [
  "Redrawing a small list from scratch is fast and simple. For large lists, keyed updates (reuse elements by id) preserve focus and scroll position; frameworks do this with a virtual DOM or fine-grained signals.",
  "Keep render free of side effects other than the DOM: no fetches, no state changes. Then calling it twice gives the same page, which makes bugs easy to reproduce.",
  "Re-rendering destroys and recreates elements, so listeners attached to them are lost. Delegate events to a container that render does not replace (Lesson 59).",
  "If you do use templates with `innerHTML`, escape every interpolated value (`&`, `<`, `>`, `\"`, `'`). Forgetting one is a cross-site scripting (XSS) hole."
 ],
 "definitions": [
  {"term": "Render", "definition": "To update the page so it shows the current state."},
  {"term": "Re-render", "definition": "To run the render function again after the state changes."},
  {"term": "replaceChildren", "definition": "A DOM method that removes an element's children and inserts the given nodes."},
  {"term": "XSS (cross-site scripting)", "definition": "An attack where untrusted text is inserted as HTML and runs as code in the page."},
  {"term": "Escaping", "definition": "Converting special characters such as < and & so text is shown, not interpreted as HTML."}
 ],
 "visual": {"object": "object-046", "title": "State-to-interface rendering explorer", "caption": "Edit a state object and see the render function rebuild the interface, with the old and new markup side by side."},
 "examples": [
  DEX("render-loop", "Event → update → render", "The listener changes state and calls render; render never changes state.", """
    <button id="add" type="button">Add task</button>
    <ul id="tasks"></ul>
   """, """
    const state = { tasks: ["Plan"] };
    const tasks = document.querySelector("#tasks");
    function render() {
      tasks.replaceChildren(...state.tasks.map((t) => {
        const li = document.createElement("li");
        li.textContent = t;
        return li;
      }));
    }
    document.querySelector("#add").addEventListener("click", () => {
      state.tasks.push("Task " + (state.tasks.length + 1));
      render();
    });
    render();
    document.querySelector("#add").click();
    document.querySelector("#add").click();
    console.log([...tasks.children].map((li) => li.textContent).join(" | "));
   """, ["Plan | Task 2 | Task 3"], ["Appending a new li in the click handler and also calling render, which duplicates items."], "Add a Clear button that empties the state.", ["render", "event loop of an app"], "rendering from state", "task list", preview="A list: Plan, Task 2, Task 3"),
  DEX("escape", "Safe rendering of user text", "textContent shows text; innerHTML would run it as markup.", """
    <ul id="comments"></ul>
   """, """
    const comments = ["Nice!", "<img src=x onerror=alert(1)>"];
    const list = document.querySelector("#comments");
    list.replaceChildren(...comments.map((c) => {
      const li = document.createElement("li");
      li.textContent = c;
      return li;
    }));
    console.log(list.querySelectorAll("img").length, list.lastElementChild.textContent.length);
   """, ["0 28"], ["Building rows with innerHTML and template strings that include user comments."], "Write an escapeHTML function and compare.", ["XSS", "textContent"], "rendering from state", "comments section", difficulty="intermediate", api="Node.textContent"),
  DEX("derived-view", "Rendering derived values", "render can compute what to show: counts, empty states and filtered items.", """
    <p id="summary"></p>
    <ul id="list"></ul>
   """, """
    const state = { todos: [{ t: "Read", done: true }, { t: "Cook", done: false }], showDone: false };
    function render() {
      const visible = state.todos.filter((x) => state.showDone || !x.done);
      document.querySelector("#summary").textContent = visible.length ? visible.length + " shown" : "Nothing to show";
      document.querySelector("#list").replaceChildren(...visible.map((x) => Object.assign(document.createElement("li"), { textContent: x.t })));
    }
    render();
    console.log(document.querySelector("#summary").textContent, document.querySelector("#list").textContent);
    state.showDone = true;
    render();
    console.log(document.querySelector("#summary").textContent, document.querySelector("#list").textContent);
   """, ["1 shown Cook", "2 shown ReadCook"], ["Storing the filtered list in state as well as the full list."], "Show \"Nothing to show\" when every todo is done and hidden.", ["derived values", "empty states"], "rendering from state", "to-do app", difficulty="intermediate"),
  DEX("keyed", "Keeping elements by key", "Reusing elements by id keeps focus and typed text across renders.", """
    <ul id="rows"></ul>
   """, """
    const rows = document.querySelector("#rows");
    const byId = new Map();
    function render(items) {
      rows.replaceChildren(...items.map((item) => {
        let li = byId.get(item.id);
        if (!li) {
          li = document.createElement("li");
          byId.set(item.id, li);
        }
        li.textContent = item.name;
        return li;
      }));
    }
    render([{ id: 1, name: "A" }, { id: 2, name: "B" }]);
    const first = rows.firstElementChild;
    render([{ id: 2, name: "B" }, { id: 1, name: "A*" }]);
    console.log(rows.lastElementChild === first, rows.textContent);
   """, ["true BA*"], ["Rebuilding a list of inputs from scratch while someone is typing in one."], "Remove map entries for ids that disappear.", ["keyed rendering", "Map"], "rendering from state", "editable table", difficulty="advanced", api="Element.replaceChildren")
 ],
 "exercises": [
  {"type": "A", "slug": "duplicated-rows", "title": "Rows appear twice", "objective": "Replace children instead of appending.", "env": "dom",
   "html": """
    <ul id="list"></ul>
   """,
   "starter": """
    const state = { names: ["Ada", "Lin"] };
    const list = document.querySelector("#list");
    function render() {
      for (const name of state.names) {
        const li = document.createElement("li");
        li.textContent = name;
        list.append(li);
      }
    }
    render();
    state.names.push("Sam");
    render();
    console.log(list.children.length);
   """,
   "prediction": {"question": "How many li elements are there after the second render?", "options": ["3", "5", "2", "6"], "answer": 1, "explanation": "The first render added 2, and the second appended 3 more without removing the old ones."},
   "instructions": ["Predict, then run.", "Make render replace the old items so the list always shows exactly the state.", "Press **Run Tests**."],
   "sampleInput": "two renders", "expectedOutput": "3",
   "hints": ["render must remove what is there first.", "replaceChildren swaps everything at once.", "list.replaceChildren(...state.names.map(...))"],
   "solution": """
    const state = { names: ["Ada", "Lin"] };
    const list = document.querySelector("#list");
    function render() {
      list.replaceChildren(...state.names.map((name) => {
        const li = document.createElement("li");
        li.textContent = name;
        return li;
      }));
    }
    render();
    state.names.push("Sam");
    render();
    console.log(list.children.length);
   """,
   "tests": [{"name": "Prints 3", "kind": "output", "expect": ["3"]}, {"name": "Rendering again keeps 3", "kind": "value", "expr": "(render(), list.children.length)", "expect": 3}]},
  {"type": "B", "slug": "render-cart", "title": "Render a cart", "objective": "Render rows and a derived total.", "env": "dom",
   "html": """
    <table><tbody id="rows"></tbody></table>
    <p id="total"></p>
   """,
   "starter": """
    const state = { lines: [{ name: "Lamp", price: 30, qty: 2 }, { name: "Bulb", price: 5, qty: 3 }] };
    function render() {
      // TODO: one <tr> per line with two <td>: name and line total (price * qty)
      // and #total text "Total: $75"
    }
    render();
    console.log(document.querySelector("#rows").children.length, document.querySelector("#total").textContent);
   """,
   "instructions": ["Complete `render()`: one row per line with the name and the line total, and `#total` showing `Total: $` plus the sum.", "Use textContent, not innerHTML.", "Press **Run Tests**."],
   "sampleInput": "two lines", "expectedOutput": "2 Total: $75",
   "hints": ["Create tr and td elements in a map.", "tr.append(td1, td2)", "reduce for the sum."],
   "solution": """
    const state = { lines: [{ name: "Lamp", price: 30, qty: 2 }, { name: "Bulb", price: 5, qty: 3 }] };
    function render() {
      const cell = (text) => Object.assign(document.createElement("td"), { textContent: text });
      document.querySelector("#rows").replaceChildren(...state.lines.map((l) => {
        const tr = document.createElement("tr");
        tr.append(cell(l.name), cell(l.price * l.qty));
        return tr;
      }));
      const total = state.lines.reduce((sum, l) => sum + l.price * l.qty, 0);
      document.querySelector("#total").textContent = "Total: $" + total;
    }
    render();
    console.log(document.querySelector("#rows").children.length, document.querySelector("#total").textContent);
   """,
   "tests": [{"name": "Prints 2 Total: $75", "kind": "output", "expect": ["2 Total: $75"]}, {"name": "Line totals", "kind": "value", "expr": "[...document.querySelectorAll(\"#rows tr td:last-child\")].map((td) => td.textContent)", "expect": ["60", "15"]}, {"name": "No innerHTML", "kind": "check", "code": r"return !/innerHTML/.test(__jspa.source)", "expectText": "no innerHTML"}]},
  {"type": "C", "slug": "counter-app", "title": "A small rendered app", "objective": "Connect events, updates and render.", "env": "dom",
   "html": """
    <div id="app">
      <button type="button" data-action="dec">-</button>
      <output id="value"></output>
      <button type="button" data-action="inc">+</button>
      <button type="button" data-action="reset">Reset</button>
      <p id="note"></p>
    </div>
   """,
   "starter": """
    // state = { value: 0 }. One delegated listener on #app calls
    // update(action) then render(). render sets #value to the value and
    // #note to "Negative!" when value < 0, otherwise "".
    // Click: inc, inc, dec, dec, dec, then log value and note.
   """,
   "instructions": ["Create `state = { value: 0 }`, an `update(action)` for `inc`, `dec` and `reset`, and a `render()` that sets `#value` and `#note` (`Negative!` when the value is below 0, otherwise empty).", "Use one delegated listener on `#app`.", "Click inc, inc, dec, dec, dec, log `#value` and `#note` text, then press **Run Tests**."],
   "sampleInput": "+ + - - -", "expectedOutput": "-1 Negative!",
   "hints": ["const action = event.target.closest(\"[data-action]\")?.dataset.action;", "if (action === \"inc\") state.value++;", "Call render() once at start so the page shows 0."],
   "solution": """
    const state = { value: 0 };
    function update(action) {
      if (action === "inc") state.value++;
      else if (action === "dec") state.value--;
      else if (action === "reset") state.value = 0;
    }
    function render() {
      document.querySelector("#value").textContent = state.value;
      document.querySelector("#note").textContent = state.value < 0 ? "Negative!" : "";
    }
    document.querySelector("#app").addEventListener("click", (event) => {
      const action = event.target.closest("[data-action]")?.dataset.action;
      if (!action) return;
      update(action);
      render();
    });
    render();
    const click = (a) => document.querySelector(`[data-action="${a}"]`).click();
    ["inc", "inc", "dec", "dec", "dec"].forEach(click);
    console.log(document.querySelector("#value").textContent, document.querySelector("#note").textContent);
   """,
   "tests": [{"name": "Prints -1 Negative!", "kind": "output", "expect": ["-1 Negative!"]}, {"name": "Reset clears the note", "kind": "value", "expr": "(document.querySelector('[data-action=\"reset\"]').click(), [state.value, document.querySelector(\"#note\").textContent])", "expect": [0, ""]}]}
 ],
 "prediction": {"code": "// HTML: <ul id=\"l\"><li>old</li></ul>\nconst l = document.getElementById(\"l\");\nl.replaceChildren(...[\"a\", \"b\"].map((t) => Object.assign(document.createElement(\"li\"), { textContent: t })));\nconsole.log(l.children.length, l.textContent);\n", "question": "What is printed?", "options": ["3 oldab", "2 ab", "2 old", "1 a"], "answer": 1, "explanation": "replaceChildren removes the old li and inserts the two new ones."},
 "debugging": "debug-067",
 "scenario": {"title": "Frameworks under the hood", "text": "React, Vue and Svelte all follow the same idea: you describe the interface as a function of state, and the framework re-renders when state changes. Writing a few render functions by hand shows exactly what they automate.", "code": "const view = (state) => state.items.map((i) => \"<li>\" + i + \"</li>\").join(\"\");\nconsole.log(view({ items: [\"a\", \"b\"] }));\n"},
 "quiz": [
  Q("q-067-1", "Concept", "What does a render function do?", ["Change state", "Make the page match the current state", "Fetch data", "Add listeners"], 1, ["It reads state.", "Correct.", "Not its job.", "Done separately."]),
  Q("q-067-2", "Identify the bug", "Why do items appear twice after every update?", ["render appends without removing old items", "map runs twice", "createElement copies", "The list is read-only"], 0, ["Correct: use replaceChildren.", "It runs once.", "It does not.", "No."], "function render() {\n  for (const t of state.items) list.append(make(t));\n}"),
  Q("q-067-3", "Concept", "Why avoid innerHTML with user text?", ["It is slower", "The text can be interpreted as HTML and run scripts (XSS)", "It cannot show text", "It removes listeners only"], 1, ["Not the main reason.", "Correct.", "It can.", "That is another issue."]),
  Q("q-067-4", "Predict the output", "render() is called three times with the same state of 2 items, using replaceChildren. How many li are there?", ["6", "2", "3", "0"], 1, ["It replaces.", "Correct.", "No.", "No."]),
  Q("q-067-5", "Concept", "What happens to listeners attached directly to elements that render replaces?", ["They move to the new elements", "They are lost with the old elements", "They double", "They become global"], 1, ["They do not move.", "Correct: delegate to a container instead.", "No.", "No."]),
  Q("q-067-6", "Compare two solutions", "Which keeps the page correct more easily?", ["Patch individual elements in each event handler", "Update state, then call one render function", "Store the HTML string in state", "Reload the page after each change"], 1, ["Easy to miss a spot.", "Correct.", "Hard to update.", "Loses state."])
 ],
 "summary": ["Render functions build the interface from state.", "Event → update state → render.", "replaceChildren avoids duplicates.", "Use textContent for user data, or escape every value."],
 "relatedProject": "project-09", "next": "lesson-068",
 "prompts": PR("rendering from state", "Explain the event, update, render cycle with a small list app.", "Give me six render functions and states and ask what the page shows.", "Every time I add a task, all the tasks appear again underneath.", "Create three exercises that render lists and totals from state.", "Review my rendering code for duplicates, innerHTML with user data and lost listeners.")
}
D67 = {"id": "debug-067", "slug": "html-in-names", "lesson": "lesson-067", "level": 3, "category": "Safe rendering", "title": "A product name breaks the page", "env": "dom",
 "html": """
  <ul id="products"></ul>
 """,
 "problem": "A product called \"<b>Bold</b> lamp\" shows as a bold word, and a name containing an img tag adds an image to the page.",
 "reproduce": ["Press **Run Code**.", "Count the b and img elements inside the list.", "Ask how the names are inserted."],
 "expected": "0 elements from names", "actual": "2 elements from names",
 "broken": """
  const state = { products: ["Desk", "<b>Bold</b> lamp", "<img src=x alt=x>"] };
  const list = document.getElementById("products");
  function render() {
    list.innerHTML = state.products.map((p) => "<li>" + p + "</li>").join("");
  }
  render();
  console.log(list.querySelectorAll("b, img").length + " elements from names");
 """,
 "fixed": """
  const state = { products: ["Desk", "<b>Bold</b> lamp", "<img src=x alt=x>"] };
  const list = document.getElementById("products");
  function render() {
    list.replaceChildren(...state.products.map((p) => {
      const li = document.createElement("li");
      li.textContent = p;
      return li;
    }));
  }
  render();
  console.log(list.querySelectorAll("b, img").length + " elements from names");
 """,
 "hints": ["How does innerHTML treat a < in the data?", "The names are parsed as HTML.", "Create li elements and set textContent instead."],
 "tests": [{"name": "No elements created from names", "kind": "output", "expect": ["0 elements from names"]}, {"name": "The text is shown as typed", "kind": "value", "expr": "list.children[1].textContent", "expect": "<b>Bold</b> lamp"}],
 "rootCause": "Product names were concatenated into an HTML string, so any markup in the data became real elements. With a script-carrying attribute this is an XSS vulnerability.",
 "prevention": ["Render data with textContent or createElement.", "If you must build HTML strings, escape every value.", "Test rendering with names containing <, > and quotes."]}

# ------------------------------------------------------------------ Lesson 68
L68 = {
 "number": 68,
 "openingQuestion": "Refresh the page and your variables are gone. How do apps remember your theme, your draft or your cart?",
 "objective": "Save and load data with localStorage and sessionStorage, handle missing and invalid values, and know the limits of browser storage.",
 "prerequisites": ["lesson-067"], "estimatedMinutes": 40, "skills": ["storage", "web-storage"],
 "starter": {"code": "localStorage.setItem(\"theme\", \"dark\");\nconsole.log(localStorage.getItem(\"theme\"));\nconsole.log(localStorage.getItem(\"missing\"));\nlocalStorage.setItem(\"visits\", 3);\nconsole.log(typeof localStorage.getItem(\"visits\"));\n",
  "html": "<p>Storage demo</p>\n",
  "note": "localStorage keeps strings by key. Missing keys give null and numbers come back as strings. In this sandbox storage is kept in memory for the run; in your own page it survives reloads."},
 "beginner": [
  "`localStorage` stores small pieces of text in the browser. Data stays after the page reloads and after the browser restarts.",
  "`setItem(key, value)` saves, `getItem(key)` loads (or returns `null` if the key does not exist), `removeItem(key)` deletes one key and `clear()` deletes all.",
  "Everything is stored as a **string**. A number goes in as `\"3\"` and comes back as `\"3\"`; convert it when you read it.",
  "`sessionStorage` has the same methods but only lasts for one browser tab: closing the tab clears it."
 ],
 "professional": [
  "Storage is per **origin** (scheme, host and port). Other sites cannot read it, but any script on your own pages can, so never store secrets or tokens there.",
  "Quotas are small (about 5 MB per origin) and writes can throw a `QuotaExceededError`; private browsing may also block storage. Wrap reads and writes in try/catch and keep the app working without it.",
  "Storage calls are synchronous and block the page. Save small things only, and debounce frequent writes such as drafts.",
  "Version your keys (`app:v2:settings`) so a new release can ignore or migrate data saved by an old one. The `storage` event tells other tabs of the same site that a value changed."
 ],
 "definitions": [
  {"term": "localStorage", "definition": "Browser storage for string key/value pairs that persists across reloads and restarts."},
  {"term": "sessionStorage", "definition": "Browser storage with the same API that lasts only for one tab's session."},
  {"term": "Origin", "definition": "The combination of scheme, host and port that storage and security rules are scoped to."},
  {"term": "Quota", "definition": "The maximum amount of data the browser lets a site store."},
  {"term": "Persistence", "definition": "Keeping data after the page or program that created it has stopped."}
 ],
 "visual": {"object": "object-047", "title": "Local storage inspector", "caption": "Run code that saves and loads settings, see every key and value, then simulate a page reload and watch what survives."},
 "examples": [
  DEX("save-theme", "Remembering a setting", "Load with a default, save on change.", """
    <button id="toggle" type="button">Toggle theme</button>
   """, """
    const saved = localStorage.getItem("theme") ?? "light";
    let theme = saved;
    document.body.dataset.theme = theme;
    document.querySelector("#toggle").addEventListener("click", () => {
      theme = theme === "light" ? "dark" : "light";
      localStorage.setItem("theme", theme);
      document.body.dataset.theme = theme;
    });
    console.log("start:", theme);
    document.querySelector("#toggle").click();
    console.log("stored:", localStorage.getItem("theme"), document.body.dataset.theme);
   """, ["start: light", "stored: dark dark"], ["Reading getItem without a default and rendering null."], "Clear the setting with a Reset button.", ["localStorage", "defaults"], "web storage", "theme switcher", api="Window.localStorage", css="[data-theme=\"dark\"] { background: #222; color: #eee; }"),
  DEX("strings-only", "Everything is a string", "Numbers and booleans come back as strings; convert on read.", """
    <p>Visits</p>
   """, """
    localStorage.setItem("visits", 1);
    const visits = localStorage.getItem("visits");
    console.log(visits + 1);
    localStorage.setItem("visits", Number(visits) + 1);
    console.log(Number(localStorage.getItem("visits")));
    localStorage.setItem("muted", false);
    console.log(localStorage.getItem("muted") ? "truthy" : "falsy");
   """, ["11", "2", "truthy"], ["Saving false and then testing the loaded value in an if: \"false\" is a non-empty, truthy string."], "Store muted as \"1\" or \"0\" and read it back correctly.", ["strings", "type conversion"], "web storage", "visit counter", difficulty="intermediate", api="Storage.getItem"),
  DEX("safe-access", "Storage can fail", "Wrap storage in try/catch so the app still works when it is blocked or full.", """
    <p>Safe storage</p>
   """, """
    function safeGet(key, fallback) {
      try {
        return localStorage.getItem(key) ?? fallback;
      } catch {
        return fallback;
      }
    }
    function safeSet(key, value) {
      try {
        localStorage.setItem(key, value);
        return true;
      } catch {
        return false;
      }
    }
    console.log(safeSet("lang", "fr"), safeGet("lang", "en"), safeGet("zone", "UTC"));
   """, ["true fr UTC"], ["Assuming storage is always available; some browsers block it in private windows."], "Make safeSet report the error name.", ["try/catch", "resilience"], "web storage", "language picker", difficulty="intermediate", api="Storage.setItem"),
  DEX("session-vs-local", "sessionStorage versus localStorage", "Same API, different lifetime.", """
    <p>Lifetimes</p>
   """, """
    sessionStorage.setItem("step", "2");
    localStorage.setItem("email", "kim@example.com");
    console.log(sessionStorage.getItem("step"), localStorage.getItem("email"));
    console.log(localStorage.length, sessionStorage.length);
    localStorage.removeItem("email");
    console.log(localStorage.getItem("email"));
   """, ["2 kim@example.com", "1 1", "null"], ["Using localStorage for a multi-step form's progress, so stale progress reappears next week."], "List every key in localStorage with a for loop and key(i).", ["sessionStorage", "removeItem"], "web storage", "checkout steps", api="Window.sessionStorage")
 ],
 "exercises": [
  {"type": "A", "slug": "counter-string", "title": "The counter shows 11", "objective": "Convert stored strings.", "env": "dom",
   "html": """
    <p id="n"></p>
   """,
   "starter": """
    localStorage.setItem("count", "1");
    let count = localStorage.getItem("count");
    count = count + 1;
    localStorage.setItem("count", count);
    console.log(localStorage.getItem("count"));
   """,
   "prediction": {"question": "What does the starter print?", "options": ["2", "11", "NaN", "null"], "answer": 1, "explanation": "getItem returns the string \"1\", so + 1 joins strings."},
   "instructions": ["Predict, then run.", "Convert the stored value so the count becomes 2.", "Press **Run Tests**."],
   "sampleInput": "stored \"1\"", "expectedOutput": "2",
   "hints": ["getItem always returns a string or null.", "Number(...)", "let count = Number(localStorage.getItem(\"count\"));"],
   "solution": """
    localStorage.setItem("count", "1");
    let count = Number(localStorage.getItem("count"));
    count = count + 1;
    localStorage.setItem("count", count);
    console.log(localStorage.getItem("count"));
   """,
   "tests": [{"name": "Prints 2", "kind": "output", "expect": ["2"]}, {"name": "Stored as \"2\"", "kind": "value", "expr": "localStorage.getItem(\"count\")", "expect": "2"}]},
  {"type": "B", "slug": "save-draft", "title": "Save a draft", "objective": "Save on input and restore on load.", "env": "dom",
   "html": """
    <textarea id="draft"></textarea>
   """,
   "starter": """
    localStorage.setItem("draft", "Dear team,");
    const draft = document.querySelector("#draft");
    // TODO 1: restore the saved draft into the textarea ("" if none)
    // TODO 2: save the textarea value under "draft" on every input event
    draft.value += " thanks!";
    draft.dispatchEvent(new Event("input"));
    console.log(localStorage.getItem("draft"));
   """,
   "instructions": ["Restore the saved `draft` into the textarea, using `\"\"` when nothing is saved.", "Save the textarea's value under `draft` on every `input` event.", "Press **Run Tests**."],
   "sampleInput": "saved \"Dear team,\"", "expectedOutput": "Dear team, thanks!",
   "hints": ["draft.value = localStorage.getItem(\"draft\") ?? \"\";", "draft.addEventListener(\"input\", ...)", "localStorage.setItem(\"draft\", draft.value);"],
   "solution": """
    localStorage.setItem("draft", "Dear team,");
    const draft = document.querySelector("#draft");
    draft.value = localStorage.getItem("draft") ?? "";
    draft.addEventListener("input", () => localStorage.setItem("draft", draft.value));
    draft.value += " thanks!";
    draft.dispatchEvent(new Event("input"));
    console.log(localStorage.getItem("draft"));
   """,
   "tests": [{"name": "Prints the saved draft", "kind": "output", "expect": ["Dear team, thanks!"]}, {"name": "Saves every edit", "kind": "value", "expr": "(draft.value = \"New\", draft.dispatchEvent(new Event(\"input\")), localStorage.getItem(\"draft\"))", "expect": "New"}]},
  {"type": "C", "slug": "settings-store", "title": "A settings helper", "objective": "Wrap storage with defaults, conversion and safety.", "env": "dom",
   "html": """
    <p>Settings</p>
   """,
   "starter": """
    // Write createSettings(prefix, defaults) returning:
    //   get(name)        -> stored value converted to the type of defaults[name]
    //                       (number, boolean or string), or the default
    //   set(name, value) -> stores String(value) under prefix + name
    // Booleans are stored as "true"/"false". Wrap storage access in try/catch.
   """,
   "instructions": ["Write `createSettings(prefix, defaults)` as described in the starter.", "Create `const s = createSettings(\"app:\", { volume: 5, muted: false, lang: \"en\" })`, set volume to 8 and muted to true, then log `s.get(\"volume\") + 1`, `s.get(\"muted\")` and `s.get(\"lang\")`.", "Press **Run Tests**."],
   "sampleInput": "volume 8, muted true", "expectedOutput": "9 true en",
   "hints": ["const raw = localStorage.getItem(prefix + name); if (raw === null) return defaults[name];", "typeof defaults[name] tells you how to convert.", "For booleans: raw === \"true\""],
   "solution": """
    function createSettings(prefix, defaults) {
      return {
        get(name) {
          let raw = null;
          try { raw = localStorage.getItem(prefix + name); } catch {}
          if (raw === null) return defaults[name];
          const type = typeof defaults[name];
          if (type === "number") return Number(raw);
          if (type === "boolean") return raw === "true";
          return raw;
        },
        set(name, value) {
          try { localStorage.setItem(prefix + name, String(value)); } catch {}
        }
      };
    }
    const s = createSettings("app:", { volume: 5, muted: false, lang: "en" });
    s.set("volume", 8);
    s.set("muted", true);
    console.log(s.get("volume") + 1, s.get("muted"), s.get("lang"));
   """,
   "tests": [{"name": "Prints 9 true en", "kind": "output", "expect": ["9 true en"]}, {"name": "Uses the prefix", "kind": "value", "expr": "localStorage.getItem(\"app:volume\")", "expect": "8"}, {"name": "false is read back as false", "kind": "value", "expr": "(s.set(\"muted\", false), s.get(\"muted\"))", "expect": False}]}
 ],
 "prediction": {"code": "localStorage.setItem(\"ok\", false);\nconst ok = localStorage.getItem(\"ok\");\nconsole.log(ok, typeof ok, Boolean(ok));\n", "question": "What is printed?", "options": ["false boolean false", "false string true", "false string false", "null object false"], "answer": 1, "explanation": "The boolean is stored as the string \"false\", which is non-empty and therefore truthy."},
 "debugging": "debug-068",
 "scenario": {"title": "Drafts that survive a crash", "text": "Email and blog editors save your draft to local storage a moment after you stop typing. If the tab crashes or you close it by mistake, the draft is restored when you come back. Server sync happens separately, because local storage lives on only one device.", "code": "const saves = [\"D\", \"De\", \"Dea\", \"Dear\"];\nconsole.log(\"writes without debounce:\", saves.length);\nconsole.log(\"writes with debounce:\", 1);\n"},
 "quiz": [
  Q("q-068-1", "Concept", "What does localStorage.getItem return for a key that was never set?", ["undefined", "null", "\"\"", "It throws"], 1, ["It returns null.", "Correct.", "Not empty string.", "No."]),
  Q("q-068-2", "Predict the output", "localStorage.setItem(\"n\", 5); typeof localStorage.getItem(\"n\")?", ["number", "string", "object", "undefined"], 1, ["Stored values are strings.", "Correct.", "No.", "No."]),
  Q("q-068-3", "Concept", "How long does sessionStorage data last?", ["Forever", "Until the tab is closed", "One minute", "Until the next request"], 1, ["That is closer to localStorage.", "Correct.", "No.", "No."]),
  Q("q-068-4", "Identify the bug", "Why is the sound always muted after reload?", ["\"false\" is a truthy string", "getItem is async", "muted cannot be stored", "setItem failed"], 0, ["Correct: compare with \"true\".", "It is synchronous.", "It can.", "It worked."], 'localStorage.setItem("muted", false);\nif (localStorage.getItem("muted")) mute();'),
  Q("q-068-5", "Concept", "Should you store an access token in localStorage?", ["Yes, it is private", "No, any script on your pages can read it", "Only on mobile", "Only if it is short"], 1, ["Scripts on the page can read it.", "Correct.", "No.", "Length is not the issue."]),
  Q("q-068-6", "Compare two solutions", "Which is more robust?", ["Call localStorage directly everywhere", "A small wrapper with defaults, conversion and try/catch", "Store everything under one key with string concatenation", "Never use storage"], 1, ["Repeats the same risks.", "Correct.", "Hard to parse.", "Loses useful features."])
 ],
 "summary": ["localStorage keeps strings across reloads; sessionStorage lasts for one tab.", "getItem returns null for missing keys.", "Convert values on read; booleans and numbers come back as strings.", "Storage can fail and is readable by your scripts: handle errors and never store secrets."],
 "relatedProject": "project-09", "next": "lesson-069",
 "prompts": PR("local and session storage", "Explain localStorage and sessionStorage, string values and defaults with small examples.", "Give me six storage programs and ask what each prints, including booleans and numbers.", "My dark mode setting turns on by itself after a reload.", "Create three exercises that save and restore settings with exact expected output.", "Review my storage code for missing defaults, string conversion bugs and secrets in storage.")
}
D68 = {"id": "debug-068", "slug": "null-name-greeting", "lesson": "lesson-068", "level": 3, "category": "Missing values", "title": "First-time visitors are greeted as null", "env": "dom",
 "html": """
  <h1 id="greeting"></h1>
 """,
 "problem": "Returning visitors see \"Welcome back, Ada\", but new visitors see \"Welcome back, null\".",
 "reproduce": ["Press **Run Code** (storage starts empty, like a new visitor).", "Log what getItem returns.", "Ask what should happen when nothing is saved."],
 "expected": "Welcome!", "actual": "Welcome back, null",
 "broken": """
  function greet() {
    const name = localStorage.getItem("name");
    return "Welcome back, " + name;
  }
  document.getElementById("greeting").textContent = greet();
  console.log(greet());
 """,
 "fixed": """
  function greet() {
    const name = localStorage.getItem("name");
    return name ? "Welcome back, " + name : "Welcome!";
  }
  document.getElementById("greeting").textContent = greet();
  console.log(greet());
 """,
 "hints": ["What does getItem return for a key that does not exist?", "null is converted to the text \"null\" when joined to a string.", "Check for a saved name before building the message."],
 "tests": [{"name": "New visitors see Welcome!", "kind": "output", "expect": ["Welcome!"]}, {"name": "Returning visitors are greeted by name", "kind": "value", "expr": "(localStorage.setItem(\"name\", \"Ada\"), greet())", "expect": "Welcome back, Ada"}],
 "rootCause": "getItem returns null when nothing has been stored, and the code joined it into the greeting without checking.",
 "prevention": ["Always handle the missing-key case with a default.", "Test with empty storage, as a new visitor.", "Use ?? to provide fallbacks for null."]}

# ------------------------------------------------------------------ Lesson 69
L69 = {
 "number": 69,
 "openingQuestion": "Storage and networks only carry text. How do you send an array of objects through them and get the same array back?",
 "objective": "Convert data to and from JSON with JSON.stringify and JSON.parse, handle invalid JSON, and know which values JSON cannot represent.",
 "prerequisites": ["lesson-068", "lesson-036"], "estimatedMinutes": 40, "skills": ["storage", "json"],
 "starter": {"code": "const cart = [{ id: \"lamp\", qty: 2 }];\nconst text = JSON.stringify(cart);\nconsole.log(text, typeof text);\nconst back = JSON.parse(text);\nconsole.log(back[0].qty + 1);\n",
  "note": "JSON.stringify turns data into a string; JSON.parse turns the string back into data. That is how objects travel through storage and networks."},
 "beginner": [
  "**JSON** (JavaScript Object Notation) is a text format for data: objects, arrays, strings, numbers, booleans and `null`.",
  "`JSON.stringify(value)` converts a value to a JSON string. `JSON.parse(text)` converts JSON text back into a value.",
  "To save an object in localStorage: `setItem(key, JSON.stringify(obj))`. To load it: `JSON.parse(getItem(key))`.",
  "JSON keys must use double quotes, and it has no comments, no trailing commas, no functions and no `undefined`."
 ],
 "professional": [
  "`JSON.parse` throws a `SyntaxError` on invalid text, for example data saved by an old version or edited by hand. Always wrap it in try/catch and fall back to a default.",
  "Some values do not survive: `undefined` and functions are dropped from objects (and become `null` in arrays), `NaN` and `Infinity` become `null`, Dates become ISO strings, and Map and Set become `{}`.",
  "`JSON.stringify(value, null, 2)` pretty-prints with two-space indentation. A replacer array or function controls which keys are written.",
  "A reviver function in `JSON.parse(text, reviver)` can turn ISO date strings back into Date objects. Validate parsed data before trusting its shape."
 ],
 "definitions": [
  {"term": "JSON", "definition": "A text format for structured data based on JavaScript object and array syntax."},
  {"term": "Serialization", "definition": "Converting data in memory into a format such as a JSON string for storage or transfer."},
  {"term": "JSON.stringify", "definition": "A method that converts a value into a JSON string."},
  {"term": "JSON.parse", "definition": "A method that converts JSON text back into a JavaScript value; it throws on invalid input."},
  {"term": "Reviver", "definition": "A function passed to JSON.parse that can transform values as they are read."}
 ],
 "visual": {"object": "object-048", "title": "JSON serialization laboratory", "caption": "Serialize objects that contain dates, undefined, NaN, Maps and functions, and compare what goes in with what comes back."},
 "examples": [
  DEX("round-trip", "Saving an array of objects", "stringify on save, parse on load: the same data comes back.", """
    <p>Saved cart</p>
   """, """
    const cart = [{ id: "lamp", qty: 2 }, { id: "mug", qty: 1 }];
    localStorage.setItem("cart", JSON.stringify(cart));
    console.log(localStorage.getItem("cart"));
    const loaded = JSON.parse(localStorage.getItem("cart"));
    console.log(loaded.length, loaded[1].id, loaded === cart);
   """, ["[{\"id\":\"lamp\",\"qty\":2},{\"id\":\"mug\",\"qty\":1}]", "2 mug false"], ["Saving the object directly with setItem and getting \"[object Object]\"."], "Add a qty to the loaded cart and save it again.", ["JSON.stringify", "JSON.parse"], "JSON serialization", "shopping cart", api="JSON"),
  DEX("lossy", "What JSON loses", "Some values change or disappear on the way through JSON.", """
    <p>Lossy values</p>
   """, """
    const value = {
      when: new Date("2027-01-02T03:04:05Z"),
      missing: undefined,
      score: NaN,
      tags: new Set(["a"]),
      greet() {}
    };
    const text = JSON.stringify(value);
    console.log(text);
    console.log(typeof JSON.parse(text).when);
   """, ["{\"when\":\"2027-01-02T03:04:05.000Z\",\"score\":null,\"tags\":{}}", "string"], ["Expecting Dates and Sets to come back as Dates and Sets."], "Store tags as an array with [...value.tags].", ["serialization limits", "Date"], "JSON serialization", "event log", difficulty="intermediate", api="JSON.stringify"),
  DEX("safe-parse", "Parsing safely", "Invalid JSON throws; a helper returns a fallback instead.", """
    <p>Safe parse</p>
   """, """
    function loadJSON(key, fallback) {
      const text = localStorage.getItem(key);
      if (text === null) return fallback;
      try {
        return JSON.parse(text);
      } catch (error) {
        console.log("Ignoring bad data:", error.name);
        return fallback;
      }
    }
    localStorage.setItem("prefs", "{theme: 'dark'}");
    console.log(JSON.stringify(loadJSON("prefs", { theme: "light" })));
    console.log(JSON.stringify(loadJSON("nothing", [])));
   """, ["Ignoring bad data: SyntaxError", "{\"theme\":\"light\"}", "[]"], ["Calling JSON.parse directly on stored text and crashing the app when it is corrupted."], "Remove the bad key after ignoring it.", ["try/catch", "SyntaxError"], "JSON serialization", "preferences", difficulty="intermediate", api="JSON.parse"),
  DEX("reviver", "Pretty printing and revivers", "Indentation helps people; a reviver restores Dates.", """
    <p>Revive dates</p>
   """, """
    const text = JSON.stringify({ title: "Launch", at: new Date(Date.UTC(2027, 4, 1)) }, null, 2);
    console.log(text);
    const event = JSON.parse(text, (key, value) => (key === "at" ? new Date(value) : value));
    console.log(event.at instanceof Date, event.at.getUTCMonth());
   """, ["{\n  \"title\": \"Launch\",\n  \"at\": \"2027-05-01T00:00:00.000Z\"\n}", "true 4"], ["Parsing dates by hand in many places instead of once in a reviver."], "Write a replacer array that only keeps title.", ["reviver", "pretty print"], "JSON serialization", "calendar", difficulty="advanced", api="JSON.parse")
 ],
 "exercises": [
  {"type": "A", "slug": "object-object", "title": "\"[object Object]\" in storage", "objective": "Serialize before saving.", "env": "dom",
   "html": """
    <p>Profile</p>
   """,
   "starter": """
    const profile = { name: "Ada", langs: ["js", "py"] };
    localStorage.setItem("profile", profile);
    console.log(localStorage.getItem("profile"));
   """,
   "prediction": {"question": "What does the starter print?", "options": ["{\"name\":\"Ada\",\"langs\":[\"js\",\"py\"]}", "[object Object]", "undefined", "It throws"], "answer": 1, "explanation": "setItem converts the object with String(), which gives \"[object Object]\"."},
   "instructions": ["Predict, then run.", "Save the profile as JSON so it can be loaded back.", "Press **Run Tests**."],
   "sampleInput": "the profile object", "expectedOutput": "{\"name\":\"Ada\",\"langs\":[\"js\",\"py\"]}",
   "hints": ["Storage only keeps strings.", "Convert with JSON.stringify first.", "localStorage.setItem(\"profile\", JSON.stringify(profile));"],
   "solution": """
    const profile = { name: "Ada", langs: ["js", "py"] };
    localStorage.setItem("profile", JSON.stringify(profile));
    console.log(localStorage.getItem("profile"));
   """,
   "tests": [{"name": "Prints JSON", "kind": "output", "expect": ["{\"name\":\"Ada\",\"langs\":[\"js\",\"py\"]}"]}, {"name": "Loads back", "kind": "value", "expr": "JSON.parse(localStorage.getItem(\"profile\")).langs[1]", "expect": "py"}]},
  {"type": "B", "slug": "persist-todos", "title": "Persist a to-do list", "objective": "Save and load an array with JSON.", "env": "dom",
   "html": """
    <ul id="list"></ul>
   """,
   "starter": """
    function saveTodos(todos) {
      // TODO
    }
    function loadTodos() {
      // TODO: return the saved array, or [] if nothing is saved
    }
    console.log(loadTodos().length);
    saveTodos([{ text: "Read", done: false }, { text: "Run", done: true }]);
    const todos = loadTodos();
    console.log(todos.length, todos[1].done);
   """,
   "instructions": ["Complete `saveTodos` (store under `todos`) and `loadTodos` (return `[]` when nothing is stored).", "Press **Run Tests**."],
   "sampleInput": "two todos", "expectedOutput": "0\n2 true",
   "hints": ["localStorage.setItem(\"todos\", JSON.stringify(todos));", "const text = localStorage.getItem(\"todos\");", "return text === null ? [] : JSON.parse(text);"],
   "solution": """
    function saveTodos(todos) {
      localStorage.setItem("todos", JSON.stringify(todos));
    }
    function loadTodos() {
      const text = localStorage.getItem("todos");
      return text === null ? [] : JSON.parse(text);
    }
    console.log(loadTodos().length);
    saveTodos([{ text: "Read", done: false }, { text: "Run", done: true }]);
    const todos = loadTodos();
    console.log(todos.length, todos[1].done);
   """,
   "tests": [{"name": "Prints 0 then 2 true", "kind": "output", "expect": ["0", "2 true"]}, {"name": "Loaded data is a copy", "kind": "value", "expr": "(() => { const a = loadTodos(); a.push(1); return loadTodos().length; })()", "expect": 2}]},
  {"type": "C", "slug": "versioned-load", "title": "Load with validation", "objective": "Parse safely and check the shape.", "env": "dom",
   "html": """
    <p>Load settings</p>
   """,
   "starter": """
    // Write loadSettings(): reads "settings" from localStorage and returns it
    // only if it parses AND is an object with version === 2 and a string
    // theme. Otherwise it returns { version: 2, theme: "light" }.
   """,
   "instructions": ["Write `loadSettings()` as described in the starter, using try/catch around `JSON.parse`.", "Test it with three stored values: `not json`, `{\"version\":1,\"theme\":\"dark\"}` and `{\"version\":2,\"theme\":\"dark\"}`, logging the theme each time.", "Press **Run Tests**."],
   "sampleInput": "three stored values", "expectedOutput": "light\nlight\ndark",
   "hints": ["let data; try { data = JSON.parse(text); } catch { return defaults; }", "data && typeof data === \"object\"", "data.version === 2 && typeof data.theme === \"string\""],
   "solution": """
    function loadSettings() {
      const defaults = { version: 2, theme: "light" };
      const text = localStorage.getItem("settings");
      if (text === null) return defaults;
      let data;
      try {
        data = JSON.parse(text);
      } catch {
        return defaults;
      }
      if (data && typeof data === "object" && data.version === 2 && typeof data.theme === "string") return data;
      return defaults;
    }
    for (const text of ["not json", "{\\"version\\":1,\\"theme\\":\\"dark\\"}", "{\\"version\\":2,\\"theme\\":\\"dark\\"}"]) {
      localStorage.setItem("settings", text);
      console.log(loadSettings().theme);
    }
   """,
   "tests": [{"name": "Prints light, light, dark", "kind": "output", "expect": ["light", "light", "dark"]}, {"name": "null JSON falls back", "kind": "value", "expr": "(localStorage.setItem(\"settings\", \"null\"), loadSettings().theme)", "expect": "light"}, {"name": "Nothing stored falls back", "kind": "value", "expr": "(localStorage.removeItem(\"settings\"), loadSettings())", "expect": {"version": 2, "theme": "light"}}]}
 ],
 "prediction": {"code": "const text = JSON.stringify({ a: 1, b: undefined, c: [undefined, 2] });\nconsole.log(text);\n", "question": "What is printed?", "options": ["{\"a\":1,\"b\":undefined,\"c\":[undefined,2]}", "{\"a\":1,\"c\":[null,2]}", "{\"a\":1,\"c\":[2]}", "{\"a\":1,\"b\":null,\"c\":[null,2]}"], "answer": 1, "explanation": "Object properties with undefined are dropped; undefined inside an array becomes null to keep positions."},
 "debugging": "debug-069",
 "scenario": {"title": "APIs speak JSON", "text": "Almost every web API sends and receives JSON. A weather app receives a JSON forecast, parses it, shows it and stores the last response in local storage so it can show something while offline.", "code": "const response = '{\"city\":\"Toronto\",\"temps\":[3,5,4]}';\nconst data = JSON.parse(response);\nconsole.log(data.city, Math.max(...data.temps));\n"},
 "quiz": [
  Q("q-069-1", "Concept", "What does JSON.stringify return?", ["An object", "A string", "A Map", "A number"], 1, ["It returns text.", "Correct.", "No.", "No."]),
  Q("q-069-2", "Predict the output", "What does JSON.parse(\"[1, 2]\").length give?", ["\"2\"", "2", "5", "It throws"], 1, ["A number.", "Correct.", "Not the text length.", "Valid JSON."]),
  Q("q-069-3", "Identify the bug", "Why does the app crash on start for some users?", ["Stored text may not be valid JSON and parse throws", "getItem is slow", "JSON.parse needs two arguments", "Arrays cannot be stored"], 0, ["Correct: wrap in try/catch.", "It is fast.", "One is fine.", "They can as JSON."], 'const prefs = JSON.parse(localStorage.getItem("prefs"));'),
  Q("q-069-4", "Concept", "What happens to a Date in JSON.stringify?", ["It is dropped", "It becomes an ISO date string", "It stays a Date", "It becomes a number"], 1, ["It is kept as text.", "Correct.", "Parsing gives a string.", "No."]),
  Q("q-069-5", "Concept", "Which is valid JSON?", ["{name: \"Ada\"}", "{\"name\": \"Ada\"}", "{'name': 'Ada'}", "{\"name\": \"Ada\",}"], 1, ["Keys need double quotes.", "Correct.", "Single quotes are not allowed.", "No trailing commas."]),
  Q("q-069-6", "Compare two solutions", "Which is safer when loading saved data?", ["JSON.parse(getItem(key))", "A helper that handles null, catches SyntaxError and checks the shape", "eval(getItem(key))", "String(getItem(key))"], 1, ["Crashes on bad data.", "Correct.", "Runs arbitrary code.", "Does not parse."])
 ],
 "summary": ["JSON is text that represents objects, arrays and simple values.", "stringify to save or send; parse to load or receive.", "Some values (undefined, functions, Date, Map, Set, NaN) do not survive unchanged.", "Parse inside try/catch and validate the shape."],
 "relatedProject": "project-09", "next": "lesson-070",
 "prompts": PR("JSON serialization", "Explain JSON.stringify and JSON.parse, including values that do not survive, with examples.", "Give me six stringify/parse puzzles and ask what each prints.", "My saved cart comes back as \"[object Object]\".", "Create three exercises that save and load objects with JSON and handle bad data.", "Review my JSON code for unsafe parsing and values that are lost.")
}
D69 = {"id": "debug-069", "slug": "crash-on-old-data", "lesson": "lesson-069", "level": 3, "category": "Parsing", "title": "The app crashes after an update", "env": "dom",
 "html": """
  <p id="count"></p>
 """,
 "problem": "After a new release, some people's app shows nothing. Their browsers still hold data saved by an old version, which stored the count as plain text.",
 "reproduce": ["Press **Run Code**.", "Read the error in the console.", "Look at what is stored under the key."],
 "expected": "Items: 0", "actual": "Uncaught SyntaxError",
 "broken": """
  localStorage.setItem("items", "3 items");
  function loadItems() {
    return JSON.parse(localStorage.getItem("items")) ?? [];
  }
  const items = loadItems();
  document.getElementById("count").textContent = "Items: " + items.length;
  console.log("Items: " + items.length);
 """,
 "fixed": """
  localStorage.setItem("items", "3 items");
  function loadItems() {
    try {
      const data = JSON.parse(localStorage.getItem("items"));
      return Array.isArray(data) ? data : [];
    } catch {
      return [];
    }
  }
  const items = loadItems();
  document.getElementById("count").textContent = "Items: " + items.length;
  console.log("Items: " + items.length);
 """,
 "hints": ["Is \"3 items\" valid JSON?", "JSON.parse throws a SyntaxError, which stops the whole script.", "Catch the error and check that the result is an array."],
 "tests": [{"name": "Prints Items: 0", "kind": "output", "expect": ["Items: 0"]}, {"name": "Valid data still loads", "kind": "value", "expr": "(localStorage.setItem(\"items\", \"[1,2]\"), loadItems().length)", "expect": 2}],
 "rootCause": "The loader assumed stored text was always valid JSON with the current shape. Data from an older version made JSON.parse throw and stopped the app.",
 "prevention": ["Wrap JSON.parse in try/catch with a fallback.", "Check the parsed value's shape before using it.", "Version stored data and migrate old formats."]}

# ------------------------------------------------------------------ Lesson 70
L70 = {
 "number": 70,
 "openingQuestion": "localStorage is perfect for a theme setting. What about ten thousand notes, searched by tag, that must work offline?",
 "objective": "Open an IndexedDB database, create object stores and indexes, and add, read, query and delete records inside transactions, wrapped in promises.",
 "prerequisites": ["lesson-069", "lesson-056"], "estimatedMinutes": 50, "skills": ["storage", "indexeddb"],
 "starter": {"code": "const open = indexedDB.open(\"notes-db\", 1);\nopen.onupgradeneeded = () => {\n  open.result.createObjectStore(\"notes\", { keyPath: \"id\" });\n};\nopen.onsuccess = () => {\n  const db = open.result;\n  const tx = db.transaction(\"notes\", \"readwrite\");\n  tx.objectStore(\"notes\").put({ id: 1, text: \"Buy milk\" });\n  tx.oncomplete = () => {\n    const get = db.transaction(\"notes\").objectStore(\"notes\").get(1);\n    get.onsuccess = () => console.log(get.result.text);\n  };\n};\n",
  "html": "<p>IndexedDB demo</p>\n",
  "note": "IndexedDB is a database in the browser. Everything is asynchronous: you make requests and handle their success events. In this sandbox a memory-only stand-in with the same API runs your code; the downloaded files use your browser's real IndexedDB."},
 "beginner": [
  "**IndexedDB** is a database built into the browser. It stores objects (not just strings), handles large amounts of data, and works offline.",
  "A database contains **object stores** (like tables). Each record has a key, either a property named by `keyPath` or a number generated with `autoIncrement`.",
  "All reads and writes happen inside a **transaction**: `db.transaction(\"notes\", \"readwrite\")`. Read-only work uses `\"readonly\"`, which is the default.",
  "Operations are **asynchronous requests**. You attach `onsuccess` and `onerror` handlers, like event listeners. The advanced examples wrap requests in promises so they can use `await`; Lessons 78 and 79 explain promises fully, and here the small helper is given to you."
 ],
 "professional": [
  "Structure changes (new stores and indexes) are only allowed in `onupgradeneeded`, which runs when you open the database with a higher version number. Plan versions like migrations.",
  "An **index** lets you look records up by another property (`createIndex(\"byTag\", \"tag\")`) without scanning everything.",
  "Transactions commit automatically when there are no pending requests. Awaiting something unrelated (like `fetch`) inside a transaction lets it finish early and later requests fail with `TransactionInactiveError`.",
  "Most apps use a small promise wrapper (such as the `idb` library) around this API. Browsers may evict data under storage pressure unless you request persistent storage with `navigator.storage.persist()`."
 ],
 "definitions": [
  {"term": "IndexedDB", "definition": "A browser database for storing large amounts of structured data, accessed asynchronously."},
  {"term": "Object store", "definition": "A named collection of records in an IndexedDB database, similar to a table."},
  {"term": "keyPath", "definition": "The property of each record used as its unique key."},
  {"term": "Transaction", "definition": "A group of database operations on chosen stores that succeed or fail together."},
  {"term": "Index", "definition": "A secondary lookup on a record property, used to query by that property."}
 ],
 "visual": {"object": "object-049", "title": "IndexedDB data explorer", "caption": "Open a sample database, run add, get, index and delete requests, and watch each store's records and each request's events."},
 "examples": [
  DEX("open-and-put", "Open, create and write", "onupgradeneeded creates the store; a readwrite transaction adds records.", """
    <p>Notes database</p>
   """, """
    const request = indexedDB.open("notes-db", 1);
    request.onupgradeneeded = () => {
      const db = request.result;
      db.createObjectStore("notes", { keyPath: "id", autoIncrement: true });
      console.log("upgrade: created notes store");
    };
    request.onsuccess = () => {
      const db = request.result;
      const tx = db.transaction("notes", "readwrite");
      const store = tx.objectStore("notes");
      store.add({ text: "Buy milk" });
      store.add({ text: "Call Sam" });
      tx.oncomplete = () => {
        const count = db.transaction("notes").objectStore("notes").count();
        count.onsuccess = () => console.log("notes:", count.result);
      };
    };
   """, ["upgrade: created notes store", "notes: 2"], ["Trying to create a store in onsuccess; structure changes only work in onupgradeneeded."], "Read every note with getAll and log their texts.", ["object stores", "transactions"], "IndexedDB", "notes app", difficulty="intermediate", api="IDBFactory.open"),
  DEX("promise-wrapper", "Wrapping requests in promises", "A tiny helper turns requests into promises so async/await works.", """
    <p>Promise wrapper</p>
   """, """
    const done = (request) => new Promise((resolve, reject) => {
      request.onsuccess = () => resolve(request.result);
      request.onerror = () => reject(request.error);
    });
    function openDB() {
      const request = indexedDB.open("shop", 1);
      request.onupgradeneeded = () => request.result.createObjectStore("products", { keyPath: "sku" });
      return done(request);
    }
    async function main() {
      const db = await openDB();
      const store = () => db.transaction("products", "readwrite").objectStore("products");
      await done(store().put({ sku: "L1", name: "Lamp", price: 30 }));
      await done(store().put({ sku: "M2", name: "Mug", price: 8 }));
      const lamp = await done(store().get("L1"));
      const all = await done(store().getAll());
      console.log(lamp.name, all.length);
    }
    main();
   """, ["Lamp 2"], ["Nesting onsuccess handlers many levels deep instead of using a promise wrapper."], "Add a remove(sku) function using delete.", ["promises", "async/await"], "IndexedDB", "product catalogue", difficulty="advanced", api="IDBRequest"),
  DEX("index-query", "Querying by an index", "An index finds records by a property other than the key.", """
    <p>Index query</p>
   """, """
    const done = (r) => new Promise((ok, fail) => { r.onsuccess = () => ok(r.result); r.onerror = () => fail(r.error); });
    async function main() {
      const open = indexedDB.open("library", 1);
      open.onupgradeneeded = () => {
        const store = open.result.createObjectStore("books", { keyPath: "id" });
        store.createIndex("byGenre", "genre");
      };
      const db = await done(open);
      const tx = db.transaction("books", "readwrite");
      const books = tx.objectStore("books");
      books.put({ id: 1, title: "Dune", genre: "sci-fi" });
      books.put({ id: 2, title: "Emma", genre: "classic" });
      books.put({ id: 3, title: "Solaris", genre: "sci-fi" });
      const sciFi = await done(books.index("byGenre").getAll("sci-fi"));
      console.log(sciFi.map((b) => b.title).join(", "));
    }
    main();
   """, ["Dune, Solaris"], ["Loading every record with getAll and filtering in JavaScript when an index would do it."], "Count classic books with index(\"byGenre\").count(\"classic\").", ["indexes", "queries"], "IndexedDB", "library app", difficulty="advanced", api="IDBIndex.getAll"),
  DEX("readonly-error", "Read-only means read-only", "Writing in a readonly transaction fails with ReadOnlyError.", """
    <p>Transaction modes</p>
   """, """
    const open = indexedDB.open("modes", 1);
    open.onupgradeneeded = () => open.result.createObjectStore("kv");
    open.onsuccess = () => {
      const db = open.result;
      const store = db.transaction("kv").objectStore("kv");
      try {
        store.put("value", "key");
      } catch (error) {
        console.log(error.name);
      }
      const rw = db.transaction("kv", "readwrite").objectStore("kv");
      const put = rw.put("value", "key");
      put.onsuccess = () => console.log("saved with key", put.result);
    };
   """, ["ReadOnlyError", "saved with key key"], ["Forgetting the \"readwrite\" mode, because \"readonly\" is the default."], "Store objects without a keyPath by passing the key as the second argument.", ["transaction modes", "errors"], "IndexedDB", "settings cache", difficulty="intermediate", api="IDBDatabase.transaction")
 ],
 "exercises": [
  {"type": "A", "slug": "readwrite-mode", "title": "The note is not saved", "objective": "Use the right transaction mode.", "env": "dom",
   "html": """
    <p>Save a note</p>
   """,
   "starter": """
    let saved = "no";
    const open = indexedDB.open("ex-a", 1);
    open.onupgradeneeded = () => open.result.createObjectStore("notes", { keyPath: "id" });
    open.onsuccess = () => {
      const store = open.result.transaction("notes").objectStore("notes");
      try {
        const put = store.put({ id: 1, text: "Hello" });
        put.onsuccess = () => { saved = "yes"; console.log("saved:", saved); };
      } catch (error) {
        console.log(error.name);
      }
    };
   """,
   "prediction": {"question": "What does the starter print?", "options": ["saved: yes", "ReadOnlyError", "Nothing", "saved: no"], "answer": 1, "explanation": "transaction(\"notes\") is readonly by default, so put throws ReadOnlyError."},
   "instructions": ["Predict, then run.", "Open the transaction in the mode that allows writing.", "Press **Run Tests**."],
   "sampleInput": "one note", "expectedOutput": "saved: yes",
   "hints": ["What is the default mode?", "transaction takes a second argument.", "transaction(\"notes\", \"readwrite\")"],
   "solution": """
    let saved = "no";
    const open = indexedDB.open("ex-a", 1);
    open.onupgradeneeded = () => open.result.createObjectStore("notes", { keyPath: "id" });
    open.onsuccess = () => {
      const store = open.result.transaction("notes", "readwrite").objectStore("notes");
      try {
        const put = store.put({ id: 1, text: "Hello" });
        put.onsuccess = () => { saved = "yes"; console.log("saved:", saved); };
      } catch (error) {
        console.log(error.name);
      }
    };
   """,
   "tests": [{"name": "Prints saved: yes", "kind": "output", "expect": ["saved: yes"]}, {"name": "Uses readwrite", "kind": "check", "code": r"return /[\"']readwrite[\"']/.test(__jspa.source)", "expectText": "a readwrite transaction"}]},
  {"type": "B", "slug": "read-all", "title": "Read every record", "objective": "Read a store with getAll inside oncomplete.", "env": "dom",
   "html": """
    <ul id="cities"></ul>
   """,
   "starter": """
    const open = indexedDB.open("ex-b", 1);
    open.onupgradeneeded = () => open.result.createObjectStore("cities", { keyPath: "name" });
    open.onsuccess = () => {
      const db = open.result;
      const tx = db.transaction("cities", "readwrite");
      const store = tx.objectStore("cities");
      store.put({ name: "Lima", pop: 10 });
      store.put({ name: "Oslo", pop: 1 });
      store.put({ name: "Accra", pop: 3 });
      tx.oncomplete = () => {
        // TODO: read every city with getAll and, in its onsuccess, log the
        // names joined with ", " (records come back in key order)
      };
    };
   """,
   "instructions": ["When the writing transaction completes, open a new (read-only) transaction and request `getAll()` on the cities store.", "In the request's `onsuccess`, log the names joined with `, `.", "Press **Run Tests**."],
   "sampleInput": "three cities", "expectedOutput": "Accra, Lima, Oslo",
   "hints": ["const request = db.transaction(\"cities\").objectStore(\"cities\").getAll();", "request.onsuccess = () => { ... request.result ... };", "request.result.map((c) => c.name).join(\", \")"],
   "solution": """
    const open = indexedDB.open("ex-b", 1);
    open.onupgradeneeded = () => open.result.createObjectStore("cities", { keyPath: "name" });
    open.onsuccess = () => {
      const db = open.result;
      const tx = db.transaction("cities", "readwrite");
      const store = tx.objectStore("cities");
      store.put({ name: "Lima", pop: 10 });
      store.put({ name: "Oslo", pop: 1 });
      store.put({ name: "Accra", pop: 3 });
      tx.oncomplete = () => {
        const request = db.transaction("cities").objectStore("cities").getAll();
        request.onsuccess = () => console.log(request.result.map((c) => c.name).join(", "));
      };
    };
   """,
   "tests": [{"name": "Prints the cities in key order", "kind": "output", "expect": ["Accra, Lima, Oslo"]}, {"name": "Uses getAll", "kind": "check", "code": r"return /getAll\(/.test(__jspa.source)", "expectText": "a getAll request"}]},
  {"type": "C", "slug": "notes-repository", "title": "A notes repository", "objective": "Hide IndexedDB behind a small async API.", "env": "dom",
   "html": """
    <p>Notes repository</p>
   """,
   "starter": """
    // Advanced (previews Lessons 78-79). You may use this helper:
    const done = (r) => new Promise((ok, fail) => { r.onsuccess = () => ok(r.result); r.onerror = () => fail(r.error); });
    // Write createNotesRepo() -> Promise of { add(note), byTag(tag), remove(id) }
    // Database "repo", version 1, store "notes" (keyPath "id", autoIncrement)
    // with an index "byTag" on "tag". add resolves with the new id.
    // Then: add three notes (two tagged "work"), log the texts tagged "work"
    // joined with ", ", remove the first work note, and log the count again.
   """,
   "instructions": ["Write `createNotesRepo()` that opens the database and resolves with `{ add, byTag, remove }`.", "Add `Plan sprint` (work), `Buy bread` (home) and `Email Li` (work); log the work texts joined with `, `; remove the first work note by its id; log the number of work notes.", "Press **Run Tests**."],
   "sampleInput": "three notes", "expectedOutput": "Plan sprint, Email Li\n1",
   "hints": ["Reuse a done(request) helper.", "store.createIndex(\"byTag\", \"tag\") inside onupgradeneeded.", "byTag: done(tx.objectStore(\"notes\").index(\"byTag\").getAll(tag))"],
   "solution": """
    const done = (r) => new Promise((ok, fail) => { r.onsuccess = () => ok(r.result); r.onerror = () => fail(r.error); });
    async function createNotesRepo() {
      const open = indexedDB.open("repo", 1);
      open.onupgradeneeded = () => {
        const store = open.result.createObjectStore("notes", { keyPath: "id", autoIncrement: true });
        store.createIndex("byTag", "tag");
      };
      const db = await done(open);
      const store = (mode) => db.transaction("notes", mode).objectStore("notes");
      return {
        add: (note) => done(store("readwrite").add(note)),
        byTag: (tag) => done(store("readonly").index("byTag").getAll(tag)),
        remove: (id) => done(store("readwrite").delete(id))
      };
    }
    async function main() {
      const repo = await createNotesRepo();
      const first = await repo.add({ text: "Plan sprint", tag: "work" });
      await repo.add({ text: "Buy bread", tag: "home" });
      await repo.add({ text: "Email Li", tag: "work" });
      console.log((await repo.byTag("work")).map((n) => n.text).join(", "));
      await repo.remove(first);
      console.log((await repo.byTag("work")).length);
    }
    main();
   """,
   "tests": [{"name": "Prints the work notes, then 1", "kind": "output", "expect": ["Plan sprint, Email Li", "1"]}, {"name": "Uses an index", "kind": "check", "code": r"return /createIndex\(/.test(__jspa.source) && /\.index\(/.test(__jspa.source)", "expectText": "createIndex and index()"}]}
 ],
 "prediction": {"code": "const open = indexedDB.open(\"p\", 1);\nopen.onupgradeneeded = () => open.result.createObjectStore(\"s\", { autoIncrement: true });\nopen.onsuccess = () => {\n  const store = open.result.transaction(\"s\", \"readwrite\").objectStore(\"s\");\n  const a = store.add(\"x\");\n  const b = store.add(\"y\");\n  b.onsuccess = () => console.log(a.result, b.result);\n};\nconsole.log(\"opening\");\n", "question": "What is printed?", "options": ["1 2, then opening", "opening, then 1 2", "opening, then 0 1", "opening only"], "answer": 1, "explanation": "Requests are asynchronous, so the synchronous log runs first. Generated keys start at 1."},
 "debugging": "debug-070",
 "scenario": {"title": "Offline-first apps", "text": "A field-inspection app stores thousands of inspection records and photos in IndexedDB so inspectors can work without signal. When the connection returns, a sync step uploads new records. Settings such as the theme still use localStorage.", "code": "const choose = (size, structured) => size > 1000 || structured ? \"IndexedDB\" : \"localStorage\";\nconsole.log(choose(10, false), choose(5000, true));\n"},
 "quiz": [
  Q("q-070-1", "Concept", "When can you create object stores?", ["Any time", "Only in onupgradeneeded", "Only in onsuccess", "Only in a readonly transaction"], 1, ["Structure changes are restricted.", "Correct.", "Too late.", "No."]),
  Q("q-070-2", "Concept", "What is the default transaction mode?", ["readwrite", "readonly", "versionchange", "none"], 1, ["Must be requested.", "Correct.", "Only during upgrades.", "There is a default."]),
  Q("q-070-3", "Predict the output", "A request's onsuccess logs \"A\", and the next line after the request logs \"B\". What order appears?", ["A B", "B A", "A only", "B only"], 1, ["Requests are asynchronous.", "Correct.", "B runs.", "A runs later."]),
  Q("q-070-4", "Identify the bug", "Why does the second request fail with TransactionInactiveError?", ["The transaction committed while awaiting the network", "put is not allowed", "The store name is wrong", "await is not allowed"], 0, ["Correct: do unrelated async work outside the transaction.", "It is allowed.", "Not shown.", "It is allowed, but not for unrelated work."], 'const store = db.transaction("s", "readwrite").objectStore("s");\nconst data = await fetch(url).then((r) => r.json());\nstore.put(data);'),
  Q("q-070-5", "Concept", "What does an index let you do?", ["Encrypt records", "Look up records by a property other than the key", "Increase storage quota", "Sort strings"], 1, ["No.", "Correct.", "No.", "Not its purpose."]),
  Q("q-070-6", "Compare two solutions", "An app stores 20,000 product records for offline search. Which storage fits?", ["localStorage with one JSON string", "IndexedDB with an index on the search field", "Cookies", "sessionStorage"], 1, ["Synchronous, small quota, must parse everything.", "Correct.", "Tiny and sent with requests.", "Lost when the tab closes."])
 ],
 "summary": ["IndexedDB stores structured data in the browser, asynchronously.", "Stores and indexes are created in onupgradeneeded.", "All work happens in transactions; readwrite must be requested.", "Wrap requests in promises to use async/await."],
 "relatedProject": "project-09", "next": "lesson-071",
 "prompts": PR("IndexedDB", "Explain IndexedDB databases, object stores, transactions and indexes with a small notes example.", "Give me six IndexedDB snippets and ask what each logs and in which order.", "My IndexedDB put throws ReadOnlyError.", "Create three IndexedDB exercises using a promise wrapper, with exact expected output.", "Review my IndexedDB code for transaction mistakes and missing error handling.")
}
D70 = {"id": "debug-070", "slug": "count-before-save", "lesson": "lesson-070", "level": 3, "category": "Asynchronous requests", "title": "The count is always one behind", "env": "dom",
 "html": """
  <p id="count"></p>
 """,
 "problem": "After saving a task, the app shows the number of tasks, but the number never includes the task that was just saved.",
 "reproduce": ["Press **Run Code**.", "Log when the put finishes and when the count is read.", "Ask which request runs first."],
 "expected": "Tasks: 1", "actual": "Tasks: 0",
 "broken": """
  const done = (r) => new Promise((ok, fail) => { r.onsuccess = () => ok(r.result); r.onerror = () => fail(r.error); });
  let shown = null;
  async function main() {
    const open = indexedDB.open("tasks", 1);
    open.onupgradeneeded = () => open.result.createObjectStore("tasks", { autoIncrement: true });
    const db = await done(open);
    const store = () => db.transaction("tasks", "readwrite").objectStore("tasks");
    const countPromise = done(store().count());
    done(store().add({ title: "Write report" }));
    shown = await countPromise;
    console.log("Tasks: " + shown);
  }
  main();
 """,
 "fixed": """
  const done = (r) => new Promise((ok, fail) => { r.onsuccess = () => ok(r.result); r.onerror = () => fail(r.error); });
  let shown = null;
  async function main() {
    const open = indexedDB.open("tasks", 1);
    open.onupgradeneeded = () => open.result.createObjectStore("tasks", { autoIncrement: true });
    const db = await done(open);
    const store = () => db.transaction("tasks", "readwrite").objectStore("tasks");
    await done(store().add({ title: "Write report" }));
    shown = await done(store().count());
    console.log("Tasks: " + shown);
  }
  main();
 """,
 "hints": ["Which request was made first?", "The count was requested before the add and the add was not awaited.", "Await the add, then request the count."],
 "tests": [{"name": "Prints Tasks: 1", "kind": "output", "expect": ["Tasks: 1"]}],
 "rootCause": "The count request was started before the add and the add was never awaited, so the count reflected the store before the new task was saved.",
 "prevention": ["Await each write before reading data that depends on it.", "Start requests in the order you need their effects.", "Keep related reads and writes in one transaction when they must see each other."]}

if __name__ == "__main__":
    for L in (L66, L67, L68, L69, L70): write_lesson(L)
    for D in (D66, D67, D68, D69, D70): write_debug(D)
    print("module 14 written")
