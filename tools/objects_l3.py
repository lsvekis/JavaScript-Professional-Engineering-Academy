"""Level 3 learning objects (036–055): configuration, teaching text and browser programs. Imported by resources.py."""
from objects_l2 import O

def lab(label, html, js, note="", css=None):
    p = {"label": label, "html": html.strip("\n") + "\n", "js": js.strip("\n") + "\n", "note": note}
    if css: p["css"] = css
    return p

OBJ3 = [
 O(36, "DOM tree inspector", ["lesson-051"],
   "Type HTML and see the tree of nodes the browser builds from it: elements with their attributes, text nodes, and how many children each element has.",
   "The browser turns HTML into the DOM, a tree of objects. Every tag becomes an element node, and the text between tags, including line breaks and indentation, becomes text nodes. Properties such as children skip text nodes, while childNodes includes them. The browser also repairs invalid markup, so the tree can differ from what you typed. This inspector parses your HTML with DOMParser, which builds the tree without running any scripts.",
   ["Tick \"Show whitespace-only text nodes\" for the List sample. Where do the extra nodes come from?", "Open the Paragraph sample. How many child nodes does the p have, and how many element children?", "Load Broken markup and compare the tree with the HTML. What did the browser fix?"],
   ("`<p>Hi <b>there</b></p>`: how many child nodes does the p have?", ["1", "2", "3", "0"], 1, "A text node \"Hi \" and the b element. children.length would be 1.")),
 O(37, "CSS selector explorer", ["lesson-052"],
   "Type a CSS selector and see exactly which elements querySelectorAll finds, in document order, and what querySelector would return.",
   "querySelector and querySelectorAll take the same selectors as CSS: tag names, .classes, #ids, [attributes], combinators such as a space (descendant) and > (child), and pseudo-classes such as :first-child, :not() and :disabled. querySelector returns the first match or null; querySelectorAll returns a static NodeList of every match. An invalid selector throws a SyntaxError.",
   ["Try `.item` and then `.item.sale`. Why does adding a class make the match narrower?", "Compare `#shop .price` with `ul > li`. What does each combinator mean?", "Pick `li[`. What happens with an invalid selector?"],
   ("What does `document.querySelector(\".missing\")` return when nothing matches?", ["undefined", "null", "An empty NodeList", "It throws"], 1, "querySelector returns null; querySelectorAll would return an empty NodeList.")),
 O(38, "Element creation laboratory", ["lesson-054"],
   "Create, insert, move and remove elements in a live preview and watch the page and the console change together.",
   "createElement makes a new element that is not yet in the page. append, prepend, before and after insert it; inserting an element that is already in the page moves it rather than copying it. remove takes an element out, and replaceChildren swaps all of a parent's children in one step. Building elements and setting textContent is the safe way to show user data.",
   ["In Build a list, add a fourth item to the data array and run again.", "In Moving, predict which list holds Milk after the append.", "In Replace, call render twice. Why are there no duplicates?"],
   ("An element already in list A is appended to list B. Where is it now?", ["In both lists", "Only in list B", "Only in list A", "Nowhere"], 1, "Appending an element that is already in the document moves it."),
   programs=[
    lab("Build a list", "<ul id=\"list\"></ul>", """
const items = ["Tea", "Mug", "Spoon"];
const list = document.querySelector("#list");
for (const text of items) {
  const li = document.createElement("li");
  li.textContent = text;
  list.append(li);
}
console.log(list.children.length + " items created");
""", "Each li is created, filled with textContent, then appended."),
    lab("Moving", "<h3>Shopping</h3><ul id=\"todo\"><li id=\"milk\">Milk</li><li>Bread</li></ul><h3>Done</h3><ul id=\"done\"></ul>", """
const milk = document.querySelector("#milk");
document.querySelector("#done").append(milk);
console.log("todo:", document.querySelector("#todo").children.length);
console.log("done:", document.querySelector("#done").textContent);
""", "append moves an element that is already in the page."),
    lab("Replace and remove", "<ul id=\"list\"><li>old 1</li><li>old 2</li></ul><button id=\"clear\" type=\"button\">Remove first</button>", """
const list = document.querySelector("#list");
function render(names) {
  list.replaceChildren(...names.map((n) => Object.assign(document.createElement("li"), { textContent: n })));
}
render(["Ada", "Lin"]);
render(["Ada", "Lin", "Sam"]);
document.querySelector("#clear").addEventListener("click", () => list.firstElementChild?.remove());
console.log(list.children.length, "items. Click Remove first in the preview.");
""", "replaceChildren swaps everything at once; remove takes one element out.")]),
 O(39, "DOM update visualizer", ["lesson-053", "lesson-055"],
   "Change text, HTML, classes, attributes and styles on a live preview and compare what each kind of update does.",
   "textContent sets plain text and is safe for any data. innerHTML parses its string as HTML, which is powerful but dangerous with user input. classList adds, removes and toggles classes that CSS styles; setAttribute and getAttribute work with any attribute, including aria-* and data-*. Inline styles through element.style are best kept for values that are calculated at run time.",
   ["In textContent vs innerHTML, compare the two paragraphs. Which one created a b element?", "In Classes, run toggle twice. What is the final class list?", "In Attributes, find the attribute that screen readers use."],
   ("What does `el.textContent = \"<b>Hi</b>\"` display?", ["Hi in bold", "<b>Hi</b> as text", "Nothing", "An error"], 1, "textContent never parses HTML, so the tags are shown as text."),
   programs=[
    lab("textContent vs innerHTML", "<p id=\"a\"></p><p id=\"b\"></p>", """
const text = "Price: <b>$35</b>";
document.querySelector("#a").textContent = text;
document.querySelector("#b").innerHTML = text;
console.log("b elements in #a:", document.querySelectorAll("#a b").length);
console.log("b elements in #b:", document.querySelectorAll("#b b").length);
""", "Only innerHTML turns the string into elements. Use textContent for data."),
    lab("Classes", "<p id=\"msg\" class=\"note\">Saved</p>", """
const msg = document.querySelector("#msg");
msg.classList.add("success");
msg.classList.toggle("hidden");
msg.classList.toggle("hidden");
console.log(msg.className, msg.classList.contains("success"));
""", "classList changes one class at a time without touching the others.", css=".success { color: seagreen; font-weight: bold; }\n.hidden { display: none; }"),
    lab("Attributes", "<button id=\"save\" type=\"button\">Save</button>", """
const save = document.querySelector("#save");
save.disabled = true;
save.setAttribute("aria-label", "Save draft");
save.dataset.state = "busy";
console.log(save.hasAttribute("disabled"), save.getAttribute("aria-label"), save.outerHTML);
""", "Properties like disabled reflect attributes; dataset maps to data-* attributes.")]),
 O(40, "Event listener laboratory", ["lesson-056", "lesson-057"],
   "Attach, trigger and remove listeners on a live preview, and read the event object that each listener receives.",
   "addEventListener registers a function that runs every time the event happens. Several listeners can share an event and run in the order they were added. Each listener receives an event object with the type, the target where the event started, the currentTarget whose listener is running, key and modifier details, and preventDefault for cancelling the browser's own action.",
   ["In Listeners, click the button in the preview a few times and watch the console.", "In Event object, click the icon inside the button. Why do target and currentTarget differ?", "In Keyboard, click into the field and press Enter, Escape and Ctrl+S."],
   ("A listener is added twice with the same function. How many times does it run per click?", ["0", "1", "2", "It throws"], 1, "The same function and event type are registered only once.")
   , programs=[
    lab("Listeners", "<button id=\"go\" type=\"button\">Click me</button> <span id=\"n\">0</span>", """
let clicks = 0;
const go = document.querySelector("#go");
function count() {
  clicks++;
  document.querySelector("#n").textContent = clicks;
}
go.addEventListener("click", count);
go.addEventListener("click", () => console.log("click number", clicks));
go.click();
console.log("Now click the button in the preview.");
""", "Two listeners run for each click, in the order they were added."),
    lab("Event object", "<button id=\"buy\" type=\"button\"><span class=\"icon\">🛒</span> Buy</button>", """
document.querySelector("#buy").addEventListener("click", (event) => {
  console.log("type:", event.type, "| target:", event.target.tagName, "| currentTarget:", event.currentTarget.tagName);
});
document.querySelector(".icon").click();
console.log("Click the icon and the text in the preview and compare.");
""", "target is where the click started; currentTarget is the element with the listener."),
    lab("Keyboard", "<input id=\"field\" placeholder=\"Click here, then press keys\" size=\"32\">", """
const field = document.querySelector("#field");
field.addEventListener("keydown", (event) => {
  if ((event.ctrlKey || event.metaKey) && event.key === "s") {
    event.preventDefault();
    console.log("Saved:", field.value);
  } else if (event.key === "Enter" || event.key === "Escape") {
    console.log("key:", event.key);
  }
});
field.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter" }));
""", "event.key names the key; modifier flags such as ctrlKey build shortcuts.")]),
 O(41, "Event propagation visualizer", ["lesson-058"],
   "Click nested boxes and watch an event travel down in the capture phase, reach its target and bubble back up, with stopPropagation available at any step.",
   "An event starts at the window, travels down through each ancestor (capture phase), reaches the target, and then travels back up (bubble phase). Listeners added with { capture: true } run on the way down; ordinary listeners run on the way up. stopPropagation stops the journey; it does not cancel the default action. Some events, such as focus, do not bubble.",
   ["In Phases, click the innermost box in the preview. Count the capture and bubble lines.", "In stopPropagation, click the inner button and then the outer box.", "In Not every event bubbles, compare focus with focusin."],
   ("A click on a button inside a div: which ordinary (bubble) listener runs first?", ["The div's", "The button's", "The document's", "They run at the same time"], 1, "Bubbling goes from the target outwards."),
   programs=[
    lab("Phases", "<div id=\"outer\" class=\"box\">outer<div id=\"middle\" class=\"box\">middle<button id=\"inner\" type=\"button\">inner</button></div></div>", """
for (const id of ["outer", "middle", "inner"]) {
  const el = document.getElementById(id);
  el.addEventListener("click", (e) => console.log("capture", id, "phase", e.eventPhase), { capture: true });
  el.addEventListener("click", (e) => console.log("bubble ", id, "phase", e.eventPhase));
}
document.getElementById("inner").click();
""", "Phase 1 is capture, 2 is at the target, 3 is bubble.", css=".box { border: 2px solid #8899aa; padding: 10px; margin: 6px; border-radius: 6px; }"),
    lab("stopPropagation", "<div id=\"row\" class=\"box\">Row (opens)<button id=\"del\" type=\"button\">Delete</button></div>", """
document.getElementById("row").addEventListener("click", () => console.log("row: open details"));
document.getElementById("del").addEventListener("click", (e) => {
  e.stopPropagation();
  console.log("delete only");
});
document.getElementById("del").click();
console.log("Now click the row's text in the preview.");
""", "stopPropagation keeps the click from reaching the row.", css=".box { border: 2px solid #8899aa; padding: 10px; border-radius: 6px; }"),
    lab("Not every event bubbles", "<form id=\"f\"><input id=\"email\" placeholder=\"email\"></form>", """
const form = document.getElementById("f");
form.addEventListener("focus", () => console.log("form heard focus"));
form.addEventListener("focusin", () => console.log("form heard focusin"));
document.getElementById("email").focus();
console.log("focus does not bubble; focusin does.");
""", "Use focusin and focusout when a parent needs to hear focus changes.")]),
 O(42, "Event delegation explorer", ["lesson-059"],
   "Click items, icons inside items and rows added later, and see how one listener on the parent finds the right element with closest.",
   "With event delegation, one listener on a parent handles events for all of its children, including children added later, because events bubble up to the parent. Inside the listener, event.target is the innermost element clicked, and event.target.closest(selector) climbs to the element you care about. data- attributes carry the ids and actions the handler needs.",
   ["In Delegated list, click an item's text and its badge. Does the handler find the same li?", "Click Add row, then click the new row.", "In Actions, use + and Remove and watch the cart object."],
   ("Why does a delegated listener work for rows added later?", ["The browser copies listeners", "The listener is on the parent, which receives the bubbled event", "New rows inherit onclick", "It does not work"], 1, "The parent existed all along; the new row's click bubbles up to it."),
   programs=[
    lab("Delegated list", "<ul id=\"list\"><li data-id=\"1\">Welcome <span class=\"badge\">new</span></li><li data-id=\"2\">Invoice</li></ul><button id=\"add\" type=\"button\">Add row</button>", """
const list = document.querySelector("#list");
list.addEventListener("click", (event) => {
  const item = event.target.closest("li");
  if (!item) return;
  console.log("clicked item", item.dataset.id, "(target was", event.target.tagName + ")");
});
document.querySelector("#add").addEventListener("click", () => {
  const li = document.createElement("li");
  li.dataset.id = String(list.children.length + 1);
  li.textContent = "Row " + li.dataset.id;
  list.append(li);
});
list.querySelector(".badge").click();
""", "One listener on the ul handles every li, now and later.", css=".badge { background: #dde; padding: 0 6px; border-radius: 8px; }"),
    lab("Actions", "<ul id=\"cart\"><li data-id=\"lamp\">Lamp <button type=\"button\" data-action=\"inc\">+</button> <button type=\"button\" data-action=\"remove\">Remove</button></li><li data-id=\"mug\">Mug <button type=\"button\" data-action=\"inc\">+</button> <button type=\"button\" data-action=\"remove\">Remove</button></li></ul>", """
const qty = { lamp: 1, mug: 1 };
const actions = {
  inc: (id) => { qty[id]++; },
  remove: (id, li) => { delete qty[id]; li.remove(); }
};
document.querySelector("#cart").addEventListener("click", (event) => {
  const button = event.target.closest("[data-action]");
  if (!button) return;
  const li = button.closest("li");
  actions[button.dataset.action](li.dataset.id, li);
  console.log(JSON.stringify(qty));
});
document.querySelector('[data-action="inc"]').click();
""", "data-action routes each button to a function in one handler.")]),
 O(43, "Form data inspector", ["lesson-061", "lesson-062"],
   "Fill in a live form and see each control's value and checked state, the FormData it produces, and the order of input, change and submit events.",
   "Every form control has a string value. Checkboxes and radios also have checked. FormData collects every named, enabled control, but leaves out unchecked checkboxes and disabled fields, and keeps repeated names as separate entries that getAll returns together. input fires on every edit, change when an edit is committed, and submit on the form, where preventDefault stops the page from reloading.",
   ["Change the form in the preview and press Show data. Which fields are missing from FormData?", "Tick two topics and compare getAll with Object.fromEntries.", "In Event timeline, type in the field, leave it, then submit."],
   ("An unchecked checkbox named terms: what does `new FormData(form).has(\"terms\")` return?", ["true", "false", "null", "It throws"], 1, "Unchecked checkboxes are not included in FormData.")
   , programs=[
    lab("Show data", "<form id=\"f\"><label>Name <input name=\"name\" value=\"Ada\"></label><br><label>Qty <input name=\"qty\" type=\"number\" value=\"2\"></label><br><label><input type=\"checkbox\" name=\"topic\" value=\"css\" checked> CSS</label> <label><input type=\"checkbox\" name=\"topic\" value=\"js\"> JS</label><br><label><input type=\"checkbox\" name=\"terms\"> I agree</label><br><button>Show data</button></form>", """
const form = document.querySelector("#f");
function show() {
  const data = new FormData(form);
  console.log("entries:", JSON.stringify([...data]));
  console.log("getAll(topic):", JSON.stringify(data.getAll("topic")), "| fromEntries:", JSON.stringify(Object.fromEntries(data)));
  console.log("qty is a", typeof data.get("qty"), "| terms included:", data.has("terms"));
}
form.addEventListener("submit", (e) => { e.preventDefault(); show(); });
show();
""", "Edit the form in the preview and press Show data again."),
    lab("Event timeline", "<form id=\"f\"><input name=\"city\" placeholder=\"Type a city\"> <button>Submit</button></form>", """
const form = document.querySelector("#f");
const city = form.elements.city;
city.addEventListener("input", () => console.log("input  ->", JSON.stringify(city.value)));
city.addEventListener("change", () => console.log("change ->", JSON.stringify(city.value)));
form.addEventListener("submit", (e) => {
  e.preventDefault();
  console.log("submit -> searching for", city.value);
});
console.log("Type in the field, click elsewhere, then press Enter.");
""", "input fires per edit, change when committed, submit on the form.")]),
 O(44, "Input validation laboratory", ["lesson-063", "lesson-064"],
   "Change a field's constraints and value and see every validity flag, checkValidity, custom messages and the :invalid styling update.",
   "HTML attributes such as required, type, min, max, minlength and pattern describe rules the browser checks. field.validity reports which rule failed with flags such as valueMissing, typeMismatch, rangeOverflow and patternMismatch, and checkValidity returns the overall result. setCustomValidity adds your own rules and must be cleared with an empty string once the value is fine.",
   ["In Validity flags, type values into the field in the preview and press Check.", "In Custom rule, type a password that is long enough but has no digit.", "In Form submission, press Join with empty fields. Which events fire?"],
   ("A field has min=\"1\" and the value \"0\". Which flag is true?", ["valueMissing", "rangeUnderflow", "rangeOverflow", "typeMismatch"], 1, "The value is below min."),
   programs=[
    lab("Validity flags", "<label>Age <input id=\"age\" type=\"number\" min=\"18\" max=\"120\" required></label> <button id=\"check\" type=\"button\">Check</button>", """
const age = document.querySelector("#age");
function check() {
  const v = age.validity;
  const failed = ["valueMissing", "rangeUnderflow", "rangeOverflow", "badInput", "stepMismatch"].filter((k) => v[k]);
  console.log(JSON.stringify(age.value), "valid:", v.valid, failed.length ? "| failed: " + failed.join(", ") : "");
}
document.querySelector("#check").addEventListener("click", check);
for (const value of ["", "12", "200", "30"]) { age.value = value; check(); }
""", "Type your own values in the preview and press Check.", css="input:invalid { outline: 2px solid crimson; }"),
    lab("Custom rule", "<label>Password <input id=\"pw\" type=\"password\"></label><p id=\"msg\" aria-live=\"polite\"></p>", """
const pw = document.querySelector("#pw");
const rule = (v) => v.length < 10 ? "At least 10 characters" : !/\\d/.test(v) ? "Add a number" : "";
pw.addEventListener("input", () => {
  pw.setCustomValidity(rule(pw.value));
  document.querySelector("#msg").textContent = pw.validationMessage || "Looks good";
});
for (const v of ["short", "longenoughpw", "longenough12"]) {
  pw.value = v;
  pw.dispatchEvent(new Event("input"));
  console.log(v, "->", pw.checkValidity() ? "valid" : rule(v));
}
""", "setCustomValidity(\"\") marks the field valid again."),
    lab("Form submission", "<form id=\"f\"><input name=\"user\" required placeholder=\"user\"> <input name=\"email\" type=\"email\" required placeholder=\"email\"> <button>Join</button></form>", """
const form = document.querySelector("#f");
form.addEventListener("invalid", (e) => console.log("invalid:", e.target.name), true);
form.addEventListener("submit", (e) => { e.preventDefault(); console.log("submit: all valid"); });
form.requestSubmit();
console.log("Fill the fields in the preview and press Join.");
""", "The browser blocks submit while any field is invalid.")]),
 O(45, "Application state visualizer", ["lesson-066", "lesson-071"],
   "Dispatch actions on a small cart and watch the state object change step by step, with derived values recomputed beside it.",
   "Application state is the data that decides what the app shows. Keeping it in one object, changing it only through named update functions, and computing derived values such as totals instead of storing them keeps every part of the interface consistent. A store notifies subscribers after each change so the views can re-render.",
   ["Click the buttons in the preview and watch each logged state.", "Add the same product twice. Does the line count or the quantity change?", "In Layers, follow one click from handler to rule to render."],
   ("Why compute the cart total instead of storing it?", ["It is faster", "It can never disagree with the items", "Totals cannot be stored", "JSON cannot store numbers"], 1, "A derived value always follows its source.")
   , programs=[
    lab("Cart state", "<button type=\"button\" data-add=\"lamp\">Add lamp ($30)</button> <button type=\"button\" data-add=\"mug\">Add mug ($8)</button> <button type=\"button\" id=\"clear\">Clear</button><p id=\"view\"></p>", """
const prices = { lamp: 30, mug: 8 };
let state = { lines: [] };
const total = (s) => s.lines.reduce((sum, l) => sum + prices[l.id] * l.qty, 0);
function add(s, id) {
  const has = s.lines.some((l) => l.id === id);
  return { lines: has ? s.lines.map((l) => (l.id === id ? { ...l, qty: l.qty + 1 } : l)) : [...s.lines, { id, qty: 1 }] };
}
function render() {
  document.querySelector("#view").textContent = s2text(state);
  console.log("state:", JSON.stringify(state), "| derived total:", total(state));
}
const s2text = (s) => s.lines.map((l) => l.id + " x" + l.qty).join(", ") + " | total $" + total(s);
document.addEventListener("click", (e) => {
  if (e.target.dataset.add) state = add(state, e.target.dataset.add);
  else if (e.target.id === "clear") state = { lines: [] };
  else return;
  render();
});
render();
""", "Each click produces a new state; the total is derived."),
    lab("Layers", "<input id=\"amount\" value=\"40\" size=\"6\"> <button id=\"add\" type=\"button\">Add expense</button><p id=\"total\"></p>", """
// data
let expenses = [];
// logic (no DOM)
const parse = (t) => { const n = Number(t); return Number.isFinite(n) && n > 0 ? n : null; };
const sum = (list) => list.reduce((a, b) => a + b, 0);
// presentation
const render = () => { document.querySelector("#total").textContent = "Spent: $" + sum(expenses); };
document.querySelector("#add").addEventListener("click", () => {
  const n = parse(document.querySelector("#amount").value);
  console.log("handler -> parse:", n, n === null ? "(ignored)" : "-> new state");
  if (n === null) return;
  expenses = [...expenses, n];
  render();
});
render();
document.querySelector("#add").click();
""", "The handler only connects layers: input, rule, state, render.")]),
 O(46, "State-to-interface rendering explorer", ["lesson-067"],
   "Edit a state object and see a render function rebuild the interface from it, safely, every time.",
   "A render function reads state and makes the page match it. Calling it after every change keeps the page correct without patching individual elements. replaceChildren avoids duplicates, and building elements with textContent keeps user data from being interpreted as HTML.",
   ["Change the state in the code (add a task, mark one done) and run again.", "In Unsafe vs safe, compare how the two lists render the same names.", "Call render three times in a row. Does anything duplicate?"],
   ("render() uses replaceChildren and is called three times with the same two items. How many li are there?", ["6", "2", "3", "0"], 1, "replaceChildren swaps the old children for the new ones."),
   programs=[
    lab("Render from state", "<h3 id=\"summary\"></h3><ul id=\"list\"></ul>", """
const state = {
  tasks: [{ title: "Plan sprint", done: true }, { title: "Write tests", done: false }, { title: "Ship", done: false }],
  showDone: true
};
function render() {
  const visible = state.tasks.filter((t) => state.showDone || !t.done);
  document.querySelector("#summary").textContent = visible.length + " of " + state.tasks.length + " tasks shown";
  document.querySelector("#list").replaceChildren(...visible.map((t) => {
    const li = document.createElement("li");
    li.textContent = (t.done ? "✓ " : "○ ") + t.title;
    return li;
  }));
}
render();
state.showDone = false;
render();
console.log(document.querySelector("#summary").textContent);
""", "Change the state and run again; render does the rest."),
    lab("Unsafe vs safe", "<h4>innerHTML</h4><ul id=\"unsafe\"></ul><h4>textContent</h4><ul id=\"safe\"></ul>", """
const names = ["Ada", "<b>Bold</b> Bob", "<img src=x alt=\\"injected image\\">"];
document.querySelector("#unsafe").innerHTML = names.map((n) => "<li>" + n + "</li>").join("");
document.querySelector("#safe").replaceChildren(...names.map((n) => Object.assign(document.createElement("li"), { textContent: n })));
console.log("elements created from data (unsafe):", document.querySelectorAll("#unsafe b, #unsafe img").length);
console.log("elements created from data (safe):", document.querySelectorAll("#safe b, #safe img").length);
""", "Only the textContent version shows the names exactly as typed.")]),
 O(47, "Local storage inspector", ["lesson-068"],
   "Run code that saves and loads settings, see every stored key and value, and simulate a page reload to check what survives.",
   "localStorage keeps string values by key across reloads; sessionStorage keeps them for one tab. getItem returns null for a missing key, and every value comes back as a string, so numbers and booleans need converting. In this sandboxed preview storage lives in memory for the page; the Simulate a page reload button runs the program again with the stored data, the way a real page would find it.",
   ["Run Visit counter, then press Simulate a page reload several times.", "In Theme, click Toggle theme in the preview and reload. Which theme is restored?", "In Strings only, explain why the muted check is wrong."],
   ("`localStorage.setItem(\"n\", 5)`: what does `typeof localStorage.getItem(\"n\")` give?", ["\"number\"", "\"string\"", "\"object\"", "\"undefined\""], 1, "Storage keeps strings only."),
   programs=[
    lab("Visit counter", "<p id=\"visits\"></p>", """
const visits = Number(localStorage.getItem("visits") ?? 0) + 1;
localStorage.setItem("visits", visits);
sessionStorage.setItem("lastVisit", "visit " + visits);
document.querySelector("#visits").textContent = "Visit number " + visits;
console.log("visits:", visits);
""", "Press Simulate a page reload: the count keeps going."),
    lab("Theme", "<button id=\"toggle\" type=\"button\">Toggle theme</button><p>Some text on the page.</p>", """
let theme = localStorage.getItem("theme") ?? "light";
const apply = () => { document.body.dataset.theme = theme; console.log("theme:", theme); };
document.querySelector("#toggle").addEventListener("click", () => {
  theme = theme === "light" ? "dark" : "light";
  localStorage.setItem("theme", theme);
  apply();
});
apply();
""", "Toggle, then simulate a reload: the saved theme is restored.", css="[data-theme=\"dark\"] { background: #1b1f2a; color: #f0f0f0; }"),
    lab("Strings only", "<p>Strings only</p>", """
localStorage.setItem("muted", false);
localStorage.setItem("volume", 7);
const muted = localStorage.getItem("muted");
console.log(typeof muted, muted ? "truthy: looks muted (wrong!)" : "falsy");
console.log("correct:", muted === "true", "| volume + 1 =", localStorage.getItem("volume") + 1, "vs", Number(localStorage.getItem("volume")) + 1);
""", "Convert on read: compare with \"true\", use Number().")]),
 O(48, "JSON serialization laboratory", ["lesson-069"],
   "Serialize any value with JSON.stringify, parse it back with JSON.parse, and compare what went in with what came out.",
   "JSON can represent objects, arrays, strings, finite numbers, booleans and null. Other values change on the way through: Dates become ISO strings, Map and Set become empty objects, undefined and functions are dropped from objects and become null inside arrays, NaN and Infinity become null, and BigInt makes stringify throw. Knowing this tells you what to convert before saving or sending data.",
   ["Pick `{ when: new Date(0) }`. What type is when after the round trip?", "Pick `[undefined, NaN, Infinity]` and compare with `{ a: undefined, f() {} }`.", "Try `{ big: 10n }`. What happens?"],
   ("What does `JSON.stringify({ a: undefined, b: 1 })` produce?", ["{\"a\":undefined,\"b\":1}", "{\"b\":1}", "{\"a\":null,\"b\":1}", "It throws"], 1, "Properties whose value is undefined are left out.")),
 O(49, "IndexedDB data explorer", ["lesson-070"],
   "Open a sample database, add and query records with stores, transactions and indexes, and watch each request's result.",
   "IndexedDB is an asynchronous database in the browser. A database has object stores with a key (keyPath or autoIncrement) and optional indexes. Structure is created in onupgradeneeded, every read and write happens in a transaction (readwrite must be requested), and each operation is a request with success and error events. In this sandboxed preview a memory-only stand-in with the same API runs the programs, because a sandboxed frame cannot use the browser's real IndexedDB; downloaded files use the real one.",
   ["In Add and read, add a third note and run again.", "In Index query, query the classic genre instead.", "In Modes, remove \"readwrite\" and read the error."],
   ("What is the default transaction mode?", ["readwrite", "readonly", "versionchange", "none"], 1, "Writes need \"readwrite\" explicitly."),
   programs=[
    lab("Add and read", "<ul id=\"notes\"></ul>", """
const open = indexedDB.open("notes-db", 1);
open.onupgradeneeded = () => {
  open.result.createObjectStore("notes", { keyPath: "id", autoIncrement: true });
  console.log("created the notes store");
};
open.onsuccess = () => {
  const db = open.result;
  const tx = db.transaction("notes", "readwrite");
  tx.objectStore("notes").add({ text: "Buy milk" });
  tx.objectStore("notes").add({ text: "Call Sam" });
  tx.oncomplete = () => {
    const all = db.transaction("notes").objectStore("notes").getAll();
    all.onsuccess = () => {
      console.log("records:", JSON.stringify(all.result));
      document.querySelector("#notes").replaceChildren(...all.result.map((n) => Object.assign(document.createElement("li"), { textContent: n.id + ": " + n.text })));
    };
  };
};
""", "Requests finish later; their onsuccess handlers run in order."),
    lab("Index query", "<p id=\"out\"></p>", """
const done = (r) => new Promise((ok, fail) => { r.onsuccess = () => ok(r.result); r.onerror = () => fail(r.error); });
async function main() {
  const open = indexedDB.open("library", 1);
  open.onupgradeneeded = () => open.result.createObjectStore("books", { keyPath: "id" }).createIndex("byGenre", "genre");
  const db = await done(open);
  const books = db.transaction("books", "readwrite").objectStore("books");
  books.put({ id: 1, title: "Dune", genre: "sci-fi" });
  books.put({ id: 2, title: "Emma", genre: "classic" });
  books.put({ id: 3, title: "Solaris", genre: "sci-fi" });
  const found = await done(books.index("byGenre").getAll("sci-fi"));
  console.log("sci-fi:", found.map((b) => b.title).join(", "));
  document.querySelector("#out").textContent = found.length + " sci-fi books";
}
main();
""", "An index looks records up by a property other than the key."),
    lab("Modes", "<p>Transaction modes</p>", """
const open = indexedDB.open("modes", 1);
open.onupgradeneeded = () => open.result.createObjectStore("kv");
open.onsuccess = () => {
  const store = open.result.transaction("kv").objectStore("kv");
  try {
    store.put("dark", "theme");
  } catch (error) {
    console.log(error.name, "- open the transaction with \\"readwrite\\" to write");
  }
};
""", "Read-only transactions cannot write.")]),
 O(50, "Dynamic list rendering laboratory", ["lesson-073"],
   "Dispatch actions to a list app, watch a reducer produce each new state and the list re-render, and replay the action log.",
   "In state-driven rendering, every change is an action handled by a pure reducer: (state, action) => new state. A store keeps the state, runs the reducer on dispatch and notifies subscribers, which re-render their part of the page. Because every change is an action, the log can replay or undo the history.",
   ["Add and toggle a few items in the preview and read the action log in the console.", "Press Undo. Which actions are replayed?", "Change the reducer so toggle cannot un-complete an item."],
   ("A reducer receives an unknown action type. What should it return?", ["undefined", "The same state", "An empty state", "It should throw"], 1, "Unknown actions leave the state unchanged."),
   programs=[
    lab("Reducer and store", "<form id=\"f\"><input name=\"text\" placeholder=\"New item\"> <button>Add</button> <button type=\"button\" id=\"undo\">Undo</button></form><ul id=\"list\"></ul><p id=\"count\"></p>", """
function reducer(state, action) {
  switch (action.type) {
    case "add": return [...state, { text: action.text, done: false }];
    case "toggle": return state.map((x, i) => (i === action.index ? { ...x, done: !x.done } : x));
    default: return state;
  }
}
const log = [];
let state = [];
function dispatch(action) {
  log.push(action);
  state = reducer(state, action);
  console.log(log.length + ".", JSON.stringify(action), "->", state.length, "items");
  render();
}
function render() {
  document.querySelector("#list").replaceChildren(...state.map((x, i) => {
    const li = document.createElement("li");
    const b = Object.assign(document.createElement("button"), { type: "button", textContent: (x.done ? "✓ " : "○ ") + x.text });
    b.dataset.index = i;
    li.append(b);
    return li;
  }));
  document.querySelector("#count").textContent = state.filter((x) => !x.done).length + " left";
}
const form = document.querySelector("#f");
form.addEventListener("submit", (e) => {
  e.preventDefault();
  const text = form.elements.text.value.trim();
  if (text) dispatch({ type: "add", text });
  form.reset();
});
document.querySelector("#list").addEventListener("click", (e) => {
  const b = e.target.closest("button[data-index]");
  if (b) dispatch({ type: "toggle", index: Number(b.dataset.index) });
});
document.querySelector("#undo").addEventListener("click", () => {
  log.pop();
  state = log.reduce(reducer, []);
  console.log("undo: replayed", log.length, "actions");
  render();
});
dispatch({ type: "add", text: "Read" });
dispatch({ type: "add", text: "Cook" });
dispatch({ type: "toggle", index: 0 });
""", "Every change is an action; undo replays all but the last.")]),
 O(51, "Search and filter interface", ["lesson-074"],
   "Type a query, choose a category and a sort order on a sample catalogue, and see the result of each step: all items, searched, filtered, sorted and paged.",
   "Search, filtering, sorting and pagination are small pure functions applied in order: search, then filter, then sort a copy, then slice one page. Keeping the query, filters and page in state, resetting to page 1 when they change, and showing a result count and an empty state make the interface predictable.",
   ["Type \"lamp\" in the preview and watch the counts for each step.", "Choose the lighting category and sort by price.", "Search for something that does not exist. What does the page show?"],
   ("Why reset to page 1 when the query changes?", ["To save memory", "The new results may have fewer pages, leaving the old page empty", "It is required by the browser", "To clear the input"], 1, "Otherwise people can land on an empty page."),
   programs=[
    lab("Catalogue", "<label>Search <input id=\"q\"></label> <label>Category <select id=\"cat\"><option value=\"all\">All</option><option>lighting</option><option>furniture</option><option>office</option></select></label> <label>Sort <select id=\"sort\"><option value=\"name\">Name</option><option value=\"price\">Price</option></select></label><p id=\"status\" role=\"status\"></p><ul id=\"results\"></ul><button id=\"prev\" type=\"button\">Prev</button> <button id=\"next\" type=\"button\">Next</button>", """
const products = [
  { name: "Desk lamp", cat: "lighting", price: 35 }, { name: "Floor lamp", cat: "lighting", price: 80 },
  { name: "Oak desk", cat: "furniture", price: 220 }, { name: "Lamp shade", cat: "lighting", price: 15 },
  { name: "Desk mat", cat: "office", price: 20 }, { name: "Bookshelf", cat: "furniture", price: 140 },
  { name: "Stapler", cat: "office", price: 9 }, { name: "Pendant lamp", cat: "lighting", price: 60 }
];
const state = { q: "", cat: "all", sort: "name", page: 1, size: 3 };
const $ = (s) => document.querySelector(s);
function view(s) {
  const searched = products.filter((p) => p.name.toLowerCase().includes(s.q.trim().toLowerCase()));
  const filtered = s.cat === "all" ? searched : searched.filter((p) => p.cat === s.cat);
  const sorted = [...filtered].sort((a, b) => (s.sort === "price" ? a.price - b.price : a.name.localeCompare(b.name)));
  const pages = Math.max(1, Math.ceil(sorted.length / s.size));
  const page = Math.min(s.page, pages);
  return { counts: [products.length, searched.length, filtered.length], pages, page, shown: sorted.slice((page - 1) * s.size, page * s.size) };
}
function render() {
  const v = view(state);
  state.page = v.page;
  $("#status").textContent = v.counts[2] ? "Page " + v.page + " of " + v.pages + " (" + v.counts[2] + " results)" : "No results";
  $("#results").replaceChildren(...v.shown.map((p) => Object.assign(document.createElement("li"), { textContent: p.name + " - $" + p.price })));
  $("#prev").disabled = v.page === 1;
  $("#next").disabled = v.page === v.pages;
  console.log("all", v.counts[0], "-> searched", v.counts[1], "-> filtered", v.counts[2], "-> page", v.page + "/" + v.pages);
}
$("#q").addEventListener("input", () => { state.q = $("#q").value; state.page = 1; render(); });
$("#cat").addEventListener("change", () => { state.cat = $("#cat").value; state.page = 1; render(); });
$("#sort").addEventListener("change", () => { state.sort = $("#sort").value; render(); });
$("#prev").addEventListener("click", () => { state.page--; render(); });
$("#next").addEventListener("click", () => { state.page++; render(); });
render();
""", "Use the controls in the preview; each change logs the pipeline counts.")]),
 O(52, "Pagination explorer", ["lesson-074"],
   "Change the number of items, the page size and the page, and see the page count, the slice bounds and which items appear.",
   "Pagination splits a list into pages of a fixed size. The number of pages is Math.ceil(total / size), and page n (counting from 1) is list.slice((n - 1) * size, n * size). The last page is often partial, an empty list still has one (empty) page, and a page number outside the range should be clamped.",
   ["Set 23 items with a page size of 5. How many items are on the last page?", "Type page 9. What happens to it?", "Set the total to 0. What should the interface say?"],
   ("How many pages do 21 items need at 5 per page?", ["4", "5", "6", "4.2"], 1, "Math.ceil(21 / 5) is 5; the last page has one item.")),
 O(53, "Component lifecycle model", ["lesson-072", "lesson-060"],
   "Create, update and destroy component instances and watch props flow in, callbacks flow out and listeners being removed on teardown.",
   "A reusable component is a function that receives data and options (props) and returns an element. It reports events through callbacks instead of changing the page itself, keeps its own state in local variables, and can offer a destroy function that removes its listeners, for example with an AbortController. Each instance is independent.",
   ["Click Create twice, then use each counter. Are they independent?", "Click Destroy on one counter. Do its buttons still log?", "Change the step prop in the code and run again."],
   ("Two counters are created from the same component function. The first is clicked twice. What does the second show?", ["2", "0", "1", "It depends on the order"], 1, "Each call creates its own state."),
   programs=[
    lab("Lifecycle", "<button id=\"create\" type=\"button\">Create counter</button><div id=\"host\"></div>", """
let made = 0;
function Counter({ label, step = 1, onChange }) {
  let value = 0;
  const controller = new AbortController();
  const root = document.createElement("div");
  const out = document.createElement("output");
  const inc = Object.assign(document.createElement("button"), { type: "button", textContent: "+" + step });
  const kill = Object.assign(document.createElement("button"), { type: "button", textContent: "Destroy" });
  out.textContent = 0;
  root.append(label + ": ", out, " ", inc, " ", kill);
  inc.addEventListener("click", () => { value += step; out.textContent = value; onChange(label, value); }, { signal: controller.signal });
  kill.addEventListener("click", () => { controller.abort(); root.remove(); console.log(label, "destroyed: listeners removed"); }, { signal: controller.signal });
  console.log(label, "created");
  return root;
}
document.querySelector("#create").addEventListener("click", () => {
  made++;
  document.querySelector("#host").append(Counter({ label: "Counter " + made, step: made, onChange: (who, v) => console.log(who, "->", v) }));
});
document.querySelector("#create").click();
""", "Props in, callbacks out, listeners removed on destroy.")]),
 O(54, "Accessible interaction laboratory", ["lesson-060", "lesson-065"],
   "Operate tabs, an accordion and a form with mouse and keyboard, and watch the state, the ARIA attributes, the focus and the announcements update together.",
   "Interactive components must tell assistive technology what they are and what state they are in. Native buttons already work with Enter and Space. aria-expanded, aria-selected and aria-pressed describe state; aria-describedby and aria-invalid connect error messages to fields; live regions announce changes; and focus should move to where the person needs to act next.",
   ["In Tabs, use the arrow keys after clicking a tab. Watch aria-selected and focus.", "In Accordion, open a section and read aria-expanded in the console.", "In Form errors, press Join with an empty field. Where does focus go?"],
   ("Which attribute tells a screen reader that an accordion section is open?", ["aria-open", "aria-expanded", "aria-visible", "hidden"], 1, "aria-expanded=\"true\" on the button that controls the section."),
   programs=[
    lab("Tabs", "<div role=\"tablist\" aria-label=\"Product\"><button role=\"tab\" type=\"button\">Info</button><button role=\"tab\" type=\"button\">Reviews</button><button role=\"tab\" type=\"button\">Shipping</button></div><div role=\"tabpanel\" tabindex=\"0\" id=\"panel\"></div>", """
const tabs = [...document.querySelectorAll('[role="tab"]')];
const panel = document.querySelector("#panel");
let active = 0;
function render() {
  tabs.forEach((t, i) => {
    t.setAttribute("aria-selected", String(i === active));
    t.tabIndex = i === active ? 0 : -1;
  });
  panel.textContent = tabs[active].textContent + " panel";
  console.log("active:", tabs[active].textContent, "| aria-selected:", tabs.map((t) => t.getAttribute("aria-selected")).join(" "));
}
document.querySelector('[role="tablist"]').addEventListener("click", (e) => {
  const tab = e.target.closest('[role="tab"]');
  if (tab) { active = tabs.indexOf(tab); render(); }
});
document.querySelector('[role="tablist"]').addEventListener("keydown", (e) => {
  if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
  active = (active + (e.key === "ArrowRight" ? 1 : tabs.length - 1)) % tabs.length;
  render();
  tabs[active].focus();
});
render();
""", "One active index drives every tab's attributes and the roving tabindex.", css="[aria-selected=\"true\"] { font-weight: bold; border-bottom: 3px solid #3355cc; }"),
    lab("Accordion", "<div id=\"acc\"><button type=\"button\" aria-expanded=\"false\" aria-controls=\"s1\">Shipping</button><div id=\"s1\" hidden>Ships in 2 days.</div><button type=\"button\" aria-expanded=\"false\" aria-controls=\"s2\">Returns</button><div id=\"s2\" hidden>Free returns for 30 days.</div></div>", """
document.querySelector("#acc").addEventListener("click", (e) => {
  const button = e.target.closest("button[aria-controls]");
  if (!button) return;
  const open = button.getAttribute("aria-expanded") === "true";
  button.setAttribute("aria-expanded", String(!open));
  document.getElementById(button.getAttribute("aria-controls")).hidden = open;
  console.log(button.textContent, "aria-expanded =", button.getAttribute("aria-expanded"));
});
console.log("Open and close the sections in the preview, with the mouse or Tab + Enter.");
""", "aria-expanded changes together with the hidden panel."),
    lab("Form errors", "<form id=\"f\" novalidate><label for=\"e\">Email</label> <input id=\"e\" name=\"email\" type=\"email\" required aria-describedby=\"e-err\"><p id=\"e-err\"></p><button>Join</button></form><p id=\"status\" role=\"status\"></p>", """
const form = document.querySelector("#f");
const email = form.elements.email;
form.addEventListener("submit", (e) => {
  e.preventDefault();
  const v = email.validity;
  const message = v.valueMissing ? "Enter your email" : v.valid ? "" : "Enter an email like name@example.com";
  document.querySelector("#e-err").textContent = message;
  if (message) {
    email.setAttribute("aria-invalid", "true");
    email.focus();
  } else email.removeAttribute("aria-invalid");
  document.querySelector("#status").textContent = message ? "1 error" : "Thanks!";
  console.log("aria-invalid:", email.getAttribute("aria-invalid"), "| focus on:", document.activeElement.id || document.activeElement.tagName, "| status:", document.querySelector("#status").textContent);
});
form.requestSubmit();
""", "Text message, aria-describedby, aria-invalid, focus and a status region.", css="[aria-invalid=\"true\"] { outline: 2px solid #b00020; }\n#e-err { color: #b00020; }")]),
 O(55, "Responsive application preview", ["lesson-075"],
   "Run a small, complete application at phone, tablet and full widths, and inspect how its layers fit together: config, state, logic, components, persistence and start-up.",
   "A maintainable browser application keeps configuration in one place, rules in pure functions, views in components that receive what they need, and storage behind a small interface that handles errors. Responsive CSS lets the same markup work from phone to desktop. Looking at the app at different widths and reading its structure shows how the pieces connect.",
   ["Switch between the widths. Which layout rule changes the card grid?", "Mark a habit as done, then run again. Is it remembered?", "Find the one place where the storage key is defined."],
   ("Why pass the storage object into startApp instead of using localStorage inside it?", ["It is faster", "Tests can pass a fake storage and the app can switch storage later", "localStorage is deprecated", "It saves memory"], 1, "Injected dependencies make code testable and replaceable."),
   programs=[
    lab("Habit tracker", "<main id=\"app\"></main>", """
const CONFIG = { key: "habits:v1", defaults: ["Walk", "Read", "Water", "Stretch"] };
const logic = {
  toggle: (habits, name) => habits.map((h) => (h.name === name ? { ...h, done: !h.done } : h)),
  progress: (habits) => habits.filter((h) => h.done).length + "/" + habits.length + " done"
};
function createStore(storage) {
  return {
    load() { try { return JSON.parse(storage.getItem(CONFIG.key)) ?? null; } catch { return null; } },
    save(v) { try { storage.setItem(CONFIG.key, JSON.stringify(v)); } catch {} }
  };
}
function HabitCard(habit) {
  const b = Object.assign(document.createElement("button"), { type: "button", className: "card", textContent: (habit.done ? "✓ " : "○ ") + habit.name });
  b.dataset.name = habit.name;
  b.setAttribute("aria-pressed", String(habit.done));
  return b;
}
function startApp(root, storage) {
  const store = createStore(storage);
  let habits = store.load() ?? CONFIG.defaults.map((name) => ({ name, done: false }));
  const render = () => {
    const grid = Object.assign(document.createElement("div"), { className: "cards" });
    grid.append(...habits.map(HabitCard));
    root.replaceChildren(Object.assign(document.createElement("h2"), { textContent: logic.progress(habits) }), grid);
  };
  root.addEventListener("click", (e) => {
    const card = e.target.closest("[data-name]");
    if (!card) return;
    habits = logic.toggle(habits, card.dataset.name);
    store.save(habits);
    render();
    console.log(logic.progress(habits));
  });
  render();
}
startApp(document.querySelector("#app"), localStorage);
console.log("Ready. Switch widths above the preview.");
""", "One codebase, three widths. The grid adapts with CSS only.", css=".cards { display: grid; gap: 8px; grid-template-columns: repeat(auto-fill, minmax(140px, 1fr)); }\n.card { padding: 16px; font-size: 16px; border-radius: 8px; border: 1px solid #99a; background: #f4f6fb; text-align: left; }\n.card[aria-pressed=\"true\"] { background: #dff3e4; }\n@media (max-width: 400px) { h2 { font-size: 18px; } }")]),
]
