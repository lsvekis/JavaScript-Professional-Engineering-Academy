"""Module 12 · Events and User Interaction (Lessons 56–60)."""
from authoring import write_lesson, write_debug
from module_02 import Q
from lv2 import PR
from lv3 import DEX

# ------------------------------------------------------------------ Lesson 56
L56 = {
 "number": 56,
 "openingQuestion": "A page sits still until someone clicks, types or scrolls. How does your code find out that it happened?",
 "objective": "Attach event listeners with addEventListener, respond to clicks and key presses, and remove listeners you no longer need.",
 "prerequisites": ["lesson-055", "lesson-046"], "estimatedMinutes": 40, "skills": ["events", "event-listeners"],
 "starter": {"code": "const button = document.querySelector(\"#hello\");\nbutton.addEventListener(\"click\", () => {\n  console.log(\"Hello!\");\n});\nbutton.click();\nbutton.click();\n",
  "html": "<button id=\"hello\" type=\"button\">Say hello</button>\n",
  "note": "addEventListener stores a function and the browser calls it every time the event happens. Here click() fires the event from code so you can see it in the console; in the preview you can click the button yourself."},
 "beginner": [
  "An **event** is a signal that something happened: a click, a key press, text typed into a field, a page finishing loading.",
  "`element.addEventListener(\"click\", handler)` asks the browser to call `handler` every time that element is clicked. The function is called a **listener** or **handler**.",
  "You pass the function itself, without calling it: `addEventListener(\"click\", save)`, not `addEventListener(\"click\", save())`.",
  "The same element can have many listeners, and the same function can listen on many elements. `removeEventListener` with the same function stops listening."
 ],
 "professional": [
  "Prefer `addEventListener` over `onclick = ...` properties: properties hold only one handler, so a second assignment silently replaces the first.",
  "Removing a listener needs the same function reference. An inline arrow function cannot be removed later, so keep a named reference when you plan to remove it, or pass `{ once: true }`.",
  "An `AbortController` signal (`{ signal }`) removes every listener registered with it in one `abort()` call, which is the cleanest teardown for components.",
  "`element.click()` and `dispatchEvent(new Event(\"input\"))` fire events from code. Tests use them to simulate users; listeners run synchronously during dispatch."
 ],
 "definitions": [
  {"term": "Event", "definition": "A signal from the browser that something happened, such as a click or a key press."},
  {"term": "Event listener", "definition": "A function registered with addEventListener that runs when a given event happens on an element."},
  {"term": "Event type", "definition": "The name of an event, such as \"click\", \"input\" or \"keydown\"."},
  {"term": "removeEventListener", "definition": "Stops a listener; it needs the same event type and the same function reference that was added."},
  {"term": "once option", "definition": "{ once: true } makes a listener remove itself after it runs one time."}
 ],
 "visual": {"object": "object-040", "title": "Event listener laboratory", "caption": "Attach, trigger and remove listeners on a live preview and watch which handlers run, in order."},
 "examples": [
  DEX("counter-button", "A click counter", "Each click runs the listener, which updates a variable and the page.", """
    <button id="add" type="button">Add one</button>
    <p id="count">0</p>
   """, """
    const button = document.querySelector("#add");
    const output = document.querySelector("#count");
    let count = 0;
    button.addEventListener("click", () => {
      count++;
      output.textContent = count;
    });
    button.click();
    button.click();
    button.click();
    console.log(output.textContent);
   """, ["3"], ["Writing addEventListener(\"click\", update()) which calls update once immediately and registers undefined."], "Add a Reset button that sets the count back to 0.", ["addEventListener", "click"], "click handling", "counter", api="EventTarget.addEventListener", preview="A button and a paragraph showing 3"),
  DEX("two-listeners", "Two listeners on one button", "Listeners run in the order they were added, and both run.", """
    <button id="save" type="button">Save</button>
   """, """
    const save = document.querySelector("#save");
    save.addEventListener("click", () => console.log("validate"));
    save.addEventListener("click", () => console.log("store"));
    save.onclick = () => console.log("property A");
    save.onclick = () => console.log("property B");
    save.click();
   """, ["validate", "store", "property B"], ["Using the onclick property in two places and losing the first handler."], "Swap the order of the two addEventListener calls and predict the output.", ["multiple listeners", "onclick"], "click handling", "editor", api="EventTarget.addEventListener"),
  DEX("remove-listener", "Removing a listener", "removeEventListener needs the same function, so give it a name.", """
    <button id="tip" type="button">Show tip</button>
   """, """
    const tip = document.querySelector("#tip");
    function showTip() {
      console.log("Tip: press / to search");
    }
    tip.addEventListener("click", showTip);
    tip.click();
    tip.removeEventListener("click", showTip);
    tip.click();
    console.log("done");
   """, ["Tip: press / to search", "done"], ["Calling removeEventListener with a new arrow function, which never matches the one that was added."], "Use { once: true } instead of removeEventListener.", ["removeEventListener", "function references"], "listener cleanup", "onboarding tips", difficulty="intermediate", api="EventTarget.removeEventListener"),
  DEX("keyboard", "Responding to keys", "keydown listeners receive the key that was pressed.", """
    <input id="search" placeholder="Search">
   """, """
    const search = document.querySelector("#search");
    search.addEventListener("keydown", (event) => {
      if (event.key === "Enter") console.log("Search for:", search.value);
      if (event.key === "Escape") {
        search.value = "";
        console.log("Cleared");
      }
    });
    search.value = "lamps";
    search.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter" }));
    search.dispatchEvent(new KeyboardEvent("keydown", { key: "Escape" }));
    console.log(JSON.stringify(search.value));
   """, ["Search for: lamps", "Cleared", "\"\""], ["Comparing event.key with \"enter\"; key names are case-sensitive (\"Enter\")."], "Also handle the ArrowDown key.", ["keydown", "event.key"], "keyboard shortcuts", "search box", difficulty="intermediate", api="KeyboardEvent.key")
 ],
 "exercises": [
  {"type": "A", "slug": "pass-the-function", "title": "Pass the function, do not call it", "objective": "Register a handler correctly.", "env": "dom",
   "html": """
    <button id="like" type="button">Like</button>
    <span id="likes">0</span>
   """,
   "starter": """
    let likes = 0;
    function addLike() {
      likes++;
      document.querySelector("#likes").textContent = likes;
    }
    document.querySelector("#like").addEventListener("click", addLike());
    document.querySelector("#like").click();
    document.querySelector("#like").click();
    console.log(likes);
   """,
   "prediction": {"question": "What happens with the starter?", "options": ["It prints 2", "addLike runs once immediately, then the clicks do nothing, so it prints 1", "It prints 0", "It throws a SyntaxError"], "answer": 1, "explanation": "addLike() runs while registering and returns undefined, so no listener is registered and the clicks change nothing."},
   "instructions": ["Predict, then run.", "Fix the registration so each click adds a like and the program prints 2.", "Press **Run Tests**."],
   "sampleInput": "two clicks", "expectedOutput": "2",
   "hints": ["Look at the parentheses after addLike.", "addEventListener needs the function itself.", "addEventListener(\"click\", addLike)"],
   "solution": """
    let likes = 0;
    function addLike() {
      likes++;
      document.querySelector("#likes").textContent = likes;
    }
    document.querySelector("#like").addEventListener("click", addLike);
    document.querySelector("#like").click();
    document.querySelector("#like").click();
    console.log(likes);
   """,
   "tests": [{"name": "Prints 2", "kind": "output", "expect": ["2"]}, {"name": "The page shows 2", "kind": "value", "expr": "document.querySelector(\"#likes\").textContent", "expect": "2"}]},
  {"type": "B", "slug": "toggle-menu", "title": "Toggle a menu", "objective": "Show and hide an element on click.", "env": "dom",
   "html": """
    <button id="menu-button" type="button" aria-expanded="false">Menu</button>
    <ul id="menu" hidden>
      <li>Profile</li>
      <li>Sign out</li>
    </ul>
   """,
   "starter": """
    const button = document.querySelector("#menu-button");
    const menu = document.querySelector("#menu");
    // TODO: on click, toggle menu.hidden and set aria-expanded to "true" or "false"
    button.click();
    console.log(menu.hidden, button.getAttribute("aria-expanded"));
   """,
   "instructions": ["Add a click listener to the button.", "Each click flips `menu.hidden` and sets `aria-expanded` to `\"true\"` when the menu is shown and `\"false\"` when hidden.", "Press **Run Tests**."],
   "sampleInput": "one click", "expectedOutput": "false true",
   "hints": ["menu.hidden = !menu.hidden flips it.", "The menu is expanded when it is not hidden.", "button.setAttribute(\"aria-expanded\", String(!menu.hidden));"],
   "solution": """
    const button = document.querySelector("#menu-button");
    const menu = document.querySelector("#menu");
    button.addEventListener("click", () => {
      menu.hidden = !menu.hidden;
      button.setAttribute("aria-expanded", String(!menu.hidden));
    });
    button.click();
    console.log(menu.hidden, button.getAttribute("aria-expanded"));
   """,
   "tests": [{"name": "One click opens the menu", "kind": "output", "expect": ["false true"]}, {"name": "A second click closes it", "kind": "value", "expr": "(button.click(), [menu.hidden, button.getAttribute(\"aria-expanded\")])", "expect": [True, "false"]}]},
  {"type": "C", "slug": "one-time-banner", "title": "Dismiss once", "objective": "Run a listener a single time.", "env": "dom",
   "html": """
    <div id="banner">New: dark mode is here! <button id="close" type="button">Close</button></div>
    <p id="log"></p>
   """,
   "starter": """
    // When #close is clicked: remove #banner and log "Banner closed".
    // The handler must run only once, even if close is clicked again.
   """,
   "instructions": ["Make a click on `#close` remove the banner and log `Banner closed`.", "The listener must only ever run once (use `{ once: true }` or remove it).", "Click the button twice in your code to show it, then press **Run Tests**."],
   "sampleInput": "two clicks", "expectedOutput": "Banner closed",
   "hints": ["element.remove() takes an element out of the page.", "addEventListener takes a third argument with options.", "close.addEventListener(\"click\", handler, { once: true })"],
   "solution": """
    const close = document.querySelector("#close");
    close.addEventListener("click", () => {
      document.querySelector("#banner").remove();
      console.log("Banner closed");
    }, { once: true });
    close.click();
    close.click();
   """,
   "tests": [{"name": "Logs once after two clicks", "kind": "output", "expect": ["Banner closed"]}, {"name": "The banner is gone", "kind": "value", "expr": "document.querySelector(\"#banner\")", "expect": None}]}
 ],
 "prediction": {"code": "// HTML: <button id=\"b\">Go</button>\nconst b = document.getElementById(\"b\");\nfunction go() { console.log(\"go\"); }\nb.addEventListener(\"click\", go);\nb.addEventListener(\"click\", go);\nb.click();\n", "question": "How many times is go printed?", "options": ["0", "1", "2", "It throws"], "answer": 1, "explanation": "Adding the same function for the same event type twice is ignored the second time, so it runs once."},
 "debugging": "debug-056",
 "scenario": {"title": "Keyboard shortcuts in a web app", "text": "An email app listens for keydown on the document. Pressing c opens a new message, / focuses search, and Escape closes dialogs. One listener checks event.key and calls the right function.", "code": "const shortcuts = { c: \"compose\", \"/\": \"search\", Escape: \"close\" };\nfor (const key of [\"c\", \"/\", \"x\"]) console.log(key, \"->\", shortcuts[key] ?? \"ignored\");\n"},
 "quiz": [
  Q("q-056-1", "Concept", "What does addEventListener do?", ["Runs a function immediately", "Registers a function to run when an event happens", "Creates a new button", "Fires a click event"], 1, ["It only registers.", "Correct.", "It creates nothing.", "click() fires an event."]),
  Q("q-056-2", "Identify the bug", "Why does nothing happen when the button is clicked?", ["save() is called once and its result (undefined) is registered", "click is the wrong event name", "Buttons cannot have listeners", "The function must be async"], 0, ["Correct: pass save, not save().", "click is correct.", "They can.", "Not required."], 'button.addEventListener("click", save());'),
  Q("q-056-3", "Predict the output", "What is printed?", ["A then B", "B only", "A only", "Nothing"], 1, ["The second assignment replaced the first.", "Correct: onclick holds one handler.", "It was replaced.", "B runs."], 'btn.onclick = () => console.log("A");\nbtn.onclick = () => console.log("B");\nbtn.click();'),
  Q("q-056-4", "Concept", "Why does this removeEventListener call not work?", ["The arrow function is a new function, not the one that was added", "removeEventListener does not exist", "It needs a third argument", "click listeners cannot be removed"], 0, ["Correct.", "It exists.", "Not required here.", "They can."], 'el.addEventListener("click", () => go());\nel.removeEventListener("click", () => go());'),
  Q("q-056-5", "Concept", "Which option makes a listener run at most once?", ["{ single: true }", "{ once: true }", "{ capture: true }", "{ passive: true }"], 1, ["No such option.", "Correct.", "Changes the phase.", "Promises not to call preventDefault."]),
  Q("q-056-6", "Compare two solutions", "Which is better for a component that may be removed later?", ["Inline anonymous listeners everywhere", "Listeners registered with an AbortController signal, aborted on teardown", "onclick properties", "Never removing listeners"], 1, ["Cannot be removed.", "Correct: one abort removes them all.", "Only one per element.", "Leaks work and memory."])
 ],
 "summary": ["Events tell your code that something happened.", "addEventListener registers a function; pass it without calling it.", "Several listeners can run for one event, in registration order.", "Remove listeners with the same function reference, { once: true } or an AbortController."],
 "relatedProject": "project-09", "next": "lesson-057",
 "prompts": PR("event listeners", "Explain addEventListener and removeEventListener with a small HTML page and buttons.", "Give me six short listener programs that use click() and ask what each prints.", "My click handler runs once when the page loads and never again.", "Create three exercises with buttons and keyboard events, each with exact expected output.", "Review my event listener code for listeners that can never be removed or that replace each other.")
}
D56 = {"id": "debug-056", "slug": "listener-never-removed", "lesson": "lesson-056", "level": 3, "category": "Listener cleanup", "title": "Pausing the game does not stop the keys", "env": "dom",
 "html": """
  <button id="pause" type="button">Pause</button>
  <p id="score">0</p>
 """,
 "problem": "Pressing Space should add a point until Pause is clicked. After pausing, Space still adds points.",
 "reproduce": ["Press **Run Code**.", "Look at the score after the pause.", "Compare the function passed to addEventListener with the one passed to removeEventListener."],
 "expected": "Score: 1", "actual": "Score: 2",
 "broken": """
  let score = 0;
  document.addEventListener("keydown", (e) => {
    if (e.key === " ") score++;
  });
  document.querySelector("#pause").addEventListener("click", () => {
    document.removeEventListener("keydown", (e) => {
      if (e.key === " ") score++;
    });
  });
  document.dispatchEvent(new KeyboardEvent("keydown", { key: " " }));
  document.querySelector("#pause").click();
  document.dispatchEvent(new KeyboardEvent("keydown", { key: " " }));
  console.log("Score: " + score);
 """,
 "fixed": """
  let score = 0;
  function onKey(e) {
    if (e.key === " ") score++;
  }
  document.addEventListener("keydown", onKey);
  document.querySelector("#pause").addEventListener("click", () => {
    document.removeEventListener("keydown", onKey);
  });
  document.dispatchEvent(new KeyboardEvent("keydown", { key: " " }));
  document.querySelector("#pause").click();
  document.dispatchEvent(new KeyboardEvent("keydown", { key: " " }));
  console.log("Score: " + score);
 """,
 "hints": ["Are the two arrow functions the same function?", "Two functions with identical code are still different objects.", "Give the listener a name and pass that name to both calls."],
 "tests": [{"name": "Prints Score: 1", "kind": "output", "expect": ["Score: 1"]}, {"name": "score is 1", "kind": "value", "expr": "score", "expect": 1}],
 "rootCause": "removeEventListener received a new arrow function. It looks the same but is a different object, so nothing was removed.",
 "prevention": ["Keep a named reference to any listener you will remove.", "Use { once: true } for one-shot handlers.", "Use an AbortController signal to remove a group of listeners."]}

# ------------------------------------------------------------------ Lesson 57
L57 = {
 "number": 57,
 "openingQuestion": "A listener knows that a click happened. How does it find out where, on what, and with which keys held down?",
 "objective": "Read the event object (type, target, currentTarget, key, modifier keys) and stop default browser behaviour with preventDefault.",
 "prerequisites": ["lesson-056"], "estimatedMinutes": 40, "skills": ["events", "event-object"],
 "starter": {"code": "const link = document.querySelector(\"#docs\");\nlink.addEventListener(\"click\", (event) => {\n  event.preventDefault();\n  console.log(event.type, event.target.id, event.defaultPrevented);\n});\nlink.click();\n",
  "html": "<a id=\"docs\" href=\"#help\">Read the docs</a>\n",
  "note": "Every listener receives an event object describing what happened. preventDefault stops the browser's own action, here following the link."},
 "beginner": [
  "The browser passes an **event object** as the first argument to every listener. Name it `event` (or `e`) and read its properties.",
  "`event.type` is the event name, `event.target` is the element where the event started, and `event.key` tells you which key was pressed.",
  "`event.shiftKey`, `event.ctrlKey`, `event.altKey` and `event.metaKey` are `true` while those keys are held, so you can build shortcuts such as Ctrl+S.",
  "`event.preventDefault()` cancels the browser's normal action: following a link, submitting a form, or typing a character."
 ],
 "professional": [
  "`event.target` is the innermost element that was clicked; `event.currentTarget` is the element whose listener is running. They differ when you click a child inside the listening element.",
  "`currentTarget` is only set while the event is being dispatched. Logging the event later shows `currentTarget: null`, which surprises people reading it in DevTools.",
  "`defaultPrevented` reports whether some listener cancelled the default action; `cancelable` says whether it can be cancelled at all (for example, scroll events cannot).",
  "Use `event.key` for the character or key name (\"a\", \"Enter\", \"ArrowUp\") and `event.code` for the physical key (\"KeyA\"), which matters for games on different keyboard layouts."
 ],
 "definitions": [
  {"term": "Event object", "definition": "The object passed to a listener describing the event: its type, target and details."},
  {"term": "event.target", "definition": "The element where the event started, such as the exact element that was clicked."},
  {"term": "event.currentTarget", "definition": "The element whose listener is currently running."},
  {"term": "preventDefault", "definition": "A method that cancels the browser's default action for the event."},
  {"term": "Modifier key", "definition": "Shift, Ctrl, Alt or Meta, reported by shiftKey, ctrlKey, altKey and metaKey."}
 ],
 "visual": {"object": "object-040", "title": "Event listener laboratory", "caption": "Trigger clicks and key presses on a live preview and read the properties of each event object."},
 "examples": [
  DEX("target-vs-current", "target and currentTarget", "Clicking a child inside the listening element makes the two differ.", """
    <div id="card">
      <h3>Desk lamp</h3>
      <button id="buy" type="button">Buy</button>
    </div>
   """, """
    const card = document.querySelector("#card");
    card.addEventListener("click", (event) => {
      console.log("target:", event.target.tagName, "current:", event.currentTarget.id);
    });
    document.querySelector("#buy").click();
    card.click();
   """, ["target: BUTTON current: card", "target: DIV current: card"], ["Using event.target when you meant the element that has the listener."], "Click the h3 from code and predict the output.", ["event.target", "currentTarget"], "event objects", "product card", api="Event.currentTarget"),
  DEX("shortcut", "A Ctrl+S shortcut", "Modifier flags combine with event.key to make shortcuts.", """
    <textarea id="notes">Draft</textarea>
   """, """
    const notes = document.querySelector("#notes");
    notes.addEventListener("keydown", (event) => {
      if (event.ctrlKey && event.key === "s") {
        event.preventDefault();
        console.log("Saved:", notes.value);
      }
    });
    const press = (init) => notes.dispatchEvent(new KeyboardEvent("keydown", { cancelable: true, ...init }));
    press({ key: "s" });
    press({ key: "s", ctrlKey: true });
   """, ["Saved: Draft"], ["Forgetting preventDefault, so the browser's own Save dialog opens too."], "Also accept metaKey for Mac users.", ["modifier keys", "preventDefault"], "keyboard shortcuts", "notes app", difficulty="intermediate", api="KeyboardEvent.ctrlKey"),
  DEX("prevent-link", "Cancelling a link", "preventDefault keeps the page where it is and lets JavaScript decide.", """
    <a id="delete" href="/delete?id=7">Delete</a>
   """, """
    const link = document.querySelector("#delete");
    link.addEventListener("click", (event) => {
      event.preventDefault();
      console.log("Ask before deleting", link.getAttribute("href"));
    });
    const ev = new MouseEvent("click", { cancelable: true });
    const notCancelled = link.dispatchEvent(ev);
    console.log(notCancelled, ev.defaultPrevented);
   """, ["Ask before deleting /delete?id=7", "false true"], ["Returning false from an addEventListener handler and expecting it to cancel the action; only preventDefault does."], "Only cancel when a checkbox named confirm is unchecked.", ["preventDefault", "defaultPrevented"], "default actions", "admin panel", difficulty="intermediate", api="Event.preventDefault"),
  DEX("event-log", "Reading event details", "A single handler can serve several event types by checking event.type.", """
    <input id="name" value="Ada">
   """, """
    const input = document.querySelector("#name");
    const log = (event) => console.log(event.type, event.target.value);
    for (const type of ["focus", "input", "blur"]) input.addEventListener(type, log);
    input.dispatchEvent(new FocusEvent("focus"));
    input.value = "Ada L";
    input.dispatchEvent(new Event("input"));
    input.dispatchEvent(new FocusEvent("blur"));
   """, ["focus Ada", "input Ada L", "blur Ada L"], ["Writing three nearly identical handlers instead of one that reads event.type."], "Count how many input events happen.", ["event.type", "shared handlers"], "event objects", "profile form", api="Event.type")
 ],
 "exercises": [
  {"type": "A", "slug": "which-button", "title": "Which button was clicked?", "objective": "Use currentTarget instead of a shared variable.", "env": "dom",
   "html": """
    <button class="size" type="button" data-size="S">Small</button>
    <button class="size" type="button" data-size="M">Medium</button>
    <button class="size" type="button" data-size="L">Large</button>
   """,
   "starter": """
    const buttons = document.querySelectorAll(".size");
    let chosen = "";
    for (const button of buttons) {
      button.addEventListener("click", () => {
        chosen = buttons[0].dataset.size;
      });
    }
    buttons[2].click();
    console.log("Size:", chosen);
   """,
   "prediction": {"question": "What does the starter print after clicking Large?", "options": ["Size: L", "Size: S", "Size: ", "It throws"], "answer": 1, "explanation": "The handler always reads the first button, so every click picks S."},
   "instructions": ["Predict, then run.", "Make the handler read the size of the button that was actually clicked.", "Press **Run Tests**."],
   "sampleInput": "click Large", "expectedOutput": "Size: L",
   "hints": ["The listener receives an event object.", "event.currentTarget is the button whose listener is running.", "chosen = event.currentTarget.dataset.size;"],
   "solution": """
    const buttons = document.querySelectorAll(".size");
    let chosen = "";
    for (const button of buttons) {
      button.addEventListener("click", (event) => {
        chosen = event.currentTarget.dataset.size;
      });
    }
    buttons[2].click();
    console.log("Size:", chosen);
   """,
   "tests": [{"name": "Prints Size: L", "kind": "output", "expect": ["Size: L"]}, {"name": "Medium works too", "kind": "value", "expr": "(buttons[1].click(), chosen)", "expect": "M"}]},
  {"type": "B", "slug": "arrow-keys", "title": "Move with the arrow keys", "objective": "Branch on event.key.", "env": "dom",
   "html": """
    <p id="pos">0</p>
   """,
   "starter": """
    let x = 0;
    document.addEventListener("keydown", (event) => {
      // TODO: ArrowRight adds 1, ArrowLeft subtracts 1, other keys do nothing
      document.querySelector("#pos").textContent = x;
    });
    for (const key of ["ArrowRight", "ArrowRight", "a", "ArrowLeft", "ArrowRight"]) {
      document.dispatchEvent(new KeyboardEvent("keydown", { key }));
    }
    console.log("x =", x);
   """,
   "instructions": ["Inside the listener, add 1 to x for `ArrowRight` and subtract 1 for `ArrowLeft`.", "Ignore every other key.", "Press **Run Tests**."],
   "sampleInput": "Right, Right, a, Left, Right", "expectedOutput": "x = 2",
   "hints": ["Compare event.key with the exact key names.", "Use if / else if.", "if (event.key === \"ArrowRight\") x++;"],
   "solution": """
    let x = 0;
    document.addEventListener("keydown", (event) => {
      if (event.key === "ArrowRight") x++;
      else if (event.key === "ArrowLeft") x--;
      document.querySelector("#pos").textContent = x;
    });
    for (const key of ["ArrowRight", "ArrowRight", "a", "ArrowLeft", "ArrowRight"]) {
      document.dispatchEvent(new KeyboardEvent("keydown", { key }));
    }
    console.log("x =", x);
   """,
   "tests": [{"name": "Prints x = 2", "kind": "output", "expect": ["x = 2"]}, {"name": "The page shows 2", "kind": "value", "expr": "document.querySelector(\"#pos\").textContent", "expect": "2"}]},
  {"type": "C", "slug": "confirm-links", "title": "Confirm external links", "objective": "Cancel a default action conditionally.", "env": "dom",
   "html": """
    <a id="home" href="/home">Home</a>
    <a id="ext" href="https://example.com" data-external>Example</a>
   """,
   "starter": """
    // Write guard(link): it adds a click listener that cancels the click
    // (preventDefault) only for links with a data-external attribute,
    // and logs "Blocked: <href>" when it does.
   """,
   "instructions": ["Write `guard(link)`, which adds a click listener to the link.", "If the link has a `data-external` attribute, call `preventDefault()` and log `Blocked: ` followed by its href attribute.", "Guard both links, click each from code with a cancelable MouseEvent, then press **Run Tests**."],
   "sampleInput": "click Home, click Example", "expectedOutput": "Blocked: https://example.com",
   "hints": ["link.hasAttribute(\"data-external\")", "Create events with new MouseEvent(\"click\", { cancelable: true }).", "Only call preventDefault inside the if."],
   "solution": """
    function guard(link) {
      link.addEventListener("click", (event) => {
        if (link.hasAttribute("data-external")) {
          event.preventDefault();
          console.log("Blocked: " + link.getAttribute("href"));
        }
      });
    }
    const home = document.querySelector("#home");
    const ext = document.querySelector("#ext");
    guard(home);
    guard(ext);
    ext.dispatchEvent(new MouseEvent("click", { cancelable: true }));
   """,
   "tests": [{"name": "Prints the blocked link", "kind": "output", "expect": ["Blocked: https://example.com"]}, {"name": "Internal links are not cancelled", "kind": "value", "expr": "(() => { const a = document.createElement(\"a\"); a.href = \"#x\"; guard(a); const e = new MouseEvent(\"click\", { cancelable: true }); a.dispatchEvent(e); return e.defaultPrevented; })()", "expect": False}]}
 ],
 "prediction": {"code": "// HTML: <ul id=\"list\"><li id=\"a\">A</li></ul>\nconst list = document.getElementById(\"list\");\nlist.addEventListener(\"click\", (e) => {\n  console.log(e.target.id, e.currentTarget.id);\n});\ndocument.getElementById(\"a\").click();\n", "question": "What is printed?", "options": ["list list", "a a", "a list", "list a"], "answer": 2, "explanation": "The click started on the li (target a) and the listener running belongs to the ul (currentTarget list)."},
 "debugging": "debug-057",
 "scenario": {"title": "Keyboard-friendly editors", "text": "A code editor in the browser cancels Tab's default focus change and inserts spaces instead, and uses Ctrl or Cmd plus S to save without opening the browser's own dialog. Both read the event object and call preventDefault only for those keys.", "code": "const handled = (e) => e.key === \"Tab\" || ((e.ctrlKey || e.metaKey) && e.key === \"s\");\nconsole.log(handled({ key: \"Tab\" }), handled({ key: \"s\", metaKey: true }), handled({ key: \"s\" }));\n"},
 "quiz": [
  Q("q-057-1", "Concept", "What is event.target?", ["The element whose listener is running", "The element where the event started", "The document", "The previous element"], 1, ["That is currentTarget.", "Correct.", "Only for document events.", "Not related."]),
  Q("q-057-2", "Predict the output", "A listener on a ul logs event.currentTarget.tagName. An li inside it is clicked. What is printed?", ["LI", "UL", "BODY", "undefined"], 1, ["That is target.", "Correct.", "The listener is on the ul.", "It is set during dispatch."]),
  Q("q-057-3", "Concept", "What does event.preventDefault() do?", ["Stops other listeners", "Cancels the browser's default action", "Removes the listener", "Stops the event from bubbling"], 1, ["That is stopImmediatePropagation.", "Correct.", "Not related.", "That is stopPropagation."]),
  Q("q-057-4", "Identify the bug", "Why does this shortcut never fire for Ctrl+S?", ["The key name is \"s\", not \"S\", when Shift is not held", "ctrlKey does not exist", "keydown has no key", "The handler must return true"], 0, ["Correct.", "It exists.", "It does.", "Return values do not matter."], 'if (e.ctrlKey && e.key === "S") save();'),
  Q("q-057-5", "Concept", "Which property tells you whether Shift is held?", ["event.shift", "event.shiftKey", "event.modifiers", "event.key === \"Shift\" always"], 1, ["Not a property.", "Correct.", "Not a property.", "Only on the Shift key's own event."]),
  Q("q-057-6", "Compare two solutions", "Three buttons share one handler. Which way of reading the clicked button's data-id is most reliable?", ["A loop variable captured with var", "event.currentTarget.dataset.id", "document.querySelector(\"button\").dataset.id", "this inside an arrow function"], 1, ["var is shared by every handler.", "Correct.", "Always the first button.", "Arrow functions do not get their own this."])
 ],
 "summary": ["Listeners receive an event object.", "target is where the event started; currentTarget is where the listener is.", "key and the modifier flags describe keyboard input.", "preventDefault cancels the browser's default action."],
 "relatedProject": "project-09", "next": "lesson-058",
 "prompts": PR("event objects", "Explain event.target, event.currentTarget, event.key and preventDefault with small HTML examples.", "Give me six event-object puzzles about target and currentTarget and ask what each prints.", "My shared click handler always reads the first button instead of the one that was clicked.", "Create three exercises that use event.key, modifier keys and preventDefault.", "Review my event handlers for confusion between target and currentTarget.")
}
D57 = {"id": "debug-057", "slug": "icon-click-loses-id", "lesson": "lesson-057", "level": 3, "category": "event.target", "title": "Clicking the icon deletes nothing", "env": "dom",
 "html": """
  <button class="delete" type="button" data-id="42"><span class="icon">🗑</span> Delete</button>
 """,
 "problem": "Clicking the trash icon inside the Delete button should delete item 42, but it logs \"Deleting undefined\". Clicking the button's text works.",
 "reproduce": ["Press **Run Code**.", "Log event.target inside the handler.", "Compare target with currentTarget when the span is clicked."],
 "expected": "Deleting 42", "actual": "Deleting undefined",
 "broken": """
  let deleted = null;
  const button = document.querySelector(".delete");
  button.addEventListener("click", (event) => {
    deleted = event.target.dataset.id;
    console.log("Deleting " + deleted);
  });
  document.querySelector(".icon").click();
 """,
 "fixed": """
  let deleted = null;
  const button = document.querySelector(".delete");
  button.addEventListener("click", (event) => {
    deleted = event.currentTarget.dataset.id;
    console.log("Deleting " + deleted);
  });
  document.querySelector(".icon").click();
 """,
 "hints": ["Which element received the click: the button or the span?", "event.target is the span, which has no data-id.", "Read the data from the element that has the listener: event.currentTarget."],
 "tests": [{"name": "Prints Deleting 42", "kind": "output", "expect": ["Deleting 42"]}, {"name": "deleted is \"42\"", "kind": "value", "expr": "deleted", "expect": "42"}],
 "rootCause": "event.target is the innermost element clicked, the span, which has no data-id. The id lives on the button, which is event.currentTarget.",
 "prevention": ["Read data from event.currentTarget when the listener is on the element that holds it.", "With delegation, use event.target.closest(selector).", "Test clicks on child elements, not only on the element itself."]}

# ------------------------------------------------------------------ Lesson 58
L58 = {
 "number": 58,
 "openingQuestion": "You click a button inside a card inside a page. Did you click the button, the card or the page?",
 "objective": "Trace how an event travels through capture, target and bubble phases, and control it with stopPropagation and the capture option.",
 "prerequisites": ["lesson-057"], "estimatedMinutes": 45, "skills": ["events", "event-propagation"],
 "starter": {"code": "for (const id of [\"outer\", \"inner\"]) {\n  document.getElementById(id).addEventListener(\"click\", () => console.log(\"click on\", id));\n}\ndocument.getElementById(\"inner\").click();\n",
  "html": "<div id=\"outer\">\n  <button id=\"inner\" type=\"button\">Click me</button>\n</div>\n",
  "note": "One click on the button runs the button's listener and then the div's listener: the event bubbles up through its ancestors."},
 "beginner": [
  "When you click an element, the event does not stay there. It **bubbles** up to the parent, then the grandparent, all the way to `document` and `window`.",
  "So a listener on a container also hears clicks on everything inside it. That is useful, but it can also trigger handlers you did not expect.",
  "`event.stopPropagation()` stops the event from travelling any further up. Use it sparingly, because other code may rely on hearing the event.",
  "Before bubbling there is a **capture** phase that travels down from the window to the target. Listeners added with `{ capture: true }` run during that trip down."
 ],
 "professional": [
  "The full order is: capture listeners from window down to the target's parent, then listeners on the target itself, then bubble listeners from the parent back up. `event.eventPhase` reports 1 (capture), 2 (at target) or 3 (bubble).",
  "`stopPropagation` stops travel to other elements but lets remaining listeners on the current element run; `stopImmediatePropagation` stops those too.",
  "Not every event bubbles: `focus`, `blur`, `mouseenter` and `mouseleave` do not; use `focusin`/`focusout` or `mouseover`/`mouseout` when you need bubbling versions. `event.bubbles` tells you.",
  "Events created with `new Event(type)` do not bubble unless you pass `{ bubbles: true }`. Forgetting this is a common reason a test's dispatched event never reaches a delegated listener."
 ],
 "definitions": [
  {"term": "Event propagation", "definition": "The path an event travels through the DOM: down in the capture phase and up in the bubble phase."},
  {"term": "Bubbling", "definition": "The phase in which an event travels from the target up through its ancestors."},
  {"term": "Capturing", "definition": "The phase in which an event travels from the window down to the target, before bubbling."},
  {"term": "stopPropagation", "definition": "A method that stops an event from reaching any further elements."},
  {"term": "eventPhase", "definition": "A number showing the current phase: 1 capture, 2 at target, 3 bubble."}
 ],
 "visual": {"object": "object-041", "title": "Event propagation visualizer", "caption": "Click nested boxes and watch the event travel down in capture, reach the target and bubble back up."},
 "examples": [
  DEX("bubble-order", "Bubbling order", "A click on the innermost element is heard by every ancestor, inside out.", """
    <section id="page">
      <article id="card">
        <button id="like" type="button">Like</button>
      </article>
    </section>
   """, """
    for (const id of ["page", "card", "like"]) {
      document.getElementById(id).addEventListener("click", () => console.log(id));
    }
    document.getElementById("like").click();
   """, ["like", "card", "page"], ["Expecting the order to follow when the listeners were added; bubbling order follows the tree."], "Click the card instead and predict the output.", ["bubbling", "event path"], "event propagation", "social feed", api="Event.bubbles"),
  DEX("capture-first", "Capture runs first", "{ capture: true } listeners run on the way down, before bubble listeners.", """
    <div id="outer">
      <button id="btn" type="button">Go</button>
    </div>
   """, """
    const outer = document.getElementById("outer");
    const btn = document.getElementById("btn");
    outer.addEventListener("click", (e) => console.log("outer bubble", e.eventPhase));
    outer.addEventListener("click", (e) => console.log("outer capture", e.eventPhase), { capture: true });
    btn.addEventListener("click", (e) => console.log("button", e.eventPhase));
    btn.click();
   """, ["outer capture 1", "button 2", "outer bubble 3"], ["Thinking capture: true changes the order on the target itself; it only matters for ancestors."], "Add a capture listener on document and predict where it appears.", ["capture", "eventPhase"], "event propagation", "analytics", difficulty="intermediate", api="EventTarget.addEventListener"),
  DEX("stop", "stopPropagation", "Stopping propagation keeps a click inside a dialog from reaching the backdrop.", """
    <div id="backdrop">
      <div id="dialog">
        <button id="ok" type="button">OK</button>
      </div>
    </div>
   """, """
    let open = true;
    document.getElementById("backdrop").addEventListener("click", () => {
      open = false;
      console.log("backdrop: close dialog");
    });
    document.getElementById("dialog").addEventListener("click", (e) => {
      e.stopPropagation();
      console.log("dialog: keep open");
    });
    document.getElementById("ok").click();
    console.log("open:", open);
    document.getElementById("backdrop").click();
    console.log("open:", open);
   """, ["dialog: keep open", "open: true", "backdrop: close dialog", "open: false"], ["Calling stopPropagation in a global handler and breaking other features that listen on document."], "Instead of stopPropagation, check e.target === e.currentTarget on the backdrop.", ["stopPropagation", "modals"], "event propagation", "modal dialog", difficulty="intermediate", api="Event.stopPropagation"),
  DEX("non-bubbling", "Events that do not bubble", "focus does not bubble; focusin does. Synthetic events need bubbles: true.", """
    <form id="form">
      <input id="email">
    </form>
   """, """
    const form = document.getElementById("form");
    const email = document.getElementById("email");
    form.addEventListener("focus", () => console.log("form heard focus"));
    form.addEventListener("focusin", () => console.log("form heard focusin"));
    form.addEventListener("change", () => console.log("form heard change"));
    email.dispatchEvent(new FocusEvent("focus"));
    email.dispatchEvent(new FocusEvent("focusin", { bubbles: true }));
    email.dispatchEvent(new Event("change"));
    email.dispatchEvent(new Event("change", { bubbles: true }));
   """, ["form heard focusin", "form heard change"], ["Dispatching new Event(\"change\") in a test and wondering why the form's listener never runs."], "Log event.bubbles for each event.", ["bubbles", "focusin"], "event propagation", "sign-up form", difficulty="advanced", api="Event.bubbles")
 ],
 "exercises": [
  {"type": "A", "slug": "row-and-button", "title": "The row also opens", "objective": "Stop a click from reaching the row.", "env": "dom",
   "html": """
    <table>
      <tr id="row"><td>Invoice 17</td><td><button id="archive" type="button">Archive</button></td></tr>
    </table>
   """,
   "starter": """
    const actions = [];
    document.getElementById("row").addEventListener("click", () => actions.push("open"));
    document.getElementById("archive").addEventListener("click", () => actions.push("archive"));
    document.getElementById("archive").click();
    console.log(actions.join(", "));
   """,
   "prediction": {"question": "What does the starter print?", "options": ["archive", "archive, open", "open, archive", "open"], "answer": 1, "explanation": "The button's listener runs first, then the click bubbles to the row, which opens the invoice too."},
   "instructions": ["Predict, then run.", "Make clicking Archive archive without opening the row.", "Press **Run Tests**."],
   "sampleInput": "click Archive", "expectedOutput": "archive",
   "hints": ["The click bubbles from the button to the row.", "The button's listener receives the event object.", "Call event.stopPropagation() in the button's listener."],
   "solution": """
    const actions = [];
    document.getElementById("row").addEventListener("click", () => actions.push("open"));
    document.getElementById("archive").addEventListener("click", (event) => {
      event.stopPropagation();
      actions.push("archive");
    });
    document.getElementById("archive").click();
    console.log(actions.join(", "));
   """,
   "tests": [{"name": "Prints archive", "kind": "output", "expect": ["archive"]}, {"name": "Clicking the row still opens", "kind": "value", "expr": "(document.getElementById(\"row\").click(), actions.join(\", \"))", "expect": "archive, open"}]},
  {"type": "B", "slug": "trace-path", "title": "Trace the path", "objective": "Record capture and bubble order.", "env": "dom",
   "html": """
    <div id="a">
      <div id="b">
        <span id="c">Click</span>
      </div>
    </div>
   """,
   "starter": """
    const path = [];
    for (const id of ["a", "b", "c"]) {
      const el = document.getElementById(id);
      // TODO: add a capture listener that pushes id + ":down"
      // TODO: add a bubble listener that pushes id + ":up"
    }
    document.getElementById("c").click();
    console.log(path.join(" "));
   """,
   "instructions": ["For each element, add a capture listener that pushes `id + \":down\"` and a bubble listener that pushes `id + \":up\"`.", "Add the capture listener first.", "Press **Run Tests**."],
   "sampleInput": "click c", "expectedOutput": "a:down b:down c:down c:up b:up a:up",
   "hints": ["Pass { capture: true } as the third argument for the capture listener.", "On the target itself, listeners run in the order they were added.", "el.addEventListener(\"click\", () => path.push(id + \":down\"), { capture: true });"],
   "solution": """
    const path = [];
    for (const id of ["a", "b", "c"]) {
      const el = document.getElementById(id);
      el.addEventListener("click", () => path.push(id + ":down"), { capture: true });
      el.addEventListener("click", () => path.push(id + ":up"));
    }
    document.getElementById("c").click();
    console.log(path.join(" "));
   """,
   "tests": [{"name": "Prints the full path", "kind": "output", "expect": ["a:down b:down c:down c:up b:up a:up"]}, {"name": "Six steps recorded", "kind": "value", "expr": "path.length", "expect": 6}]},
  {"type": "C", "slug": "close-on-outside", "title": "Close when clicking outside", "objective": "Use target checks instead of stopPropagation.", "env": "dom",
   "html": """
    <div id="overlay">
      <div id="panel"><p>Settings</p><button id="inside" type="button">Toggle</button></div>
    </div>
   """,
   "starter": """
    // Write onOverlayClick(event): set closed = true only when the click
    // landed on the overlay itself, not on the panel or anything inside it.
    let closed = false;
   """,
   "instructions": ["Keep `let closed = false;`.", "Add a click listener to `#overlay` that sets `closed = true` only when `event.target === event.currentTarget`.", "Do not use stopPropagation. Click `#inside`, log `closed`, click the overlay, log `closed` again, then press **Run Tests**."],
   "sampleInput": "click inside, then outside", "expectedOutput": "false\ntrue",
   "hints": ["Clicks inside the panel bubble to the overlay with a different target.", "Compare target with currentTarget.", "if (event.target === event.currentTarget) closed = true;"],
   "solution": """
    let closed = false;
    const overlay = document.getElementById("overlay");
    overlay.addEventListener("click", (event) => {
      if (event.target === event.currentTarget) closed = true;
    });
    document.getElementById("inside").click();
    console.log(closed);
    overlay.click();
    console.log(closed);
   """,
   "tests": [{"name": "Prints false then true", "kind": "output", "expect": ["false", "true"]}, {"name": "No stopPropagation", "kind": "check", "code": r"return !/stopPropagation/.test(__jspa.source) && /currentTarget/.test(__jspa.source)", "expectText": "target check, no stopPropagation"}]}
 ],
 "prediction": {"code": "// HTML: <div id=\"o\"><p id=\"i\">Hi</p></div>\nconst o = document.getElementById(\"o\");\nconst i = document.getElementById(\"i\");\ni.addEventListener(\"click\", (e) => { e.stopPropagation(); console.log(\"p\"); });\no.addEventListener(\"click\", () => console.log(\"div\"), { capture: true });\ni.click();\n", "question": "What is printed?", "options": ["p", "div, p", "p, div", "div"], "answer": 1, "explanation": "The div's capture listener runs on the way down, before the p. stopPropagation on the p only prevents bubbling afterwards."},
 "debugging": "debug-058",
 "scenario": {"title": "Dropdowns that close when you click elsewhere", "text": "Most design systems close an open dropdown when you click anywhere else. They listen for clicks on the document and check whether event.target is inside the dropdown with contains(). That works because every click bubbles up to the document.", "code": "const inside = (path, menu) => path.includes(menu);\nconsole.log(inside([\"item\", \"menu\", \"body\"], \"menu\"), inside([\"heading\", \"body\"], \"menu\"));\n"},
 "quiz": [
  Q("q-058-1", "Concept", "What is bubbling?", ["The event travelling from the target up through its ancestors", "The event travelling down to the target", "An event repeating", "Events queued for later"], 0, ["Correct.", "That is capture.", "Not related.", "Not related."]),
  Q("q-058-2", "Predict the output", "Listeners on a section, an article inside it and a button inside that log their tag. The button is clicked. What is the order?", ["SECTION ARTICLE BUTTON", "BUTTON ARTICLE SECTION", "BUTTON only", "ARTICLE BUTTON SECTION"], 1, ["That would be capture.", "Correct.", "It bubbles.", "Not a valid order."]),
  Q("q-058-3", "Concept", "How do you make a listener run during the capture phase?", ["Call event.capture()", "Pass { capture: true } to addEventListener", "Use onclickcapture", "Add it to window"], 1, ["Not a method.", "Correct.", "Not a property.", "Window listeners still bubble by default."]),
  Q("q-058-4", "Identify the bug", "Why does the form's listener never run in this test?", ["The event was created without bubbles: true", "forms cannot hear input", "dispatchEvent needs a second argument", "input must be lower case"], 0, ["Correct.", "They can.", "It does not.", "It is."], 'form.addEventListener("input", log);\nfield.dispatchEvent(new Event("input"));'),
  Q("q-058-5", "Concept", "What does stopPropagation do?", ["Cancels the default action", "Stops the event from reaching further elements", "Removes all listeners", "Stops the page from scrolling"], 1, ["That is preventDefault.", "Correct.", "Not related.", "Not related."]),
  Q("q-058-6", "Compare two solutions", "To close a modal when its backdrop is clicked, which is more robust?", ["stopPropagation in every element inside the modal", "Check event.target === event.currentTarget in the backdrop listener", "Add listeners to every child", "Use a timer"], 1, ["Fragile and breaks other listeners.", "Correct.", "Hard to maintain.", "Not related."])
 ],
 "summary": ["Events travel down (capture), reach the target, then travel up (bubble).", "Ancestors hear events from their descendants.", "{ capture: true } runs a listener on the way down.", "stopPropagation stops the journey; prefer target checks where you can."],
 "relatedProject": "project-09", "next": "lesson-059",
 "prompts": PR("event bubbling and capturing", "Explain capture, target and bubble phases with nested elements and logged listeners.", "Give me six nested-element programs and ask which listeners run and in what order.", "A click on a button inside a table row also opens the row.", "Create three propagation exercises with exact expected orders.", "Review my code for stopPropagation calls that might break other features.")
}
D58 = {"id": "debug-058", "slug": "menu-closes-immediately", "lesson": "lesson-058", "level": 3, "category": "Propagation", "title": "The menu closes as soon as it opens", "env": "dom",
 "html": """
  <button id="open" type="button">Options</button>
  <ul id="menu" hidden><li>Rename</li></ul>
 """,
 "problem": "Clicking Options should open the menu, and clicking anywhere else should close it. The menu never appears.",
 "reproduce": ["Press **Run Code**.", "Log inside both listeners.", "Ask which element the Options click reaches after the button."],
 "expected": "menu open: true", "actual": "menu open: false",
 "broken": """
  const menu = document.getElementById("menu");
  document.getElementById("open").addEventListener("click", () => {
    menu.hidden = false;
  });
  document.addEventListener("click", () => {
    menu.hidden = true;
  });
  document.getElementById("open").click();
  console.log("menu open: " + !menu.hidden);
 """,
 "fixed": """
  const menu = document.getElementById("menu");
  const openButton = document.getElementById("open");
  openButton.addEventListener("click", () => {
    menu.hidden = false;
  });
  document.addEventListener("click", (event) => {
    if (!menu.contains(event.target) && !openButton.contains(event.target)) menu.hidden = true;
  });
  openButton.click();
  console.log("menu open: " + !menu.hidden);
 """,
 "hints": ["Does the click on Options stop at the button?", "It bubbles up to document, whose listener hides the menu again.", "Only close when the click target is outside the menu and the button."],
 "tests": [{"name": "Prints menu open: true", "kind": "output", "expect": ["menu open: true"]}, {"name": "Clicking elsewhere closes it", "kind": "value", "expr": "(document.body.click(), menu.hidden)", "expect": True}],
 "rootCause": "The click that opened the menu bubbled to the document, where the \"click outside\" listener closed it again in the same event.",
 "prevention": ["In document-level listeners, check where the click came from with contains or closest.", "Trace the full bubble path when two listeners disagree.", "Avoid stopPropagation as a fix: other features may need the click."]}

# ------------------------------------------------------------------ Lesson 59
L59 = {
 "number": 59,
 "openingQuestion": "A list has 500 rows and new rows arrive every minute. Do you really need 500 listeners?",
 "objective": "Handle events for many (and future) child elements with one listener on a parent, using event.target.closest and data attributes.",
 "prerequisites": ["lesson-058", "lesson-055"], "estimatedMinutes": 45, "skills": ["events", "event-delegation"],
 "starter": {"code": "const list = document.querySelector(\"#list\");\nlist.addEventListener(\"click\", (event) => {\n  const item = event.target.closest(\"li\");\n  if (item) console.log(\"Picked\", item.textContent);\n});\nlist.children[1].click();\n",
  "html": "<ul id=\"list\">\n  <li>Red</li>\n  <li>Green</li>\n  <li>Blue</li>\n</ul>\n",
  "note": "One listener on the list handles clicks on every item because clicks bubble up. This is event delegation."},
 "beginner": [
  "**Event delegation** means putting one listener on a parent instead of one on every child. Clicks on the children bubble up to the parent.",
  "Inside the listener, `event.target` tells you which child was clicked. `event.target.closest(\"li\")` finds the nearest matching ancestor (or the element itself).",
  "Delegation also works for elements added **later**, because the listener lives on the parent, which is already there.",
  "Store what each child represents in a `data-` attribute (`data-id=\"7\"`) and read it with `dataset` in the shared handler."
 ],
 "professional": [
  "`closest` can climb past your container, so check `container.contains(match)` when containers can be nested or when the selector is generic.",
  "Use `data-action` attributes to route different buttons in one handler: `const action = event.target.closest(\"[data-action]\")?.dataset.action`.",
  "Delegation needs events that bubble. For focus use `focusin`/`focusout`; `mouseenter`/`mouseleave` cannot be delegated, but `mouseover`/`mouseout` can.",
  "Delegation reduces setup work and avoids re-attaching listeners after re-rendering a list with innerHTML, which is why many frameworks delegate at the root internally."
 ],
 "definitions": [
  {"term": "Event delegation", "definition": "Handling events for many child elements with one listener on a common ancestor."},
  {"term": "closest", "definition": "A method that returns the element itself or its nearest ancestor matching a selector, or null."},
  {"term": "dataset", "definition": "An object with an element's data- attributes, such as data-id read as dataset.id."},
  {"term": "Action attribute", "definition": "A data- attribute such as data-action=\"delete\" used to route clicks in a delegated handler."},
  {"term": "contains", "definition": "A method that reports whether a node is inside another node (or is that node)."}
 ],
 "visual": {"object": "object-042", "title": "Event delegation explorer", "caption": "Click items, nested icons and newly added rows, and see how one parent listener resolves each click with closest."},
 "examples": [
  DEX("delegated-list", "One listener for a list", "closest finds the li even when an inner element is clicked.", """
    <ul id="todos">
      <li data-id="1"><b>Buy</b> milk</li>
      <li data-id="2"><b>Call</b> Sam</li>
    </ul>
   """, """
    const todos = document.querySelector("#todos");
    todos.addEventListener("click", (event) => {
      const item = event.target.closest("li");
      if (!item) return;
      console.log("Clicked item", item.dataset.id);
    });
    todos.querySelector("b").click();
    todos.children[1].click();
   """, ["Clicked item 1", "Clicked item 2"], ["Using event.target.dataset.id and getting undefined when the b element is clicked."], "Add a third li from code and click it.", ["delegation", "closest"], "event delegation", "to-do list", api="Element.closest"),
  DEX("future-items", "Works for new elements", "Rows added after the listener still work, because the listener is on the parent.", """
    <ul id="feed"></ul>
   """, """
    const feed = document.querySelector("#feed");
    feed.addEventListener("click", (event) => {
      const post = event.target.closest(".post");
      if (post) console.log("Open post", post.dataset.id);
    });
    for (const id of [10, 11]) {
      const li = document.createElement("li");
      li.className = "post";
      li.dataset.id = id;
      li.textContent = "Post " + id;
      feed.append(li);
    }
    feed.lastElementChild.click();
   """, ["Open post 11"], ["Adding listeners in a loop before the elements exist."], "Re-render the list with innerHTML and click again.", ["delegation", "dynamic content"], "event delegation", "news feed", difficulty="intermediate", api="Element.closest"),
  DEX("actions", "Routing with data-action", "One handler can run different actions based on a data attribute.", """
    <ul id="cart">
      <li data-id="7">Lamp
        <button type="button" data-action="inc">+</button>
        <button type="button" data-action="remove">Remove</button>
      </li>
    </ul>
   """, """
    const cart = document.querySelector("#cart");
    const qty = { 7: 1 };
    const actions = {
      inc: (id) => { qty[id]++; console.log("qty", qty[id]); },
      remove: (id) => { delete qty[id]; console.log("removed", id); }
    };
    cart.addEventListener("click", (event) => {
      const button = event.target.closest("[data-action]");
      if (!button) return;
      const id = button.closest("li").dataset.id;
      actions[button.dataset.action](id);
    });
    cart.querySelector('[data-action="inc"]').click();
    cart.querySelector('[data-action="remove"]').click();
    console.log(JSON.stringify(qty));
   """, ["qty 2", "removed 7", "{}"], ["Writing a long if/else chain over button text instead of using data-action."], "Add a dec action that never goes below 1.", ["data-action", "dispatch table"], "event delegation", "shopping cart", difficulty="intermediate", api="HTMLElement.dataset"),
  DEX("contains-check", "Staying inside the container", "closest can match outside your list, so check contains.", """
    <li class="row" id="outside">
      <ul id="inner">
        <li class="x">Inner text</li>
      </ul>
    </li>
   """, """
    const inner = document.querySelector("#inner");
    inner.addEventListener("click", (event) => {
      const row = event.target.closest(".row");
      console.log(row ? row.id : null, inner.contains(row));
      const safe = row && inner.contains(row) ? row : null;
      console.log("safe:", safe);
    });
    inner.querySelector(".x").click();
   """, ["outside false", "safe: null"], ["Trusting closest without checking that the match belongs to the list."], "Change the selector to .x and predict both lines.", ["contains", "closest"], "event delegation", "nested menus", difficulty="advanced", api="Node.contains")
 ],
 "exercises": [
  {"type": "A", "slug": "target-vs-closest", "title": "Clicks on the badge", "objective": "Find the row with closest.", "env": "dom",
   "html": """
    <ul id="inbox">
      <li data-id="a1">Welcome <span class="badge">new</span></li>
      <li data-id="a2">Invoice <span class="badge">new</span></li>
    </ul>
   """,
   "starter": """
    let opened = null;
    document.querySelector("#inbox").addEventListener("click", (event) => {
      opened = event.target.dataset.id;
    });
    document.querySelectorAll(".badge")[1].click();
    console.log("Opened:", opened);
   """,
   "prediction": {"question": "What does the starter print when the second badge is clicked?", "options": ["Opened: a2", "Opened: undefined", "Opened: null", "It throws"], "answer": 1, "explanation": "event.target is the span, which has no data-id, so dataset.id is undefined."},
   "instructions": ["Predict, then run.", "Make the handler find the li that contains the click.", "Press **Run Tests**."],
   "sampleInput": "click the second badge", "expectedOutput": "Opened: a2",
   "hints": ["The clicked element may be inside the li.", "closest(\"li\") walks up to the li.", "opened = event.target.closest(\"li\").dataset.id;"],
   "solution": """
    let opened = null;
    document.querySelector("#inbox").addEventListener("click", (event) => {
      const item = event.target.closest("li");
      if (item) opened = item.dataset.id;
    });
    document.querySelectorAll(".badge")[1].click();
    console.log("Opened:", opened);
   """,
   "tests": [{"name": "Prints Opened: a2", "kind": "output", "expect": ["Opened: a2"]}, {"name": "Clicking the li itself works", "kind": "value", "expr": "(document.querySelector(\"#inbox li\").click(), opened)", "expect": "a1"}]},
  {"type": "B", "slug": "delete-buttons", "title": "Delegated delete buttons", "objective": "Remove items with one listener.", "env": "dom",
   "html": """
    <ul id="tags">
      <li>css <button type="button" class="del">x</button></li>
      <li>html <button type="button" class="del">x</button></li>
      <li>js <button type="button" class="del">x</button></li>
    </ul>
   """,
   "starter": """
    const tags = document.querySelector("#tags");
    // TODO: one listener on #tags; when a .del button is clicked, remove its li
    tags.querySelectorAll(".del")[0].click();
    console.log(tags.children.length, tags.firstElementChild.firstChild.textContent.trim());
   """,
   "instructions": ["Add **one** click listener to `#tags`.", "When the click is on a `.del` button, remove the li that contains it; ignore other clicks.", "Press **Run Tests**."],
   "sampleInput": "click the first x", "expectedOutput": "2 html",
   "hints": ["event.target.closest(\".del\") is null for clicks elsewhere.", "button.closest(\"li\").remove()", "Return early when there is no button."],
   "solution": """
    const tags = document.querySelector("#tags");
    tags.addEventListener("click", (event) => {
      const button = event.target.closest(".del");
      if (!button) return;
      button.closest("li").remove();
    });
    tags.querySelectorAll(".del")[0].click();
    console.log(tags.children.length, tags.firstElementChild.firstChild.textContent.trim());
   """,
   "tests": [{"name": "Prints 2 html", "kind": "output", "expect": ["2 html"]}, {"name": "Clicking text removes nothing", "kind": "value", "expr": "(tags.firstElementChild.click(), tags.children.length)", "expect": 2}, {"name": "Only one listener", "kind": "check", "code": r"return (__jspa.source.match(/addEventListener/g) || []).length === 1", "expectText": "exactly one addEventListener"}]},
  {"type": "C", "slug": "rating-widget", "title": "A star rating", "objective": "Delegate clicks and render from a value.", "env": "dom",
   "html": """
    <div id="stars">
      <button type="button" data-value="1">☆</button>
      <button type="button" data-value="2">☆</button>
      <button type="button" data-value="3">☆</button>
      <button type="button" data-value="4">☆</button>
      <button type="button" data-value="5">☆</button>
    </div>
   """,
   "starter": """
    // Keep let rating = 0. One listener on #stars: clicking a star sets
    // rating to its data-value and fills stars 1..rating with ★ (others ☆).
    // Then click star 3 and log the stars' text joined with "".
    let rating = 0;
   """,
   "instructions": ["Keep `let rating = 0;`.", "Add one delegated listener on `#stars` that sets `rating` from the clicked star's `data-value` (as a number) and updates every star: `★` up to the rating, `☆` after it.", "Click star 3, log the stars' text joined, then press **Run Tests**."],
   "sampleInput": "click star 3", "expectedOutput": "★★★☆☆",
   "hints": ["Number(button.dataset.value)", "Loop over all buttons and compare their value with rating.", "star.textContent = Number(star.dataset.value) <= rating ? \"★\" : \"☆\";"],
   "solution": """
    let rating = 0;
    const stars = document.querySelector("#stars");
    stars.addEventListener("click", (event) => {
      const star = event.target.closest("[data-value]");
      if (!star) return;
      rating = Number(star.dataset.value);
      for (const s of stars.children) s.textContent = Number(s.dataset.value) <= rating ? "★" : "☆";
    });
    stars.children[2].click();
    console.log([...stars.children].map((s) => s.textContent).join(""));
   """,
   "tests": [{"name": "Prints three filled stars", "kind": "output", "expect": ["★★★☆☆"]}, {"name": "rating is the number 3", "kind": "value", "expr": "rating", "expect": 3}, {"name": "Clicking star 5 fills all", "kind": "value", "expr": "(stars.children[4].click(), [...stars.children].map((s) => s.textContent).join(\"\"))", "expect": "★★★★★"}]}
 ],
 "prediction": {"code": "// HTML: <ul id=\"l\"></ul>\nconst l = document.getElementById(\"l\");\nl.addEventListener(\"click\", (e) => console.log(\"got\", e.target.textContent));\nl.innerHTML = \"<li>A</li><li>B</li>\";\nl.lastElementChild.click();\n", "question": "What is printed?", "options": ["Nothing, the items were added after the listener", "got B", "got A", "got AB"], "answer": 1, "explanation": "The listener is on the ul, which existed already. The click on the new li bubbles up to it."},
 "debugging": "debug-059",
 "scenario": {"title": "Tables with thousands of rows", "text": "An admin dashboard lists thousands of orders with Edit and Refund buttons. Instead of thousands of listeners, the table body has one click listener that reads data-action and the row's data-id, so re-rendering after a filter needs no listener setup at all.", "code": "const rows = 5000;\nconsole.log(\"listeners without delegation:\", rows * 2);\nconsole.log(\"listeners with delegation:\", 1);\n"},
 "quiz": [
  Q("q-059-1", "Concept", "What is event delegation?", ["Adding a listener to every child", "Handling children's events with one listener on an ancestor", "Delaying events", "Passing events to a worker"], 1, ["That is the opposite.", "Correct.", "Not related.", "Not related."]),
  Q("q-059-2", "Concept", "Why does delegation work for elements added later?", ["The browser copies listeners to new elements", "The listener is on the parent, which receives the bubbled event", "New elements inherit onclick", "It does not work for them"], 1, ["It does not copy.", "Correct.", "No inheritance.", "It does."]),
  Q("q-059-3", "Predict the output", "What does closest return when no ancestor matches?", ["undefined", "null", "The document", "An empty list"], 1, ["It returns null.", "Correct.", "No.", "It returns one element or null."]),
  Q("q-059-4", "Identify the bug", "Why is id sometimes undefined?", ["The click can land on an element inside the li", "dataset is not supported", "id must be a number", "The listener must be on document"], 0, ["Correct: use event.target.closest(\"li\").", "It is.", "dataset values are strings.", "Not required."], 'list.addEventListener("click", (e) => {\n  const id = e.target.dataset.id;\n});'),
  Q("q-059-5", "Concept", "Which event cannot be delegated because it does not bubble?", ["click", "input", "mouseenter", "keydown"], 2, ["It bubbles.", "It bubbles.", "Correct: use mouseover instead.", "It bubbles."]),
  Q("q-059-6", "Compare two solutions", "A list is re-rendered with innerHTML after every filter. Which listener setup is simpler?", ["Re-add listeners to each new li after rendering", "One delegated listener on the list, added once", "onclick attributes in the HTML strings", "A timer that checks for clicks"], 1, ["Works but easy to forget and duplicate.", "Correct.", "Mixes code into strings and needs globals.", "Not how events work."])
 ],
 "summary": ["Delegation puts one listener on a parent for many children.", "closest finds the relevant element from event.target.", "It works for children added later.", "data- attributes carry ids and actions to the shared handler."],
 "relatedProject": "project-09", "next": "lesson-060",
 "prompts": PR("event delegation", "Explain event delegation with a list, closest and data attributes.", "Give me six delegation programs with nested elements and ask what each logs.", "My delegated handler gets undefined when I click the icon inside a button.", "Create three delegation exercises, including one with rows added later.", "Review my list code and show where one delegated listener could replace many.")
}
D59 = {"id": "debug-059", "slug": "new-rows-ignore-clicks", "lesson": "lesson-059", "level": 3, "category": "Delegation", "title": "New rows ignore clicks", "env": "dom",
 "html": """
  <ul id="list"><li>First</li></ul>
  <button id="add" type="button">Add row</button>
 """,
 "problem": "Rows that exist when the page loads can be selected. Rows added with the Add button cannot.",
 "reproduce": ["Press **Run Code**.", "Count the selected rows after clicking the new one.", "Ask when the listeners were attached and to which elements."],
 "expected": "selected: Row 2", "actual": "selected: none",
 "broken": """
  const list = document.getElementById("list");
  let selected = "none";
  for (const li of list.querySelectorAll("li")) {
    li.addEventListener("click", () => { selected = li.textContent; });
  }
  document.getElementById("add").addEventListener("click", () => {
    const li = document.createElement("li");
    li.textContent = "Row " + (list.children.length + 1);
    list.append(li);
  });
  document.getElementById("add").click();
  list.lastElementChild.click();
  console.log("selected: " + selected);
 """,
 "fixed": """
  const list = document.getElementById("list");
  let selected = "none";
  list.addEventListener("click", (event) => {
    const li = event.target.closest("li");
    if (li) selected = li.textContent;
  });
  document.getElementById("add").addEventListener("click", () => {
    const li = document.createElement("li");
    li.textContent = "Row " + (list.children.length + 1);
    list.append(li);
  });
  document.getElementById("add").click();
  list.lastElementChild.click();
  console.log("selected: " + selected);
 """,
 "hints": ["Which li elements existed when the loop ran?", "The new li was created later and never got a listener.", "Put one listener on the ul and use closest(\"li\")."],
 "tests": [{"name": "Prints selected: Row 2", "kind": "output", "expect": ["selected: Row 2"]}, {"name": "The first row still works", "kind": "value", "expr": "(list.firstElementChild.click(), selected)", "expect": "First"}],
 "rootCause": "Listeners were attached to the li elements that existed at load time. Rows created later had no listener.",
 "prevention": ["Delegate to a parent that exists for the lifetime of the list.", "Use closest to find the row from event.target.", "Test interactions on elements added after setup."]}

# ------------------------------------------------------------------ Lesson 60
L60 = {
 "number": 60,
 "openingQuestion": "Tabs, accordions and counters are all over the web. How do you build one that is reusable, keyboard friendly and easy to reason about?",
 "objective": "Build small interactive components that keep their state in variables, update the DOM from that state, and expose correct ARIA attributes.",
 "prerequisites": ["lesson-059", "lesson-055"], "estimatedMinutes": 50, "skills": ["events", "components"],
 "starter": {"code": "function createCounter(root) {\n  let count = 0;\n  const output = root.querySelector(\"output\");\n  root.addEventListener(\"click\", (event) => {\n    const action = event.target.closest(\"[data-action]\")?.dataset.action;\n    if (action === \"inc\") count++;\n    if (action === \"dec\") count--;\n    output.textContent = count;\n  });\n  return { get value() { return count; } };\n}\nconst counter = createCounter(document.querySelector(\"#c\"));\ndocument.querySelector('[data-action=\"inc\"]').click();\nconsole.log(counter.value);\n",
  "html": "<div id=\"c\">\n  <button type=\"button\" data-action=\"dec\">-</button>\n  <output>0</output>\n  <button type=\"button\" data-action=\"inc\">+</button>\n</div>\n",
  "note": "A component is a function that takes a root element, keeps its own state, listens for events and updates its own part of the page."},
 "beginner": [
  "An interactive **component** is a piece of interface with its own behaviour: a tab bar, an accordion, a counter, a star rating.",
  "Keep the component's **state** in variables (`let open = false`, `let active = 0`). Events change the state; a `render` function makes the page match it.",
  "Wrap the component in a function that receives its root element. Calling the function twice gives two independent components with separate state (closures from Lesson 48).",
  "Update ARIA attributes along with the visuals: `aria-expanded` for things that open, `aria-selected` for tabs, so screen reader users get the same information."
 ],
 "professional": [
  "Search inside the root (`root.querySelector`), never the whole document, so two instances on one page do not interfere.",
  "Handle the keyboard too: native `<button>` elements already respond to Enter and Space; tabs conventionally move with arrow keys and use roving `tabindex`.",
  "Return a small public API (`open()`, `close()`, `value`) and an `destroy()` that removes listeners (an AbortController makes it one line), so other code can control the component.",
  "Emitting a `CustomEvent` (`root.dispatchEvent(new CustomEvent(\"tabchange\", { detail, bubbles: true }))`) lets the page react to the component without the component knowing about the page."
 ],
 "definitions": [
  {"term": "Component", "definition": "A reusable piece of interface with its own markup, state and behaviour."},
  {"term": "Component state", "definition": "The values a component keeps, such as which tab is active, that decide what it shows."},
  {"term": "render function", "definition": "A function that updates the DOM so it matches the current state."},
  {"term": "aria-expanded", "definition": "An attribute telling assistive technology whether a control's related content is open."},
  {"term": "CustomEvent", "definition": "An event you create with your own name and a detail payload, dispatched like a built-in event."}
 ],
 "visual": {"object": "object-054", "title": "Accessible interaction laboratory", "caption": "Operate tabs and an accordion with mouse and keyboard and watch the state, the ARIA attributes and the focus update together."},
 "examples": [
  DEX("accordion", "An accordion", "Each button toggles its panel and keeps aria-expanded in sync.", """
    <div class="accordion">
      <button type="button" aria-expanded="false" aria-controls="p1">Shipping</button>
      <div id="p1" hidden>Ships in 2 days.</div>
      <button type="button" aria-expanded="false" aria-controls="p2">Returns</button>
      <div id="p2" hidden>Free returns for 30 days.</div>
    </div>
   """, """
    const accordion = document.querySelector(".accordion");
    accordion.addEventListener("click", (event) => {
      const button = event.target.closest("button[aria-controls]");
      if (!button) return;
      const panel = document.getElementById(button.getAttribute("aria-controls"));
      const open = button.getAttribute("aria-expanded") === "true";
      button.setAttribute("aria-expanded", String(!open));
      panel.hidden = open;
    });
    const [shipping, returns] = accordion.querySelectorAll("button");
    returns.click();
    console.log(returns.getAttribute("aria-expanded"), document.getElementById("p2").hidden);
    returns.click();
    console.log(returns.getAttribute("aria-expanded"), document.getElementById("p2").hidden);
   """, ["true false", "false true"], ["Toggling the panel but forgetting aria-expanded, so screen readers announce the wrong state."], "Make opening one panel close the others.", ["accordion", "aria-expanded"], "interactive components", "FAQ page", api="Element.setAttribute", preview="Two headings; Returns opens and closes"),
  DEX("tabs", "Tabs driven by state", "State (active index) changes on click; render updates every tab and panel.", """
    <div class="tabs">
      <div role="tablist">
        <button role="tab" type="button">Info</button>
        <button role="tab" type="button">Reviews</button>
      </div>
      <div role="tabpanel">Info panel</div>
      <div role="tabpanel">Reviews panel</div>
    </div>
   """, """
    function createTabs(root) {
      const tabs = [...root.querySelectorAll('[role="tab"]')];
      const panels = [...root.querySelectorAll('[role="tabpanel"]')];
      let active = 0;
      function render() {
        tabs.forEach((tab, i) => tab.setAttribute("aria-selected", String(i === active)));
        panels.forEach((panel, i) => { panel.hidden = i !== active; });
      }
      root.addEventListener("click", (event) => {
        const tab = event.target.closest('[role="tab"]');
        if (!tab) return;
        active = tabs.indexOf(tab);
        render();
      });
      render();
      return { get active() { return active; } };
    }
    const tabs = createTabs(document.querySelector(".tabs"));
    document.querySelectorAll('[role="tab"]')[1].click();
    console.log(tabs.active, [...document.querySelectorAll('[role="tabpanel"]')].map((p) => p.hidden).join(" "));
   """, ["1 true false"], ["Updating only the clicked tab and leaving the previously selected one marked as selected."], "Add ArrowRight and ArrowLeft support on the tab list.", ["tabs", "render from state"], "interactive components", "product page", difficulty="intermediate", api="Element.setAttribute"),
  DEX("two-instances", "Two independent counters", "Each call creates separate state, and querying inside the root keeps them apart.", """
    <div class="counter" id="adults"><button type="button">+</button> <output>0</output></div>
    <div class="counter" id="children"><button type="button">+</button> <output>0</output></div>
   """, """
    function createCounter(root) {
      let count = 0;
      const output = root.querySelector("output");
      root.querySelector("button").addEventListener("click", () => {
        count++;
        output.textContent = count;
      });
    }
    document.querySelectorAll(".counter").forEach(createCounter);
    const [a, c] = document.querySelectorAll(".counter button");
    a.click(); a.click(); c.click();
    console.log([...document.querySelectorAll("output")].map((o) => o.textContent).join(" / "));
   """, ["2 / 1"], ["Using document.querySelector(\"output\") inside the component, so both counters update the first output."], "Add a minus button to each counter.", ["components", "closures"], "interactive components", "booking form", difficulty="intermediate", api="Element.querySelector"),
  DEX("custom-event", "Announcing changes with CustomEvent", "The component reports changes; the page decides what to do with them.", """
    <label class="switch"><input type="checkbox" id="dark"> Dark mode</label>
    <p id="status">Light</p>
   """, """
    function createSwitch(input) {
      input.addEventListener("change", () => {
        input.dispatchEvent(new CustomEvent("toggle", { detail: { on: input.checked }, bubbles: true }));
      });
    }
    createSwitch(document.querySelector("#dark"));
    document.addEventListener("toggle", (event) => {
      document.querySelector("#status").textContent = event.detail.on ? "Dark" : "Light";
      console.log("toggle", event.detail.on);
    });
    document.querySelector("#dark").click();
    console.log(document.querySelector("#status").textContent);
   """, ["toggle true", "Dark"], ["Making the component change unrelated parts of the page directly, which ties it to one page."], "Add a second listener that saves the choice in a variable.", ["CustomEvent", "detail"], "interactive components", "settings page", difficulty="advanced", api="CustomEvent")
 ],
 "exercises": [
  {"type": "A", "slug": "scoped-query", "title": "Keep components separate", "objective": "Query inside the component's root.", "env": "dom",
   "html": """
    <div class="like" id="post-1"><button type="button">Like</button> <span>0</span></div>
    <div class="like" id="post-2"><button type="button">Like</button> <span>0</span></div>
   """,
   "starter": """
    function createLike(root) {
      let likes = 0;
      root.querySelector("button").addEventListener("click", () => {
        likes++;
        document.querySelector("span").textContent = likes;
      });
    }
    document.querySelectorAll(".like").forEach(createLike);
    document.querySelector("#post-2 button").click();
    console.log(document.querySelector("#post-1 span").textContent, document.querySelector("#post-2 span").textContent);
   """,
   "prediction": {"question": "What does the starter print after liking post 2?", "options": ["0 1", "1 0", "1 1", "0 0"], "answer": 1, "explanation": "document.querySelector(\"span\") always finds post 1's span, so post 1 shows the count."},
   "instructions": ["Predict, then run.", "Make each component update only its own span.", "Press **Run Tests**."],
   "sampleInput": "like post 2", "expectedOutput": "0 1",
   "hints": ["document.querySelector searches the whole page.", "Search from root instead.", "root.querySelector(\"span\").textContent = likes;"],
   "solution": """
    function createLike(root) {
      let likes = 0;
      const span = root.querySelector("span");
      root.querySelector("button").addEventListener("click", () => {
        likes++;
        span.textContent = likes;
      });
    }
    document.querySelectorAll(".like").forEach(createLike);
    document.querySelector("#post-2 button").click();
    console.log(document.querySelector("#post-1 span").textContent, document.querySelector("#post-2 span").textContent);
   """,
   "tests": [{"name": "Prints 0 1", "kind": "output", "expect": ["0 1"]}, {"name": "Post 1 counts separately", "kind": "value", "expr": "(document.querySelector(\"#post-1 button\").click(), document.querySelector(\"#post-1 span\").textContent)", "expect": "1"}]},
  {"type": "B", "slug": "disclosure", "title": "A disclosure widget", "objective": "Keep state, visuals and ARIA in sync.", "env": "dom",
   "html": """
    <button id="more" type="button" aria-expanded="false" aria-controls="details">Show details</button>
    <div id="details" hidden>Batteries included.</div>
   """,
   "starter": """
    const button = document.querySelector("#more");
    const details = document.querySelector("#details");
    let open = false;
    function render() {
      // TODO: details.hidden, aria-expanded and the button text
      // ("Show details" or "Hide details") must all follow open
    }
    button.addEventListener("click", () => {
      open = !open;
      render();
    });
    button.click();
    console.log(details.hidden, button.getAttribute("aria-expanded"), button.textContent);
   """,
   "instructions": ["Complete `render()` so that `details.hidden`, `aria-expanded` and the button text follow `open`.", "The text is `Hide details` when open and `Show details` when closed.", "Press **Run Tests**."],
   "sampleInput": "one click", "expectedOutput": "false true Hide details",
   "hints": ["details.hidden = !open", "setAttribute needs a string: String(open)", "button.textContent = open ? \"Hide details\" : \"Show details\";"],
   "solution": """
    const button = document.querySelector("#more");
    const details = document.querySelector("#details");
    let open = false;
    function render() {
      details.hidden = !open;
      button.setAttribute("aria-expanded", String(open));
      button.textContent = open ? "Hide details" : "Show details";
    }
    button.addEventListener("click", () => {
      open = !open;
      render();
    });
    button.click();
    console.log(details.hidden, button.getAttribute("aria-expanded"), button.textContent);
   """,
   "tests": [{"name": "Opens on click", "kind": "output", "expect": ["false true Hide details"]}, {"name": "Closes again", "kind": "value", "expr": "(button.click(), [details.hidden, button.getAttribute(\"aria-expanded\"), button.textContent])", "expect": [True, "false", "Show details"]}]},
  {"type": "C", "slug": "quantity-stepper", "title": "A quantity stepper component", "objective": "Build a reusable component with limits and an API.", "env": "dom",
   "html": """
    <div class="stepper" data-min="1" data-max="3">
      <button type="button" data-step="-1">-</button>
      <output>1</output>
      <button type="button" data-step="1">+</button>
    </div>
   """,
   "starter": """
    // Write createStepper(root): reads data-min and data-max, keeps value
    // (starting at min), handles both buttons with one delegated listener,
    // never goes outside min..max, updates the output, and returns
    // { get value() { ... } }.
   """,
   "instructions": ["Write `createStepper(root)`. The value starts at `data-min`.", "One delegated listener reads `data-step` and changes the value, clamped between `data-min` and `data-max`. Update the output and return an object with a `value` getter.", "Create `const stepper = createStepper(document.querySelector(\".stepper\"))`, click + four times, log `stepper.value`, then press **Run Tests**."],
   "sampleInput": "+ four times", "expectedOutput": "3",
   "hints": ["Number(root.dataset.min)", "Math.min(max, Math.max(min, value + step))", "return { get value() { return value; } };"],
   "solution": """
    function createStepper(root) {
      const min = Number(root.dataset.min);
      const max = Number(root.dataset.max);
      const output = root.querySelector("output");
      let value = min;
      root.addEventListener("click", (event) => {
        const button = event.target.closest("[data-step]");
        if (!button) return;
        value = Math.min(max, Math.max(min, value + Number(button.dataset.step)));
        output.textContent = value;
      });
      return { get value() { return value; } };
    }
    const stepper = createStepper(document.querySelector(".stepper"));
    const plus = document.querySelector('[data-step="1"]');
    for (let i = 0; i < 4; i++) plus.click();
    console.log(stepper.value);
   """,
   "tests": [{"name": "Stops at the maximum", "kind": "output", "expect": ["3"]}, {"name": "Stops at the minimum", "kind": "value", "expr": "(() => { const m = document.querySelector('[data-step=\"-1\"]'); for (let i = 0; i < 5; i++) m.click(); return [stepper.value, document.querySelector(\".stepper output\").textContent]; })()", "expect": [1, "1"]}]}
 ],
 "prediction": {"code": "// HTML: two <div class=\"t\"><button>+</button></div>\nlet total = 0;\nfunction make(root) {\n  let n = 0;\n  root.querySelector(\"button\").addEventListener(\"click\", () => { n++; total++; });\n  return () => n;\n}\nconst [a, b] = [...document.querySelectorAll(\".t\")].map(make);\ndocument.querySelector(\".t button\").click();\nconsole.log(a(), b(), total);\n", "question": "What is printed?", "options": ["1 1 2", "1 0 1", "0 1 1", "1 1 1"], "answer": 1, "explanation": "Each call to make has its own n. Only the first component's button was clicked; total is shared."},
 "debugging": "debug-060",
 "scenario": {"title": "Design systems", "text": "Companies publish component libraries (buttons, tabs, dialogs) so every team builds the same accessible behaviour once. Each component takes a root element, keeps its own state, updates ARIA attributes, and emits custom events for the page to react to.", "code": "const components = [\"tabs\", \"accordion\", \"dialog\", \"menu\"];\nconsole.log(components.map((c) => c + \": state + render + events\").join(\"\\n\"));\n"},
 "quiz": [
  Q("q-060-1", "Concept", "Where should a component search for its own elements?", ["document", "Inside its root element", "window", "The first match on the page"], 1, ["Finds other instances' elements.", "Correct.", "Not an element container.", "May be another instance."]),
  Q("q-060-2", "Concept", "What does a render function do?", ["Fetches data", "Updates the DOM so it matches the current state", "Adds listeners", "Creates state"], 1, ["Not its job.", "Correct.", "Usually done once in setup.", "State is separate."]),
  Q("q-060-3", "Identify the bug", "Why do screen readers say the accordion is collapsed when it is open?", ["aria-expanded was not updated", "hidden is wrong", "The button needs an id", "Accordions are not accessible"], 0, ["Correct.", "The panel shows.", "Not required.", "They can be."], 'button.addEventListener("click", () => { panel.hidden = !panel.hidden; });'),
  Q("q-060-4", "Predict the output", "Two counters made by createCounter; the first is clicked twice. What are their values?", ["2 and 2", "2 and 0", "1 and 1", "0 and 2"], 1, ["Each has its own state.", "Correct.", "Clicks are not shared.", "The first was clicked."]),
  Q("q-060-5", "Concept", "What does a CustomEvent's detail property hold?", ["The target element", "Data the component wants to share with listeners", "The event's phase", "The default action"], 1, ["That is target.", "Correct.", "That is eventPhase.", "Not related."]),
  Q("q-060-6", "Compare two solutions", "Which tab code is easier to keep correct?", ["Click handlers that change classes on clicked and previous tabs directly", "A single active index plus a render that updates every tab from it", "Separate listeners per tab that each update all tabs", "Timers that check the active tab"], 1, ["Easy to leave stale state.", "Correct.", "Duplicated logic.", "Not needed."])
 ],
 "summary": ["Components keep state, listen for events and render their own markup.", "Query inside the root so instances stay independent.", "Keep ARIA attributes in step with what is shown.", "Expose a small API and custom events instead of reaching into the page."],
 "relatedProject": "project-09", "next": "lesson-061",
 "prompts": PR("interactive components", "Explain how to build tabs and an accordion with state, render and accessible attributes.", "Give me six component programs and ask what each instance shows after some clicks.", "My two counters on the same page update the same number.", "Create three component exercises with state, render and ARIA requirements.", "Review my component for global queries, missing ARIA updates and listeners that cannot be removed.")
}
D60 = {"id": "debug-060", "slug": "two-tabs-selected", "lesson": "lesson-060", "level": 3, "category": "Component state", "title": "Two tabs look selected at once", "env": "dom",
 "html": """
  <div role="tablist">
    <button role="tab" type="button" aria-selected="true">Day</button>
    <button role="tab" type="button" aria-selected="false">Week</button>
    <button role="tab" type="button" aria-selected="false">Month</button>
  </div>
 """,
 "problem": "After clicking Week and then Month, both Week and Month are marked as selected.",
 "reproduce": ["Press **Run Code**.", "Log every tab's aria-selected after each click.", "Ask which tabs the handler updates."],
 "expected": "Day:false Week:false Month:true", "actual": "Day:false Week:true Month:true",
 "broken": """
  const tablist = document.querySelector('[role="tablist"]');
  let previous = tablist.children[0];
  tablist.addEventListener("click", (event) => {
    const tab = event.target.closest('[role="tab"]');
    if (!tab) return;
    tab.setAttribute("aria-selected", "true");
    tablist.children[0].setAttribute("aria-selected", "false");
    previous = tab;
  });
  tablist.children[1].click();
  tablist.children[2].click();
  const state = () => [...tablist.children].map((t) => t.textContent + ":" + t.getAttribute("aria-selected")).join(" ");
  console.log(state());
 """,
 "fixed": """
  const tablist = document.querySelector('[role="tablist"]');
  const tabs = [...tablist.children];
  let active = 0;
  function render() {
    tabs.forEach((t, i) => t.setAttribute("aria-selected", String(i === active)));
  }
  tablist.addEventListener("click", (event) => {
    const tab = event.target.closest('[role="tab"]');
    if (!tab) return;
    active = tabs.indexOf(tab);
    render();
  });
  tablist.children[1].click();
  tablist.children[2].click();
  const state = () => [...tablist.children].map((t) => t.textContent + ":" + t.getAttribute("aria-selected")).join(" ");
  console.log(state());
 """,
 "hints": ["Which tab does the handler unselect?", "It always unselects the first tab, not the one that was selected before.", "Keep one active index and render every tab from it."],
 "tests": [{"name": "Only Month is selected", "kind": "output", "expect": ["Day:false Week:false Month:true"]}, {"name": "Clicking Day works", "kind": "value", "expr": "(tablist.children[0].click(), state())", "expect": "Day:true Week:false Month:false"}],
 "rootCause": "The handler patched individual tabs, always resetting the first tab instead of the previously selected one. The DOM drifted away from any single source of truth.",
 "prevention": ["Keep one piece of state (the active index) and render all tabs from it.", "Avoid patching only the element that changed.", "Test sequences of interactions, not a single click."]}

if __name__ == "__main__":
    for L in (L56, L57, L58, L59, L60): write_lesson(L)
    for D in (D56, D57, D58, D59, D60): write_debug(D)
    print("module 12 written")
