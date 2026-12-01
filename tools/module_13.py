"""Module 13 · Forms and User Input (Lessons 61–65)."""
from authoring import write_lesson, write_debug
from module_02 import Q
from lv2 import PR
from lv3 import DEX

# ------------------------------------------------------------------ Lesson 61
L61 = {
 "number": 61,
 "openingQuestion": "A sign-up form has text boxes, a drop-down, checkboxes and radio buttons. How does JavaScript read what the person chose?",
 "objective": "Read text, number, select, checkbox and radio values, convert them to the right types, and collect a whole form with FormData.",
 "prerequisites": ["lesson-060", "lesson-014"], "estimatedMinutes": 40, "skills": ["forms", "form-values"],
 "starter": {"code": "const form = document.querySelector(\"#signup\");\nconsole.log(form.elements.name.value);\nconsole.log(form.elements.plan.value);\nconsole.log(form.elements.terms.checked);\n",
  "html": "<form id=\"signup\">\n  <input name=\"name\" value=\"Ada\">\n  <select name=\"plan\">\n    <option value=\"free\">Free</option>\n    <option value=\"pro\" selected>Pro</option>\n  </select>\n  <label><input type=\"checkbox\" name=\"terms\" checked> I agree</label>\n</form>\n",
  "note": "form.elements gives every named control. Text inputs and selects have value; checkboxes have checked."},
 "beginner": [
  "Every form control has a **value**: `input.value` for text boxes, `select.value` for drop-downs. Values are always **strings**, even in `type=\"number\"` inputs.",
  "Checkboxes and radio buttons are on or off: read `checkbox.checked` (`true`/`false`). Their `value` is the label you gave them, not whether they are ticked.",
  "`form.elements.name` finds a control by its `name` attribute, which is what the browser uses when the form is sent. For a group of radio buttons with the same name, `form.elements.plan.value` is the chosen one.",
  "`new FormData(form)` collects every named, enabled, successful control at once. `Object.fromEntries(new FormData(form))` turns it into a plain object."
 ],
 "professional": [
  "Convert on read: `Number(input.value)` or `input.valueAsNumber` (which gives `NaN` for an empty field) for numbers, `input.valueAsDate` for date inputs. Validate before trusting the result.",
  "FormData skips unchecked checkboxes and disabled fields entirely. If the absence of a key matters, read `.checked` directly or use `formData.has(\"terms\")`.",
  "Several checkboxes can share a name; `formData.getAll(\"topics\")` returns every checked value as an array, while `Object.fromEntries` would keep only the last.",
  "Trim text values (`value.trim()`) before checking or storing them; people paste trailing spaces and line breaks."
 ],
 "definitions": [
  {"term": "Form control", "definition": "An element that collects input, such as input, select, textarea or a button."},
  {"term": "value", "definition": "The current string value of a form control."},
  {"term": "checked", "definition": "A boolean property telling whether a checkbox or radio button is selected."},
  {"term": "form.elements", "definition": "A collection of a form's controls, accessible by name or index."},
  {"term": "FormData", "definition": "An object that collects a form's named values as key/value pairs."}
 ],
 "visual": {"object": "object-043", "title": "Form data inspector", "caption": "Fill in a live form and see each control's value, checked state and the resulting FormData and object, updated as you type."},
 "examples": [
  DEX("strings-not-numbers", "Values are strings", "Even a number input gives a string; convert before calculating.", """
    <input id="qty" type="number" value="2">
    <input id="price" type="number" value="15">
   """, """
    const qty = document.querySelector("#qty");
    const price = document.querySelector("#price");
    console.log(typeof qty.value, qty.value + price.value);
    console.log(Number(qty.value) * Number(price.value));
    console.log(qty.valueAsNumber + price.valueAsNumber);
   """, ["string 215", "30", "17"], ["Adding two input values and getting \"215\" instead of 17."], "Clear the qty value and log valueAsNumber.", ["value", "type conversion"], "form values", "order form", api="HTMLInputElement.valueAsNumber"),
  DEX("choices", "Checkboxes, radios and selects", "checked tells you about ticks; value tells you which option.", """
    <form id="prefs">
      <label><input type="radio" name="size" value="S"> Small</label>
      <label><input type="radio" name="size" value="M" checked> Medium</label>
      <label><input type="checkbox" name="gift" value="yes"> Gift wrap</label>
      <select name="colour"><option>Red</option><option selected>Blue</option></select>
    </form>
   """, """
    const prefs = document.querySelector("#prefs");
    const { size, gift, colour } = prefs.elements;
    console.log(size.value, gift.checked, gift.value, colour.value);
    gift.checked = true;
    console.log(gift.checked);
   """, ["M false yes Blue", "true"], ["Reading checkbox.value to decide whether it is ticked; value stays \"yes\" either way."], "Select Small from code and print size.value.", ["checked", "radio groups"], "form values", "checkout", api="RadioNodeList.value"),
  DEX("formdata", "Collecting a form with FormData", "FormData reads every named control; unchecked boxes are left out.", """
    <form id="contact">
      <input name="name" value="  Sam Lee ">
      <input name="email" value="sam@example.com">
      <label><input type="checkbox" name="newsletter"> Newsletter</label>
      <input name="internal" value="x" disabled>
    </form>
   """, """
    const data = new FormData(document.querySelector("#contact"));
    const obj = Object.fromEntries(data);
    console.log(Object.keys(obj).join(","));
    console.log(JSON.stringify(obj.name.trim()), data.has("newsletter"));
   """, ["name,email", "\"Sam Lee\" false"], ["Expecting newsletter: false in the object; unchecked boxes and disabled fields are simply missing."], "Tick the checkbox in the HTML and run again.", ["FormData", "Object.fromEntries"], "form values", "contact form", difficulty="intermediate", api="FormData"),
  DEX("getall", "Several checkboxes with one name", "getAll returns every checked value; fromEntries keeps only the last.", """
    <form id="topics">
      <label><input type="checkbox" name="topic" value="css" checked> CSS</label>
      <label><input type="checkbox" name="topic" value="html"> HTML</label>
      <label><input type="checkbox" name="topic" value="js" checked> JS</label>
    </form>
   """, """
    const data = new FormData(document.querySelector("#topics"));
    console.log(data.getAll("topic"));
    console.log(Object.fromEntries(data).topic);
   """, ["[\"css\", \"js\"]", "js"], ["Using Object.fromEntries on a form with repeated names and losing all but the last value."], "Build an object where topic is the full array.", ["getAll", "multi-select"], "form values", "survey", difficulty="advanced", api="FormData.getAll")
 ],
 "exercises": [
  {"type": "A", "slug": "add-two-fields", "title": "The total is 1020", "objective": "Convert input values before adding.", "env": "dom",
   "html": """
    <input id="a" type="number" value="10">
    <input id="b" type="number" value="20">
   """,
   "starter": """
    const a = document.querySelector("#a").value;
    const b = document.querySelector("#b").value;
    const total = a + b;
    console.log("Total:", total);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Total: 30", "Total: 1020", "Total: NaN", "It throws"], "answer": 1, "explanation": "value is always a string, so + joins \"10\" and \"20\"."},
   "instructions": ["Predict, then run.", "Make total the number 30.", "Press **Run Tests**."],
   "sampleInput": "10 and 20", "expectedOutput": "Total: 30",
   "hints": ["Input values are strings.", "Convert each with Number().", "const total = Number(a) + Number(b);"],
   "solution": """
    const a = document.querySelector("#a").value;
    const b = document.querySelector("#b").value;
    const total = Number(a) + Number(b);
    console.log("Total:", total);
   """,
   "tests": [{"name": "Prints Total: 30", "kind": "output", "expect": ["Total: 30"]}, {"name": "total is a number", "kind": "value", "expr": "total", "expect": 30}]},
  {"type": "B", "slug": "read-order", "title": "Read an order form", "objective": "Build an object from different controls.", "env": "dom",
   "html": """
    <form id="order">
      <input name="product" value=" Desk lamp ">
      <input name="qty" type="number" value="3">
      <label><input type="radio" name="ship" value="standard"> Standard</label>
      <label><input type="radio" name="ship" value="express" checked> Express</label>
      <label><input type="checkbox" name="gift" checked> Gift</label>
    </form>
   """,
   "starter": """
    const form = document.querySelector("#order");
    function readOrder(form) {
      // TODO: return { product (trimmed), qty (number), ship, gift (boolean) }
    }
    console.log(JSON.stringify(readOrder(form)));
   """,
   "instructions": ["Complete `readOrder(form)` so it returns `{ product, qty, ship, gift }`.", "`product` is trimmed, `qty` is a number, `ship` is the chosen radio value and `gift` is a boolean.", "Press **Run Tests**."],
   "sampleInput": "the order form", "expectedOutput": "{\"product\":\"Desk lamp\",\"qty\":3,\"ship\":\"express\",\"gift\":true}",
   "hints": ["form.elements.product.value.trim()", "Number(form.elements.qty.value)", "form.elements.gift.checked"],
   "solution": """
    const form = document.querySelector("#order");
    function readOrder(form) {
      const { product, qty, ship, gift } = form.elements;
      return { product: product.value.trim(), qty: Number(qty.value), ship: ship.value, gift: gift.checked };
    }
    console.log(JSON.stringify(readOrder(form)));
   """,
   "tests": [{"name": "Prints the order", "kind": "output", "expect": ["{\"product\":\"Desk lamp\",\"qty\":3,\"ship\":\"express\",\"gift\":true}"]}, {"name": "Follows changes", "kind": "value", "expr": "(form.elements.gift.checked = false, form.elements.qty.value = \"5\", [readOrder(form).gift, readOrder(form).qty])", "expect": [False, 5]}]},
  {"type": "C", "slug": "form-to-object", "title": "A complete form reader", "objective": "Turn any form into an object, keeping repeated names as arrays.", "env": "dom",
   "html": """
    <form id="profile">
      <input name="user" value="ada">
      <label><input type="checkbox" name="lang" value="js" checked> JS</label>
      <label><input type="checkbox" name="lang" value="py" checked> Python</label>
      <label><input type="checkbox" name="lang" value="go"> Go</label>
    </form>
   """,
   "starter": """
    // Write formToObject(form): uses FormData; a key that appears once
    // gets its value, a key that appears more than once gets an array.
   """,
   "instructions": ["Write `formToObject(form)` using `FormData`.", "Keys that appear once map to a string; keys that appear several times map to an array of all their values.", "Log `JSON.stringify(formToObject(document.querySelector(\"#profile\")))`, then press **Run Tests**."],
   "sampleInput": "the profile form", "expectedOutput": "{\"user\":\"ada\",\"lang\":[\"js\",\"py\"]}",
   "hints": ["Loop over data.keys(), skipping keys you have seen.", "data.getAll(key) gives every value.", "obj[key] = all.length > 1 ? all : all[0];"],
   "solution": """
    function formToObject(form) {
      const data = new FormData(form);
      const obj = {};
      for (const key of new Set(data.keys())) {
        const all = data.getAll(key);
        obj[key] = all.length > 1 ? all : all[0];
      }
      return obj;
    }
    console.log(JSON.stringify(formToObject(document.querySelector("#profile"))));
   """,
   "tests": [{"name": "Prints the object", "kind": "output", "expect": ["{\"user\":\"ada\",\"lang\":[\"js\",\"py\"]}"]}, {"name": "One checked value stays a string", "kind": "value", "expr": "(document.querySelectorAll('[name=\"lang\"]')[1].checked = false, formToObject(document.querySelector(\"#profile\")).lang)", "expect": "js"}]}
 ],
 "prediction": {"code": "// HTML: <input type=\"checkbox\" id=\"c\" value=\"on-sale\">\nconst c = document.getElementById(\"c\");\nconsole.log(c.value, c.checked);\n", "question": "What is printed?", "options": ["on-sale true", "on-sale false", "false false", "\"\" false"], "answer": 1, "explanation": "value is the text from the value attribute whether or not the box is ticked. It is not ticked, so checked is false."},
 "debugging": "debug-061",
 "scenario": {"title": "Order forms", "text": "An online shop reads quantity, size and gift-wrap choices from the product form, converts quantity to a number, and builds an order object before sending it. Unchecked boxes are handled explicitly so the server always gets true or false.", "code": "const raw = { qty: \"2\", size: \"M\" };\nconst order = { qty: Number(raw.qty), size: raw.size, gift: \"gift\" in raw };\nconsole.log(JSON.stringify(order));\n"},
 "quiz": [
  Q("q-061-1", "Concept", "What type is input.value for <input type=\"number\">?", ["number", "string", "bigint", "It depends on the content"], 1, ["Always a string.", "Correct.", "No.", "It is always a string."]),
  Q("q-061-2", "Predict the output", "Two number inputs hold 4 and 5. What does a.value + b.value give?", ["9", "\"45\"", "NaN", "20"], 1, ["Strings join.", "Correct.", "Not here.", "No multiplication."]),
  Q("q-061-3", "Concept", "How do you tell whether a checkbox is ticked?", ["checkbox.value", "checkbox.checked", "checkbox.selected", "checkbox.on"], 1, ["value is the label value.", "Correct.", "That is for options.", "Not a property."]),
  Q("q-061-4", "Identify the bug", "Why is newsletter missing from the object?", ["Unchecked checkboxes are not included in FormData", "FormData ignores checkboxes", "fromEntries skips booleans", "The name must be in quotes"], 0, ["Correct.", "It includes checked ones.", "No booleans are involved.", "Not related."], "const obj = Object.fromEntries(new FormData(form));\nconsole.log(obj.newsletter); // undefined"),
  Q("q-061-5", "Concept", "How do you read the selected radio in a group named plan?", ["form.elements.plan.value", "form.plan.checked", "document.querySelector(\"[name=plan]\").value", "form.elements.plan[0].value"], 0, ["Correct.", "Not for a group.", "Gives the first radio, not the chosen one.", "Always the first radio."]),
  Q("q-061-6", "Compare two solutions", "Several checkboxes share name=\"tag\". Which reads all checked values?", ["Object.fromEntries(new FormData(form)).tag", "new FormData(form).getAll(\"tag\")", "form.elements.tag.value", "form.tag.checked"], 1, ["Keeps only the last.", "Correct.", "For radios; checkboxes give an empty string.", "Not a single value."])
 ],
 "summary": ["Form values are strings; convert numbers on read.", "Checkboxes and radios report checked; value is their label.", "form.elements finds controls by name.", "FormData collects a whole form; unchecked and disabled fields are left out."],
 "relatedProject": "project-09", "next": "lesson-062",
 "prompts": PR("reading form values", "Explain how to read text, number, select, checkbox and radio values, and FormData.", "Give me six short form-reading programs and ask what each prints.", "My total of two input fields shows 1020 instead of 30.", "Create three exercises that read forms into objects with exact expected output.", "Review my form-reading code for string/number mistakes and missing checkbox handling.")
}
D61 = {"id": "debug-061", "slug": "always-subscribed", "lesson": "lesson-061", "level": 3, "category": "Checkboxes", "title": "Everyone is subscribed", "env": "dom",
 "html": """
  <form id="f">
    <input name="email" value="kim@example.com">
    <label><input type="checkbox" name="subscribe" value="yes"> Subscribe</label>
  </form>
 """,
 "problem": "People who leave the Subscribe box empty are still added to the mailing list.",
 "reproduce": ["Press **Run Code**.", "Log subscribe.value and subscribe.checked.", "Ask what makes the condition true."],
 "expected": "kim@example.com subscribed: false", "actual": "kim@example.com subscribed: true",
 "broken": """
  const form = document.getElementById("f");
  function readSignup(form) {
    const { email, subscribe } = form.elements;
    return { email: email.value, subscribed: Boolean(subscribe.value) };
  }
  const signup = readSignup(form);
  console.log(signup.email, "subscribed:", signup.subscribed);
 """,
 "fixed": """
  const form = document.getElementById("f");
  function readSignup(form) {
    const { email, subscribe } = form.elements;
    return { email: email.value, subscribed: subscribe.checked };
  }
  const signup = readSignup(form);
  console.log(signup.email, "subscribed:", signup.subscribed);
 """,
 "hints": ["What is subscribe.value when the box is empty?", "value is \"yes\" whether or not it is ticked, and \"yes\" is truthy.", "Read checked instead."],
 "tests": [{"name": "Not subscribed when unticked", "kind": "output", "expect": ["kim@example.com subscribed: false"]}, {"name": "Subscribed when ticked", "kind": "value", "expr": "(form.elements.subscribe.checked = true, readSignup(form).subscribed)", "expect": True}],
 "rootCause": "The code read the checkbox's value, which is the fixed string \"yes\", instead of its checked state.",
 "prevention": ["Use checked for checkboxes and radios.", "Log both value and checked when a checkbox misbehaves.", "Test the unticked case, not only the ticked one."]}

# ------------------------------------------------------------------ Lesson 62
L62 = {
 "number": 62,
 "openingQuestion": "Should a search box react to every key press, or only when you press Enter? And what stops a form from reloading the page?",
 "objective": "Choose between input, change and submit events, handle form submission with preventDefault, and reset forms safely.",
 "prerequisites": ["lesson-061", "lesson-057"], "estimatedMinutes": 45, "skills": ["forms", "form-events"],
 "starter": {"code": "const form = document.querySelector(\"#search\");\nform.addEventListener(\"submit\", (event) => {\n  event.preventDefault();\n  console.log(\"Searching for\", form.elements.q.value);\n});\nform.elements.q.value = \"lamps\";\nform.requestSubmit();\n",
  "html": "<form id=\"search\">\n  <input name=\"q\" placeholder=\"Search\">\n  <button>Search</button>\n</form>\n",
  "note": "Listen for submit on the form, not click on the button, and call preventDefault so the browser does not reload the page."},
 "beginner": [
  "The **input** event fires on every change to a field's value: each key typed, each paste. Use it for live feedback such as character counts or instant search.",
  "The **change** event fires when the person commits a change: leaving a text box, picking a select option, ticking a checkbox.",
  "The **submit** event fires on the `<form>` when the person presses Enter in a field or clicks the submit button. Listen on the form so both ways are handled.",
  "Without `event.preventDefault()`, submitting a form sends it and loads a new page. In JavaScript apps you cancel that and handle the data yourself."
 ],
 "professional": [
  "`form.requestSubmit()` behaves like a real submission: it runs validation and fires `submit`. `form.submit()` skips both, so listeners never run.",
  "A `<button>` inside a form defaults to `type=\"submit\"`. Give non-submit buttons `type=\"button\"` or they will submit the form.",
  "`event.submitter` tells you which button submitted the form, useful for Save versus Save as draft.",
  "For expensive work on `input` (network search), debounce: wait until typing pauses (Lesson 77 covers timers) instead of running on every key."
 ],
 "definitions": [
  {"term": "input event", "definition": "Fires every time a field's value changes."},
  {"term": "change event", "definition": "Fires when a change is committed, such as leaving a field or choosing an option."},
  {"term": "submit event", "definition": "Fires on a form when it is submitted with Enter or a submit button."},
  {"term": "requestSubmit", "definition": "A form method that submits the form the way a user would, including validation and the submit event."},
  {"term": "form.reset", "definition": "A method that puts every control back to its initial value."}
 ],
 "visual": {"object": "object-043", "title": "Form data inspector", "caption": "Type, change and submit a live form and watch the timeline of input, change and submit events next to the form data."},
 "examples": [
  DEX("char-count", "Live character count", "input fires on every edit, so the counter stays current.", """
    <textarea id="bio" maxlength="40"></textarea>
    <p id="left">40 left</p>
   """, """
    const bio = document.querySelector("#bio");
    const left = document.querySelector("#left");
    bio.addEventListener("input", () => {
      left.textContent = (40 - bio.value.length) + " left";
    });
    bio.value = "Hello";
    bio.dispatchEvent(new Event("input"));
    console.log(left.textContent);
   """, ["35 left"], ["Using change, which only updates after the person leaves the field."], "Turn the text red when fewer than 10 characters are left.", ["input event", "live feedback"], "form events", "profile editor", api="HTMLElement input event"),
  DEX("input-vs-change", "input versus change", "Typing fires input many times; change fires once when committed.", """
    <input id="city">
   """, """
    const city = document.querySelector("#city");
    const log = [];
    city.addEventListener("input", () => log.push("input:" + city.value));
    city.addEventListener("change", () => log.push("change:" + city.value));
    for (const text of ["P", "Pa", "Par"]) {
      city.value = text;
      city.dispatchEvent(new Event("input"));
    }
    city.dispatchEvent(new Event("change"));
    console.log(log.join(" "));
   """, ["input:P input:Pa input:Par change:Par"], ["Running an expensive search on input without debouncing."], "Add a keydown listener and see where it fits.", ["input", "change"], "form events", "address form", difficulty="intermediate", api="HTMLElement change event"),
  DEX("submit", "Handling submit", "One submit listener handles Enter and the button; preventDefault keeps the page.", """
    <form id="todo">
      <input name="task">
      <button>Add</button>
    </form>
    <ul id="list"></ul>
   """, """
    const form = document.querySelector("#todo");
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const li = document.createElement("li");
      li.textContent = form.elements.task.value;
      document.querySelector("#list").append(li);
      form.reset();
    });
    form.elements.task.value = "Water plants";
    form.requestSubmit();
    console.log(document.querySelector("#list").textContent, JSON.stringify(form.elements.task.value));
   """, ["Water plants \"\""], ["Listening for click on the button and missing submissions made with Enter."], "Ignore empty tasks.", ["submit", "preventDefault", "reset"], "form events", "to-do app", api="HTMLFormElement.requestSubmit", preview="An empty field and a list with Water plants"),
  DEX("submitter", "Which button submitted?", "event.submitter tells two submit buttons apart.", """
    <form id="post">
      <input name="title" value="Spring sale">
      <button name="mode" value="draft">Save draft</button>
      <button name="mode" value="publish">Publish</button>
    </form>
   """, """
    const form = document.querySelector("#post");
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      console.log(event.submitter.value, "->", form.elements.title.value);
    });
    const [draft, publish] = form.querySelectorAll("button");
    form.requestSubmit(publish);
    form.requestSubmit(draft);
   """, ["publish -> Spring sale", "draft -> Spring sale"], ["Adding click listeners to both buttons and duplicating the submit logic."], "Disable both buttons while saving.", ["submitter", "requestSubmit"], "form events", "blog editor", difficulty="advanced", api="SubmitEvent.submitter")
 ],
 "exercises": [
  {"type": "A", "slug": "stop-reload", "title": "The form reloads the page", "objective": "Cancel the default submission.", "env": "dom",
   "html": """
    <form id="login">
      <input name="user" value="ada">
      <button>Sign in</button>
    </form>
   """,
   "starter": """
    let signedIn = null;
    const form = document.querySelector("#login");
    form.addEventListener("submit", () => {
      signedIn = form.elements.user.value;
    });
    form.requestSubmit();
    console.log("Signed in as", signedIn);
   """,
   "prediction": {"question": "What happens with the starter?", "options": ["Nothing else: the page stays as it is", "The browser also performs its default action: sending the form and loading a new page", "The submit listener never runs", "It throws"], "answer": 1, "explanation": "Without preventDefault the browser sends the form and loads a new page, throwing away the app's state. (The preview stops the navigation and prints a note instead, and the tests check whether the default was cancelled.)"},
   "instructions": ["Predict, then run.", "Cancel the browser's default submission inside the listener.", "Press **Run Tests**."],
   "sampleInput": "submit", "expectedOutput": "Signed in as ada",
   "hints": ["The listener receives an event object.", "Which method cancels a default action?", "event.preventDefault();"],
   "solution": """
    let signedIn = null;
    const form = document.querySelector("#login");
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      signedIn = form.elements.user.value;
    });
    form.requestSubmit();
    console.log("Signed in as", signedIn);
   """,
   "tests": [{"name": "Prints Signed in as ada", "kind": "output", "expect": ["Signed in as ada"]}, {"name": "signedIn is set", "kind": "value", "expr": "signedIn", "expect": "ada"}, {"name": "The default submission is cancelled", "kind": "value", "expr": "(() => { const e = new SubmitEvent(\"submit\", { cancelable: true }); form.dispatchEvent(e); return e.defaultPrevented; })()", "expect": True}]},
  {"type": "B", "slug": "live-filter", "title": "Live filter", "objective": "React to every keystroke with input.", "env": "dom",
   "html": """
    <input id="filter" placeholder="Filter">
    <ul id="fruits">
      <li>Apple</li>
      <li>Apricot</li>
      <li>Banana</li>
      <li>Cherry</li>
    </ul>
   """,
   "starter": """
    const filter = document.querySelector("#filter");
    const items = [...document.querySelectorAll("#fruits li")];
    // TODO: on input, hide every li whose text does not include the filter
    // text (ignore case)
    filter.value = "ap";
    filter.dispatchEvent(new Event("input"));
    console.log(items.filter((li) => !li.hidden).map((li) => li.textContent).join(", "));
   """,
   "instructions": ["Add an `input` listener to `#filter`.", "Hide (with `hidden`) each li whose text does not include the filter text, ignoring case. Show the others.", "Press **Run Tests**."],
   "sampleInput": "ap", "expectedOutput": "Apple, Apricot",
   "hints": ["const q = filter.value.toLowerCase();", "li.hidden = !li.textContent.toLowerCase().includes(q);", "Loop over items inside the listener."],
   "solution": """
    const filter = document.querySelector("#filter");
    const items = [...document.querySelectorAll("#fruits li")];
    filter.addEventListener("input", () => {
      const q = filter.value.trim().toLowerCase();
      for (const li of items) li.hidden = !li.textContent.toLowerCase().includes(q);
    });
    filter.value = "ap";
    filter.dispatchEvent(new Event("input"));
    console.log(items.filter((li) => !li.hidden).map((li) => li.textContent).join(", "));
   """,
   "tests": [{"name": "Shows matching fruit", "kind": "output", "expect": ["Apple, Apricot"]}, {"name": "Empty filter shows all", "kind": "value", "expr": "(filter.value = \"\", filter.dispatchEvent(new Event(\"input\")), items.filter((li) => !li.hidden).length)", "expect": 4}]},
  {"type": "C", "slug": "comment-form", "title": "A comment form", "objective": "Handle submit, validate emptiness and reset.", "env": "dom",
   "html": """
    <form id="comment">
      <textarea name="text"></textarea>
      <button>Post</button>
    </form>
    <ol id="comments"></ol>
   """,
   "starter": """
    // On submit: prevent the default, ignore text that is empty after trim,
    // otherwise add an li with the trimmed text to #comments and reset the form.
    // Then submit "  Nice post! " and an empty comment, and log the count.
   """,
   "instructions": ["Handle the form's `submit` event and call preventDefault.", "Ignore comments that are empty after trimming; otherwise add an li with the trimmed text and reset the form.", "Submit `  Nice post! ` and then an empty comment, log the number of comments, then press **Run Tests**."],
   "sampleInput": "\"  Nice post! \", then \"\"", "expectedOutput": "1",
   "hints": ["const text = form.elements.text.value.trim();", "if (!text) return;", "form.reset() clears the textarea."],
   "solution": """
    const form = document.querySelector("#comment");
    const list = document.querySelector("#comments");
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const text = form.elements.text.value.trim();
      if (!text) return;
      const li = document.createElement("li");
      li.textContent = text;
      list.append(li);
      form.reset();
    });
    form.elements.text.value = "  Nice post! ";
    form.requestSubmit();
    form.requestSubmit();
    console.log(list.children.length);
   """,
   "tests": [{"name": "Prints 1", "kind": "output", "expect": ["1"]}, {"name": "Text is trimmed", "kind": "value", "expr": "document.querySelector(\"#comments li\").textContent", "expect": "Nice post!"}, {"name": "The form was reset", "kind": "value", "expr": "document.querySelector(\"#comment textarea\").value", "expect": ""}]}
 ],
 "prediction": {"code": "// HTML: <form id=\"f\"><input name=\"x\"><button type=\"button\" id=\"b\">Go</button></form>\nconst f = document.getElementById(\"f\");\nf.addEventListener(\"submit\", (e) => { e.preventDefault(); console.log(\"submit\"); });\ndocument.getElementById(\"b\").click();\nconsole.log(\"done\");\n", "question": "What is printed?", "options": ["submit, done", "done", "submit", "Nothing"], "answer": 1, "explanation": "type=\"button\" makes the button an ordinary button, so clicking it does not submit the form."},
 "debugging": "debug-062",
 "scenario": {"title": "Search as you type", "text": "Product search shows suggestions while you type (input, debounced), saves filters when a drop-down changes (change), and runs the full search when you press Enter (submit with preventDefault). Each event matches a different moment in the interaction.", "code": "const events = [\"input\", \"input\", \"input\", \"change\", \"submit\"];\nconsole.log(events.map((e) => e === \"input\" ? \"suggest\" : e === \"change\" ? \"save filter\" : \"search\").join(\" -> \"));\n"},
 "quiz": [
  Q("q-062-1", "Concept", "Which event fires on every keystroke in a text field?", ["change", "input", "submit", "blur"], 1, ["Only when committed.", "Correct.", "Only on the form.", "When focus leaves."]),
  Q("q-062-2", "Concept", "Where should you listen for a form being submitted?", ["click on the submit button", "submit on the form", "keydown on every input", "change on the form"], 1, ["Misses Enter key submissions.", "Correct.", "Fragile.", "Not submission."]),
  Q("q-062-3", "Identify the bug", "Why does clicking Clear submit the form?", ["Buttons in forms default to type=\"submit\"", "Clear is a reserved word", "click always submits", "reset() submits"], 0, ["Correct: add type=\"button\".", "No.", "Only submit buttons.", "It does not."], '<form>\n  <input name="q">\n  <button id="clear">Clear</button>\n</form>'),
  Q("q-062-4", "Concept", "What does form.submit() skip that form.requestSubmit() does not?", ["Nothing", "Validation and the submit event", "Sending data", "Resetting"], 1, ["It skips both.", "Correct.", "It sends.", "Neither resets."]),
  Q("q-062-5", "Predict the output", "A field has input and change listeners that log their names. The code sets value and dispatches input twice, then change once. What is logged?", ["input input change", "change", "input change", "change input input"], 0, ["Correct.", "Input listeners ran too.", "Two inputs were dispatched.", "Wrong order."]),
  Q("q-062-6", "Compare two solutions", "A search box calls a slow server. Which is better?", ["Call the server on every input event", "Debounce input events, and search immediately on submit", "Only search on page load", "Poll the field every 10 ms"], 1, ["Floods the server.", "Correct.", "Ignores typing.", "Wasteful."])
 ],
 "summary": ["input fires on every edit; change fires when the edit is committed.", "Listen for submit on the form and call preventDefault.", "requestSubmit simulates a real submission; buttons default to submit.", "reset returns a form to its initial values."],
 "relatedProject": "project-09", "next": "lesson-063",
 "prompts": PR("form events", "Explain input, change and submit events and preventDefault with a small form.", "Give me six form-event programs and ask what each logs and in which order.", "My form reloads the page whenever I press Enter.", "Create three exercises that use input, change and submit with exact expected output.", "Review my form handling code for click-instead-of-submit and missing preventDefault.")
}
D62 = {"id": "debug-062", "slug": "enter-key-ignored", "lesson": "lesson-062", "level": 3, "category": "Form submission", "title": "Pressing Enter does not add the item", "env": "dom",
 "html": """
  <form id="f">
    <input name="entry" value="Milk">
    <button id="add">Add</button>
  </form>
  <ul id="list"></ul>
 """,
 "problem": "Clicking Add works, but pressing Enter in the field reloads the page instead of adding the item.",
 "reproduce": ["Press **Run Code** (it submits the form the way Enter does).", "Notice which listener runs.", "Ask which event Enter triggers."],
 "expected": "Items: 1", "actual": "Items: 0 (and in a real page, a reload)",
 "broken": """
  const form = document.getElementById("f");
  const list = document.getElementById("list");
  document.getElementById("add").addEventListener("click", (event) => {
    event.preventDefault();
    const li = document.createElement("li");
    li.textContent = form.elements.entry.value;
    list.append(li);
  });
  form.requestSubmit();
  console.log("Items: " + list.children.length);
 """,
 "fixed": """
  const form = document.getElementById("f");
  const list = document.getElementById("list");
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const li = document.createElement("li");
    li.textContent = form.elements.entry.value;
    list.append(li);
  });
  form.requestSubmit();
  console.log("Items: " + list.children.length);
 """,
 "hints": ["Pressing Enter in a field submits the form without clicking the button.", "The click listener never runs for Enter, so nothing prevents the default.", "Listen for submit on the form instead of click on the button."],
 "tests": [{"name": "Prints Items: 1", "kind": "output", "expect": ["Items: 1"]}, {"name": "The item was added", "kind": "value", "expr": "list.textContent", "expect": "Milk"}, {"name": "The default submission is cancelled", "kind": "value", "expr": "(() => { const e = new SubmitEvent(\"submit\", { cancelable: true }); form.dispatchEvent(e); return e.defaultPrevented; })()", "expect": True}],
 "rootCause": "The logic was attached to the button's click event. Submitting with Enter fires submit on the form, which had no listener, so the browser performed its default navigation.",
 "prevention": ["Handle form submissions with the form's submit event.", "Always call preventDefault in JavaScript-handled forms.", "Test both the button and the Enter key."]}

# ------------------------------------------------------------------ Lesson 63
L63 = {
 "number": 63,
 "openingQuestion": "Before writing any validation code, what can the browser already check for you?",
 "objective": "Use HTML validation attributes, read the validity state and checkValidity from JavaScript, and style and report invalid fields.",
 "prerequisites": ["lesson-062"], "estimatedMinutes": 40, "skills": ["forms", "validation"],
 "starter": {"code": "const email = document.querySelector(\"#email\");\nconsole.log(email.checkValidity(), email.validity.valueMissing);\nemail.value = \"not-an-email\";\nconsole.log(email.checkValidity(), email.validity.typeMismatch);\nemail.value = \"kim@example.com\";\nconsole.log(email.checkValidity());\n",
  "html": "<input id=\"email\" type=\"email\" required>\n",
  "note": "required and type=\"email\" are checked by the browser. JavaScript can ask whether a field is valid and why not."},
 "beginner": [
  "HTML can describe rules: `required`, `type=\"email\"`, `type=\"number\"` with `min` and `max`, `minlength`, `maxlength` and `pattern`.",
  "When a form is submitted, the browser checks these rules first. If any fail it shows a message and does **not** fire `submit`.",
  "From JavaScript, `field.checkValidity()` returns `true` or `false`, and `form.checkValidity()` checks every field at once.",
  "`field.validity` explains the result with flags such as `valueMissing`, `typeMismatch`, `tooShort`, `rangeOverflow` and `patternMismatch`."
 ],
 "professional": [
  "An invalid field fires an `invalid` event (which does not bubble; listen with capture on the form). Use it to show your own messages.",
  "`novalidate` on the form turns off the browser's pop-ups while keeping the validity API, which lets you show inline messages instead.",
  "CSS `:invalid` and `:user-invalid` style invalid fields; `:user-invalid` waits until the person has interacted, so empty required fields are not red on page load.",
  "`validationMessage` is localised and differs between browsers. Show it, but never compare against its exact text in code or tests; check `validity` flags instead."
 ],
 "definitions": [
  {"term": "Constraint validation", "definition": "The browser's built-in checking of rules such as required, type, min, max and pattern."},
  {"term": "checkValidity", "definition": "A method that returns whether a field or form passes its constraints, firing invalid events for failures."},
  {"term": "ValidityState", "definition": "The object in field.validity with a flag for each kind of failure and a valid summary flag."},
  {"term": "pattern attribute", "definition": "A regular expression the whole value must match."},
  {"term": "novalidate", "definition": "A form attribute that turns off automatic validation on submit."}
 ],
 "visual": {"object": "object-044", "title": "Input validation laboratory", "caption": "Change the attributes and the value of a field and see each validity flag, checkValidity and the :invalid styling update."},
 "examples": [
  DEX("flags", "Reading validity flags", "Each rule has its own flag, so you know exactly what is wrong.", """
    <input id="age" type="number" min="18" max="120" required>
   """, """
    const age = document.querySelector("#age");
    for (const value of ["", "12", "200", "30"]) {
      age.value = value;
      const v = age.validity;
      console.log(JSON.stringify(value), v.valueMissing, v.rangeUnderflow, v.rangeOverflow, v.valid);
    }
   """, ["\"\" true false false false", "\"12\" false true false false", "\"200\" false false true false", "\"30\" false false false true"], ["Writing your own range check when min and max already exist."], "Add step=\"5\" and try 31.", ["validity", "min and max"], "native validation", "registration form", api="ValidityState"),
  DEX("pattern", "Patterns and lengths", "pattern must match the whole value; minlength checks length.", """
    <input id="code" pattern="[A-Z]{3}-[0-9]{2}">
    <input id="pass" minlength="8">
   """, """
    const code = document.querySelector("#code");
    for (const value of ["ABC-12", "abc-12", "ABC-123"]) {
      code.value = value;
      console.log(value, code.validity.patternMismatch);
    }
    const pass = document.querySelector("#pass");
    pass.value = "short";
    console.log(pass.checkValidity());
   """, ["ABC-12 false", "abc-12 true", "ABC-123 true", "true"], ["Expecting minlength to fail for a value set from code; length limits are only checked after the person edits the field."], "Make the pattern accept lower case letters too.", ["pattern", "minlength"], "native validation", "voucher codes", difficulty="intermediate", api="ValidityState.patternMismatch"),
  DEX("form-check", "Blocking submission", "If any field is invalid, requestSubmit fires invalid events and no submit.", """
    <form id="f">
      <input name="name" required>
      <input name="email" type="email" required>
      <button>Send</button>
    </form>
   """, """
    const form = document.querySelector("#f");
    form.addEventListener("submit", (e) => { e.preventDefault(); console.log("submitted"); });
    form.addEventListener("invalid", (e) => console.log("invalid:", e.target.name), true);
    form.requestSubmit();
    form.elements.name.value = "Kim";
    form.elements.email.value = "kim@example.com";
    console.log(form.checkValidity());
    form.requestSubmit();
   """, ["invalid: name", "invalid: email", "true", "submitted"], ["Listening for invalid on the form without capture: invalid does not bubble."], "Add novalidate and see what changes.", ["checkValidity", "invalid event"], "native validation", "contact form", difficulty="intermediate", api="HTMLFormElement.checkValidity"),
  DEX("css-state", "Styling from validity", "The :invalid pseudo-class follows validity, so CSS can mark fields.", """
    <input id="zip" required pattern="[0-9]{5}">
   """, """
    const zip = document.querySelector("#zip");
    console.log(zip.matches(":invalid"));
    zip.value = "90210";
    console.log(zip.matches(":invalid"), zip.matches(":valid"));
   """, ["true", "false true"], ["Showing every empty required field as an error before the person has typed anything."], "Use :user-invalid in the CSS panel.", [":invalid", "CSS state"], "native validation", "shipping form", css="input:invalid { border: 2px solid crimson; }\ninput:valid { border: 2px solid seagreen; }", api="CSS :invalid")
 ],
 "exercises": [
  {"type": "A", "slug": "required-attribute", "title": "Make the field required", "objective": "Let the browser enforce a rule.", "env": "dom",
   "html": """
    <form id="f">
      <input name="name">
      <button>Join</button>
    </form>
   """,
   "starter": """
    const form = document.querySelector("#f");
    const name = form.elements.name;
    console.log(name.checkValidity());
   """,
   "prediction": {"question": "What does the starter print for the empty field?", "options": ["true", "false", "undefined", "It throws"], "answer": 0, "explanation": "There are no constraints on the field, so an empty value is valid."},
   "instructions": ["Predict, then run.", "Add the `required` constraint to the field from JavaScript (set the property or the attribute) before checking it.", "Press **Run Tests**."],
   "sampleInput": "an empty field", "expectedOutput": "false",
   "hints": ["Fields have a required property.", "name.required = true;", "Do it before checkValidity()."],
   "solution": """
    const form = document.querySelector("#f");
    const name = form.elements.name;
    name.required = true;
    console.log(name.checkValidity());
   """,
   "tests": [{"name": "Prints false", "kind": "output", "expect": ["false"]}, {"name": "Valid once filled", "kind": "value", "expr": "(name.value = \"Ada\", form.checkValidity())", "expect": True}]},
  {"type": "B", "slug": "explain-error", "title": "Explain the problem", "objective": "Map validity flags to messages.", "env": "dom",
   "html": """
    <input id="qty" type="number" min="1" max="10" required>
   """,
   "starter": """
    const qty = document.querySelector("#qty");
    function problem(field) {
      // TODO: return "Required", "Too small", "Too big" or "OK"
      // using field.validity
    }
    for (const v of ["", "0", "11", "4"]) {
      qty.value = v;
      console.log(problem(qty));
    }
   """,
   "instructions": ["Complete `problem(field)` using `field.validity`.", "Return `Required`, `Too small`, `Too big`, or `OK`.", "Press **Run Tests**."],
   "sampleInput": "\"\", 0, 11, 4", "expectedOutput": "Required\nToo small\nToo big\nOK",
   "hints": ["validity.valueMissing", "validity.rangeUnderflow and rangeOverflow", "Check them in order and return \"OK\" at the end."],
   "solution": """
    const qty = document.querySelector("#qty");
    function problem(field) {
      const v = field.validity;
      if (v.valueMissing) return "Required";
      if (v.rangeUnderflow) return "Too small";
      if (v.rangeOverflow) return "Too big";
      return "OK";
    }
    for (const v of ["", "0", "11", "4"]) {
      qty.value = v;
      console.log(problem(qty));
    }
   """,
   "tests": [{"name": "Prints each problem", "kind": "output", "expect": ["Required", "Too small", "Too big", "OK"]}, {"name": "Uses validity", "kind": "check", "code": r"return /validity/.test(__jspa.source)", "expectText": "reads field.validity"}]},
  {"type": "C", "slug": "error-summary", "title": "An error summary", "objective": "Collect every invalid field on submit.", "env": "dom",
   "html": """
    <form id="signup" novalidate>
      <input name="user" required minlength="3">
      <input name="email" type="email" required>
      <input name="age" type="number" min="13">
      <button>Create account</button>
    </form>
   """,
   "starter": """
    // Write invalidNames(form): returns the names of every invalid control
    // (in order). Then set user to "Al", email to "al@example.com",
    // age to "9" and log invalidNames(form).join(", ").
   """,
   "instructions": ["Write `invalidNames(form)` that returns the `name` of every control in `form.elements` whose `validity.valid` is false.", "Set user to `Al`, email to `al@example.com` and age to `9`, then log the names joined with `, `.", "Note: minlength is only checked after a person edits a field, so `Al` counts as valid here. Press **Run Tests**."],
   "sampleInput": "Al, al@example.com, 9", "expectedOutput": "age",
   "hints": ["[...form.elements] gives every control, including the button.", "Filter by !el.validity.valid and keep only those with a name.", "map((el) => el.name)"],
   "solution": """
    function invalidNames(form) {
      return [...form.elements].filter((el) => el.name && !el.validity.valid).map((el) => el.name);
    }
    const form = document.querySelector("#signup");
    form.elements.user.value = "Al";
    form.elements.email.value = "al@example.com";
    form.elements.age.value = "9";
    console.log(invalidNames(form).join(", "));
   """,
   "tests": [{"name": "Prints age", "kind": "output", "expect": ["age"]}, {"name": "Finds several", "kind": "value", "expr": "(form.elements.user.value = \"\", form.elements.email.value = \"x\", invalidNames(form))", "expect": ["user", "email", "age"]}]}
 ],
 "prediction": {"code": "// HTML: <input id=\"n\" type=\"number\" max=\"5\">\nconst n = document.getElementById(\"n\");\nn.value = \"\";\nconsole.log(n.checkValidity());\nn.value = \"9\";\nconsole.log(n.checkValidity());\n", "question": "What is printed?", "options": ["false, false", "true, false", "true, true", "false, true"], "answer": 1, "explanation": "An empty field is valid unless it is required. 9 is above max, so the second check fails."},
 "debugging": "debug-063",
 "scenario": {"title": "Checkout forms", "text": "Payment pages mark the card fields with required, inputmode and pattern so the browser catches empty or malformed values before any script runs. JavaScript adds friendlier inline messages using the same validity flags, and the server checks everything again.", "code": "const rules = [\"required\", \"pattern\", \"min/max\", \"type=email\"];\nconsole.log(\"Browser checks:\", rules.join(\", \"));\nconsole.log(\"Server still validates: true\");\n"},
 "quiz": [
  Q("q-063-1", "Concept", "What does the browser do when a required field is empty and the form is submitted?", ["Submits anyway", "Shows a message and does not fire submit", "Clears the form", "Reloads"], 1, ["It blocks it.", "Correct.", "No.", "No."]),
  Q("q-063-2", "Concept", "Which flag is true when a type=\"email\" field holds \"abc\"?", ["valueMissing", "typeMismatch", "patternMismatch", "tooShort"], 1, ["It has a value.", "Correct.", "No pattern was set.", "No minlength."]),
  Q("q-063-3", "Predict the output", "An input has pattern=\"[0-9]{3}\" and value \"1234\". What is validity.patternMismatch?", ["false", "true", "undefined", "It throws"], 1, ["The pattern must match the whole value.", "Correct.", "It is a boolean.", "No."]),
  Q("q-063-4", "Identify the bug", "Why does this listener never run?", ["invalid does not bubble, so a non-capture listener on the form misses it", "invalid is not an event", "checkValidity does not fire events", "forms cannot listen"], 0, ["Correct: add { capture: true }.", "It is.", "It fires invalid on failing fields.", "They can."], 'form.addEventListener("invalid", show);\nform.checkValidity();'),
  Q("q-063-5", "Concept", "Why should tests not compare validationMessage text?", ["It is always empty", "It differs between browsers and languages", "It is read-only", "It contains HTML"], 1, ["It is set for invalid fields.", "Correct.", "Read-only is fine to compare.", "It is text."]),
  Q("q-063-6", "Compare two solutions", "Which approach is best for a sign-up form?", ["Only JavaScript checks", "HTML constraints plus validity-based messages, and server-side validation", "Only HTML constraints", "Only server checks"], 1, ["Duplicates the browser.", "Correct.", "Messages are generic and client checks can be bypassed.", "Slow feedback."])
 ],
 "summary": ["HTML attributes describe validation rules.", "The browser blocks invalid submissions before submit fires.", "checkValidity and validity flags expose the result to JavaScript.", "Client checks help people; the server must still validate."],
 "relatedProject": "project-09", "next": "lesson-064",
 "prompts": PR("native form validation", "Explain required, type, min, max, pattern and the validity API with a small form.", "Give me six fields with values and ask which validity flags are true.", "My invalid listener on the form never runs.", "Create three exercises that read validity flags with exact expected output.", "Review my form markup and suggest built-in constraints that replace custom code.")
}
D63 = {"id": "debug-063", "slug": "zero-quantity-accepted", "lesson": "lesson-063", "level": 3, "category": "Constraints", "title": "A quantity of 0 is accepted", "env": "dom",
 "html": """
  <form id="f">
    <input name="qty" type="number" min="1" value="0" required>
    <button>Order</button>
  </form>
 """,
 "problem": "The order form should refuse a quantity of 0, but the order is placed.",
 "reproduce": ["Press **Run Code**.", "Log form.noValidate and form.checkValidity().", "Ask what turned validation off."],
 "expected": "blocked", "actual": "ordered 0",
 "broken": """
  const form = document.getElementById("f");
  form.noValidate = true;
  let result = "blocked";
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    result = "ordered " + form.elements.qty.value;
  });
  form.requestSubmit();
  console.log(result);
 """,
 "fixed": """
  const form = document.getElementById("f");
  form.noValidate = true;
  let result = "blocked";
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    if (!form.checkValidity()) return;
    result = "ordered " + form.elements.qty.value;
  });
  form.requestSubmit();
  console.log(result);
 """,
 "hints": ["noValidate turns off automatic checking on submit.", "With noValidate the code must check validity itself.", "Return early when form.checkValidity() is false."],
 "tests": [{"name": "Prints blocked", "kind": "output", "expect": ["blocked"]}, {"name": "A valid quantity is ordered", "kind": "value", "expr": "(form.elements.qty.value = \"2\", form.requestSubmit(), result)", "expect": "ordered 2"}],
 "rootCause": "The form used noValidate to replace the browser's pop-ups with custom messages, but the submit handler never checked validity, so invalid data went through.",
 "prevention": ["When you set novalidate, call checkValidity in the submit handler.", "Test the invalid path, not only the happy path.", "Keep server-side validation as the final check."]}

# ------------------------------------------------------------------ Lesson 64
L64 = {
 "number": 64,
 "openingQuestion": "The browser can check that a field is an email address. Can it check that two passwords match, or that a date is in the future?",
 "objective": "Write custom validation as pure functions, connect them to fields with setCustomValidity, and validate rules that involve several fields.",
 "prerequisites": ["lesson-063", "lesson-021"], "estimatedMinutes": 45, "skills": ["forms", "custom-validation"],
 "starter": {"code": "function checkUsername(value) {\n  if (value.length < 3) return \"At least 3 characters\";\n  if (!/^[a-z0-9_]+$/.test(value)) return \"Only lower case letters, digits and _\";\n  return \"\";\n}\nfor (const v of [\"al\", \"Ada!\", \"ada_99\"]) console.log(JSON.stringify(v), \"->\", checkUsername(v) || \"OK\");\n",
  "note": "A validator is an ordinary function: it takes a value and returns an error message, or an empty string when the value is fine. It is easy to test without any page."},
 "beginner": [
  "Some rules are specific to your app: usernames must be lower case, passwords must match, the end date must be after the start date. You write those yourself.",
  "Write each rule as a **validator function** that takes a value and returns an error message, or `\"\"` when it is valid.",
  "`field.setCustomValidity(message)` tells the browser the field is invalid with that message. Passing `\"\"` marks it valid again.",
  "Run validators on `input` (for live feedback) and again on `submit` (to block bad data)."
 ],
 "professional": [
  "Keep validators pure (no DOM access) so you can unit test them, and reuse them on the server in Node.js.",
  "`setCustomValidity` sticks until you clear it. Always call it on every check, with `\"\"` for success, or the field stays invalid forever.",
  "Cross-field rules (confirm password, date ranges) belong to the form, not one field. Re-check the dependent field whenever either value changes.",
  "Never trust client validation alone: requests can be made without your form. The server must apply the same rules."
 ],
 "definitions": [
  {"term": "Validator function", "definition": "A function that takes a value and returns an error message, or an empty string when the value is valid."},
  {"term": "setCustomValidity", "definition": "A method that marks a field invalid with a custom message, or valid again with an empty string."},
  {"term": "customError", "definition": "The validity flag that is true while a custom message is set."},
  {"term": "Cross-field validation", "definition": "Rules that compare two or more fields, such as matching passwords."},
  {"term": "Server-side validation", "definition": "Checking data again on the server, because client checks can be bypassed."}
 ],
 "visual": {"object": "object-044", "title": "Input validation laboratory", "caption": "Write a validator, type values and watch the custom message, customError and the form's overall validity."},
 "examples": [
  DEX("set-custom", "Connecting a validator to a field", "setCustomValidity turns a message into the field's validity.", """
    <input id="user">
   """, """
    const user = document.querySelector("#user");
    const checkUser = (v) => /^[a-z]{3,}$/.test(v) ? "" : "Use 3+ lower case letters";
    function validate() {
      user.setCustomValidity(checkUser(user.value));
    }
    user.addEventListener("input", validate);
    user.value = "Al";
    user.dispatchEvent(new Event("input"));
    console.log(user.validity.customError, user.validationMessage);
    user.value = "alma";
    user.dispatchEvent(new Event("input"));
    console.log(user.validity.customError, user.checkValidity());
   """, ["true Use 3+ lower case letters", "false true"], ["Forgetting to call setCustomValidity(\"\") once the value is fixed."], "Also reject names that are already taken: [\"admin\", \"root\"].", ["setCustomValidity", "customError"], "custom validation", "sign-up form", api="HTMLInputElement.setCustomValidity"),
  DEX("passwords", "Matching passwords", "Re-check the confirmation when either field changes.", """
    <form id="f">
      <input name="pw" type="password">
      <input name="confirm" type="password">
    </form>
   """, """
    const { pw, confirm } = document.querySelector("#f").elements;
    function checkMatch() {
      confirm.setCustomValidity(confirm.value === pw.value ? "" : "Passwords do not match");
    }
    pw.addEventListener("input", checkMatch);
    confirm.addEventListener("input", checkMatch);
    pw.value = "sunflower7";
    confirm.value = "sunflower7";
    confirm.dispatchEvent(new Event("input"));
    console.log(confirm.validity.valid);
    pw.value = "sunflower8";
    pw.dispatchEvent(new Event("input"));
    console.log(confirm.validity.valid, confirm.validationMessage);
   """, ["true", "false Passwords do not match"], ["Only checking when the confirm field changes, so editing the first password leaves a stale result."], "Show the message in a paragraph under the field.", ["cross-field", "setCustomValidity"], "custom validation", "account settings", difficulty="intermediate", api="HTMLInputElement.setCustomValidity"),
  DEX("rule-table", "A table of rules", "Validators in an object make a form's rules easy to read and extend.", """
    <form id="event">
      <input name="title" value="Meetup">
      <input name="start" type="date" value="2027-03-10">
      <input name="end" type="date" value="2027-03-08">
    </form>
   """, """
    const rules = {
      title: (v) => (v.trim() ? "" : "Title is required"),
      end: (v, all) => (v >= all.start ? "" : "End must be on or after the start")
    };
    function validateForm(form) {
      const all = Object.fromEntries(new FormData(form));
      const errors = {};
      for (const [name, rule] of Object.entries(rules)) {
        const message = rule(all[name], all);
        form.elements[name].setCustomValidity(message);
        if (message) errors[name] = message;
      }
      return errors;
    }
    const form = document.querySelector("#event");
    console.log(JSON.stringify(validateForm(form)));
    console.log(form.checkValidity());
   """, ["{\"end\":\"End must be on or after the start\"}", "false"], ["Comparing dates as Date objects created from mismatched formats; ISO yyyy-mm-dd strings compare correctly as text."], "Add a rule that the start date must be in 2027.", ["validation rules", "FormData"], "custom validation", "event planner", difficulty="advanced", api="FormData"),
  DEX("pure-tests", "Validators are easy to test", "Pure validators need no page to test.", """
    <p>Validators run without touching this page.</p>
   """, """
    const checkPostcode = (v) => (/^[A-Z]\\d[A-Z] ?\\d[A-Z]\\d$/i.test(v.trim()) ? "" : "Invalid postcode");
    const cases = [["M5V 2T6", ""], ["m5v2t6", ""], ["12345", "Invalid postcode"]];
    for (const [input, expected] of cases) {
      console.log(input, checkPostcode(input) === expected ? "pass" : "FAIL");
    }
   """, ["M5V 2T6 pass", "m5v2t6 pass", "12345 pass"], ["Mixing validation logic with DOM updates, which makes it hard to test."], "Add a case with a trailing space and decide what it should return.", ["pure functions", "testing"], "custom validation", "address form", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "clear-the-error", "title": "The error never clears", "objective": "Reset setCustomValidity on success.", "env": "dom",
   "html": """
    <input id="nick">
   """,
   "starter": """
    const nick = document.querySelector("#nick");
    function validate() {
      if (nick.value.length < 3) nick.setCustomValidity("Too short");
    }
    nick.value = "Jo";
    validate();
    nick.value = "Jojo";
    validate();
    console.log(nick.checkValidity());
   """,
   "prediction": {"question": "What does the starter print after the value becomes Jojo?", "options": ["true", "false", "undefined", "It throws"], "answer": 1, "explanation": "The custom error from the first call is never cleared, so the field stays invalid."},
   "instructions": ["Predict, then run.", "Make validate clear the error when the value is long enough.", "Press **Run Tests**."],
   "sampleInput": "Jo, then Jojo", "expectedOutput": "true",
   "hints": ["setCustomValidity keeps its message until you change it.", "An empty string means valid.", "nick.setCustomValidity(nick.value.length < 3 ? \"Too short\" : \"\");"],
   "solution": """
    const nick = document.querySelector("#nick");
    function validate() {
      nick.setCustomValidity(nick.value.length < 3 ? "Too short" : "");
    }
    nick.value = "Jo";
    validate();
    nick.value = "Jojo";
    validate();
    console.log(nick.checkValidity());
   """,
   "tests": [{"name": "Prints true", "kind": "output", "expect": ["true"]}, {"name": "Short values are still invalid", "kind": "value", "expr": "(nick.value = \"J\", validate(), nick.checkValidity())", "expect": False}]},
  {"type": "B", "slug": "password-strength", "title": "Password rules", "objective": "Write a pure validator with several rules.", "env": "dom",
   "html": """
    <input id="pw" type="password">
   """,
   "starter": """
    function checkPassword(pw) {
      // TODO: return the first failing message, or "":
      // "At least 10 characters", "Add a number", "Add a capital letter"
    }
    for (const pw of ["short1A", "longenoughpw", "longenough12", "Longenough12"]) {
      console.log(checkPassword(pw) || "OK");
    }
   """,
   "instructions": ["Complete `checkPassword(pw)`. Check, in order: at least 10 characters, contains a digit, contains a capital letter.", "Return the first failing message, or `\"\"` if all pass.", "Press **Run Tests**."],
   "sampleInput": "four passwords", "expectedOutput": "At least 10 characters\nAdd a number\nAdd a capital letter\nOK",
   "hints": ["pw.length < 10", "/\\d/.test(pw)", "/[A-Z]/.test(pw)"],
   "solution": """
    function checkPassword(pw) {
      if (pw.length < 10) return "At least 10 characters";
      if (!/\\d/.test(pw)) return "Add a number";
      if (!/[A-Z]/.test(pw)) return "Add a capital letter";
      return "";
    }
    for (const pw of ["short1A", "longenoughpw", "longenough12", "Longenough12"]) {
      console.log(checkPassword(pw) || "OK");
    }
   """,
   "tests": [{"name": "Prints each result", "kind": "output", "expect": ["At least 10 characters", "Add a number", "Add a capital letter", "OK"]}, {"name": "Returns empty string when valid", "kind": "value", "expr": "checkPassword(\"Abcdefghi9\")", "expect": ""}]},
  {"type": "C", "slug": "booking-dates", "title": "Check a booking", "objective": "Validate across fields and block submission.", "env": "dom",
   "html": """
    <form id="booking" novalidate>
      <input name="guests" type="number" value="3">
      <input name="checkin" type="date" value="2027-06-10">
      <input name="checkout" type="date" value="2027-06-09">
      <button>Book</button>
    </form>
   """,
   "starter": """
    // Write validateBooking(values) -> errors object (pure, no DOM):
    //   guests must be 1..6        -> guests: "1 to 6 guests"
    //   checkout must be after checkin -> checkout: "Check-out must be after check-in"
    // On submit: preventDefault, read values with FormData, set each field's
    // custom validity, and log "booked" only when there are no errors,
    // otherwise log the error field names joined with ",".
   """,
   "instructions": ["Write a pure `validateBooking(values)` that returns an errors object using the two rules in the starter.", "On submit, call preventDefault, validate the FormData values, set each field's custom validity, and log `booked` or the failing field names joined with `,`.", "Submit the form once (checkout is before checkin), then press **Run Tests**."],
   "sampleInput": "3 guests, 10 June to 9 June", "expectedOutput": "checkout",
   "hints": ["Number(values.guests)", "ISO date strings compare as text: values.checkout > values.checkin", "Clear validity for fields without errors: setCustomValidity(errors[name] || \"\")"],
   "solution": """
    function validateBooking(values) {
      const errors = {};
      const guests = Number(values.guests);
      if (!(guests >= 1 && guests <= 6)) errors.guests = "1 to 6 guests";
      if (!(values.checkout > values.checkin)) errors.checkout = "Check-out must be after check-in";
      return errors;
    }
    const form = document.querySelector("#booking");
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const values = Object.fromEntries(new FormData(form));
      const errors = validateBooking(values);
      for (const name of ["guests", "checkout"]) form.elements[name].setCustomValidity(errors[name] || "");
      const names = Object.keys(errors);
      console.log(names.length ? names.join(",") : "booked");
    });
    form.requestSubmit();
   """,
   "tests": [{"name": "Reports checkout", "kind": "output", "expect": ["checkout"]}, {"name": "Pure validator: valid booking", "kind": "value", "expr": "validateBooking({ guests: \"2\", checkin: \"2027-01-01\", checkout: \"2027-01-03\" })", "expect": {}}, {"name": "Pure validator: too many guests", "kind": "value", "expr": "Object.keys(validateBooking({ guests: \"9\", checkin: \"2027-01-01\", checkout: \"2027-01-03\" }))", "expect": ["guests"]}]}
 ],
 "prediction": {"code": "// HTML: <input id=\"x\">\nconst x = document.getElementById(\"x\");\nx.setCustomValidity(\"Nope\");\nx.value = \"anything\";\nconsole.log(x.checkValidity());\nx.setCustomValidity(\"\");\nconsole.log(x.checkValidity());\n", "question": "What is printed?", "options": ["true, true", "false, true", "false, false", "true, false"], "answer": 1, "explanation": "A custom error stays until it is cleared with an empty string, whatever the value."},
 "debugging": "debug-064",
 "scenario": {"title": "Shared validation rules", "text": "A booking company writes its validators once as pure functions in a shared module. The browser uses them for instant feedback; the Node.js server imports the same functions to reject bad requests, so the rules can never drift apart.", "code": "const validateGuests = (n) => (n >= 1 && n <= 6 ? \"\" : \"1 to 6 guests\");\nconsole.log(\"browser:\", validateGuests(3) || \"OK\");\nconsole.log(\"server:\", validateGuests(9) || \"OK\");\n"},
 "quiz": [
  Q("q-064-1", "Concept", "What should a validator function return when the value is valid?", ["true", "An empty string", "null always", "The value"], 1, ["The convention here is a message or empty string.", "Correct.", "Use \"\" to match setCustomValidity.", "Not useful."]),
  Q("q-064-2", "Concept", "What does setCustomValidity(\"\") do?", ["Marks the field invalid", "Clears the custom error so the field can be valid", "Empties the field", "Removes the field"], 1, ["The opposite.", "Correct.", "It does not change value.", "No."]),
  Q("q-064-3", "Identify the bug", "Why does the field stay invalid after the person fixes it?", ["The custom error is never cleared", "length is wrong", "setCustomValidity needs two arguments", "input events do not fire"], 0, ["Correct.", "length is fine.", "One argument.", "They fire."], 'if (v.length < 3) field.setCustomValidity("Too short");'),
  Q("q-064-4", "Concept", "Why re-check \"confirm password\" when the first password changes?", ["It is required by HTML", "The match depends on both fields", "To clear the first field", "It is not needed"], 1, ["No such rule.", "Correct.", "No.", "Otherwise the result goes stale."]),
  Q("q-064-5", "Predict the output", "A validator returns \"\" for valid. What does checkName(\"Ada\") || \"OK\" give when Ada is valid?", ["\"\"", "\"OK\"", "true", "undefined"], 1, ["\"\" is falsy, so || picks OK.", "Correct.", "No.", "No."]),
  Q("q-064-6", "Compare two solutions", "Where should validation run for a payment form?", ["Only in the browser", "In the browser for feedback and on the server for safety", "Only on the server", "Nowhere"], 1, ["Can be bypassed.", "Correct.", "Slow feedback.", "Unsafe."])
 ],
 "summary": ["Write app-specific rules as pure validator functions.", "setCustomValidity connects a message to a field; clear it with \"\".", "Re-check cross-field rules when any related field changes.", "Validate again on the server."],
 "relatedProject": "project-09", "next": "lesson-065",
 "prompts": PR("custom form validation", "Explain validator functions, setCustomValidity and cross-field rules with a small form.", "Give me six validator functions with inputs and ask what each returns.", "My field stays invalid even after I correct the value.", "Create three custom validation exercises, including one cross-field rule.", "Review my validation code for impure validators and errors that never clear.")
}
D64 = {"id": "debug-064", "slug": "stale-confirm-error", "lesson": "lesson-064", "level": 3, "category": "Cross-field validation", "title": "Matching passwords still show an error", "env": "dom",
 "html": """
  <form id="f">
    <input name="pw" type="password">
    <input name="confirm" type="password">
  </form>
 """,
 "problem": "If the confirm box is typed first and then the password is corrected to match, the form still says the passwords do not match.",
 "reproduce": ["Press **Run Code**.", "Log confirm.validationMessage after each step.", "Ask which field changes trigger the check."],
 "expected": "valid: true", "actual": "valid: false",
 "broken": """
  const form = document.getElementById("f");
  const { pw, confirm } = form.elements;
  function checkMatch() {
    confirm.setCustomValidity(confirm.value === pw.value ? "" : "Passwords do not match");
  }
  confirm.addEventListener("input", checkMatch);
  pw.value = "maple";
  confirm.value = "maple22";
  confirm.dispatchEvent(new Event("input"));
  pw.value = "maple22";
  pw.dispatchEvent(new Event("input"));
  console.log("valid: " + form.checkValidity());
 """,
 "fixed": """
  const form = document.getElementById("f");
  const { pw, confirm } = form.elements;
  function checkMatch() {
    confirm.setCustomValidity(confirm.value === pw.value ? "" : "Passwords do not match");
  }
  confirm.addEventListener("input", checkMatch);
  pw.addEventListener("input", checkMatch);
  pw.value = "maple";
  confirm.value = "maple22";
  confirm.dispatchEvent(new Event("input"));
  pw.value = "maple22";
  pw.dispatchEvent(new Event("input"));
  console.log("valid: " + form.checkValidity());
 """,
 "hints": ["Which events run checkMatch?", "Changing the password does not re-run the check.", "Listen for input on both fields."],
 "tests": [{"name": "Prints valid: true", "kind": "output", "expect": ["valid: true"]}, {"name": "A new mismatch is caught", "kind": "value", "expr": "(pw.value = \"oak\", pw.dispatchEvent(new Event(\"input\")), form.checkValidity())", "expect": False}],
 "rootCause": "The match rule depends on both fields but was only re-checked when the confirm field changed, leaving a stale custom error.",
 "prevention": ["Re-run cross-field rules when any field they read changes.", "Or validate the whole form on submit as well as live.", "Test edits in different orders."]}

# ------------------------------------------------------------------ Lesson 65
L65 = {
 "number": 65,
 "openingQuestion": "A red border says \"something is wrong\" to some people. What about people who cannot see colour, or who use a screen reader?",
 "objective": "Show validation feedback that everyone can perceive: visible text messages linked with aria-describedby, aria-invalid, focus management and live regions.",
 "prerequisites": ["lesson-064"], "estimatedMinutes": 45, "skills": ["forms", "accessibility"],
 "starter": {"code": "const email = document.querySelector(\"#email\");\nconst error = document.querySelector(\"#email-error\");\nemail.setAttribute(\"aria-invalid\", \"true\");\nerror.textContent = \"Enter an email like name@example.com\";\nconsole.log(email.getAttribute(\"aria-describedby\"), error.textContent);\n",
  "html": "<label for=\"email\">Email</label>\n<input id=\"email\" type=\"email\" aria-describedby=\"email-error\">\n<p id=\"email-error\" class=\"error\"></p>\n",
  "note": "The message is real text, linked to the field with aria-describedby, and the field is marked aria-invalid. Screen readers read the message when the field is focused."},
 "beginner": [
  "Every field needs a visible **label** (`<label for=\"id\">`). Placeholders disappear when you type and are not labels.",
  "Error messages must be **text**, not only colour. Put the message in an element near the field.",
  "Link the message to the field with `aria-describedby=\"message-id\"` and set `aria-invalid=\"true\"` on the field, so screen readers announce both.",
  "After a failed submit, move **focus** to the first invalid field (`field.focus()`) so keyboard and screen reader users land where the problem is."
 ],
 "professional": [
  "Use a **live region** (`role=\"status\"` or `aria-live=\"polite\"`) for messages that appear without a page change, such as \"Saved\" or an error count. `role=\"alert\"` interrupts, so reserve it for urgent errors.",
  "Live regions should exist in the page before their text changes; inserting a new region with text already inside is often not announced.",
  "An error summary at the top of a long form, with links to each field, helps everyone; set focus on the summary after submission.",
  "Remove `aria-invalid` and clear messages as soon as the value becomes valid, and avoid announcing errors on every keystroke while someone is still typing."
 ],
 "definitions": [
  {"term": "aria-describedby", "definition": "An attribute that links an element to the ids of elements that describe it, such as an error message."},
  {"term": "aria-invalid", "definition": "An attribute telling assistive technology that a field's value is invalid."},
  {"term": "Live region", "definition": "An area marked with aria-live or role=\"status\" whose text changes are announced by screen readers."},
  {"term": "Focus management", "definition": "Moving keyboard focus deliberately, for example to the first invalid field."},
  {"term": "Error summary", "definition": "A list of all errors at the top of a form, usually with links to each field."}
 ],
 "visual": {"object": "object-054", "title": "Accessible interaction laboratory", "caption": "Submit a form with errors and see which attributes, messages, live announcements and focus changes a screen reader user would get."},
 "examples": [
  DEX("show-error", "A linked error message", "One function sets the text, aria-invalid and the link together.", """
    <label for="name">Name</label>
    <input id="name" aria-describedby="name-error">
    <p id="name-error" class="error"></p>
   """, """
    function showError(field, message) {
      const box = document.getElementById(field.getAttribute("aria-describedby"));
      box.textContent = message;
      if (message) field.setAttribute("aria-invalid", "true");
      else field.removeAttribute("aria-invalid");
    }
    const name = document.querySelector("#name");
    showError(name, "Enter your name");
    console.log(name.getAttribute("aria-invalid"), document.querySelector("#name-error").textContent);
    showError(name, "");
    console.log(name.getAttribute("aria-invalid"), JSON.stringify(document.querySelector("#name-error").textContent));
   """, ["true Enter your name", "null \"\""], ["Showing a red border without any text."], "Add a class to the field for styling as well.", ["aria-describedby", "aria-invalid"], "accessible feedback", "sign-up form", api="aria-invalid", css=".error { color: #b00020; }\n[aria-invalid=\"true\"] { border: 2px solid #b00020; }"),
  DEX("focus-first", "Focus the first problem", "After a failed submit, focus moves to the first invalid field.", """
    <form id="f" novalidate>
      <label for="a">Email</label> <input id="a" name="email" type="email" required>
      <label for="b">Phone</label> <input id="b" name="phone" required>
      <button>Send</button>
    </form>
   """, """
    const form = document.querySelector("#f");
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const invalid = [...form.elements].filter((el) => el.name && !el.checkValidity());
      if (invalid.length) invalid[0].focus();
      console.log(invalid.length + " problem(s); focus on", document.activeElement.name);
    });
    form.elements.email.value = "kim@example.com";
    form.requestSubmit();
   """, ["1 problem(s); focus on phone"], ["Leaving focus on the submit button so keyboard users must hunt for the error."], "Also focus the field when its error message is clicked.", ["focus", "activeElement"], "accessible feedback", "contact form", difficulty="intermediate", api="HTMLElement.focus"),
  DEX("live-status", "Announcing results", "A status region that already exists announces new text politely.", """
    <form id="f"><input name="q" value="lamp"><button>Save</button></form>
    <p id="status" role="status"></p>
   """, """
    const form = document.querySelector("#f");
    const status = document.querySelector("#status");
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      status.textContent = "Saved \\u201c" + form.elements.q.value + "\\u201d";
    });
    form.requestSubmit();
    console.log(status.getAttribute("role"), status.textContent);
   """, ["status Saved “lamp”"], ["Creating the live region at the same moment as its message, so it is not announced."], "Clear the status message after 3 seconds.", ["live regions", "role=status"], "accessible feedback", "settings page", difficulty="intermediate", api="ARIA role=status"),
  DEX("summary", "An error summary", "A summary lists every error and links to each field.", """
    <div id="summary" tabindex="-1" hidden>
      <h2>There are problems</h2>
      <ul></ul>
    </div>
    <form id="f" novalidate>
      <label for="u">Username</label> <input id="u" name="user" required>
      <label for="e">Email</label> <input id="e" name="email" type="email" required value="x">
    </form>
   """, """
    const summary = document.querySelector("#summary");
    function renderSummary(errors) {
      const list = summary.querySelector("ul");
      list.replaceChildren(...errors.map(({ id, message }) => {
        const li = document.createElement("li");
        const a = document.createElement("a");
        a.href = "#" + id;
        a.textContent = message;
        li.append(a);
        return li;
      }));
      summary.hidden = errors.length === 0;
      if (errors.length) summary.focus();
    }
    renderSummary([{ id: "u", message: "Enter a username" }, { id: "e", message: "Enter a valid email" }]);
    console.log(summary.hidden, document.activeElement.id);
    console.log([...summary.querySelectorAll("a")].map((a) => a.getAttribute("href")).join(" "));
   """, ["false summary", "#u #e"], ["Listing errors without links, so people must find each field themselves."], "Build the errors list from the form's validity instead of by hand.", ["error summary", "focus"], "accessible feedback", "long application form", difficulty="advanced", api="HTMLElement.focus")
 ],
 "exercises": [
  {"type": "A", "slug": "label-the-field", "title": "A field without a label", "objective": "Connect a label to its field.", "env": "dom",
   "html": """
    <label>Postcode</label>
    <input id="postcode" placeholder="M5V 2T6">
   """,
   "starter": """
    const field = document.querySelector("#postcode");
    console.log(field.labels.length);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["1", "0", "undefined", "It throws"], "answer": 1, "explanation": "The label has no for attribute and does not wrap the input, so it is not connected."},
   "instructions": ["Predict, then run.", "Connect the label to the input from JavaScript by setting the label's `htmlFor` to the input's id.", "Press **Run Tests**."],
   "sampleInput": "the label and input", "expectedOutput": "1",
   "hints": ["A label is connected with for=\"id\".", "In JavaScript the property is htmlFor.", "document.querySelector(\"label\").htmlFor = \"postcode\";"],
   "solution": """
    document.querySelector("label").htmlFor = "postcode";
    const field = document.querySelector("#postcode");
    console.log(field.labels.length);
   """,
   "tests": [{"name": "Prints 1", "kind": "output", "expect": ["1"]}, {"name": "The label is connected", "kind": "value", "expr": "document.querySelector(\"#postcode\").labels[0].textContent", "expect": "Postcode"}]},
  {"type": "B", "slug": "set-error", "title": "Accessible error helper", "objective": "Keep text, aria-invalid and aria-describedby in sync.", "env": "dom",
   "html": """
    <label for="city">City</label>
    <input id="city">
    <p id="city-error"></p>
   """,
   "starter": """
    function setError(field, message) {
      // TODO: put message in the element with id field.id + "-error",
      // set aria-describedby to that id, and set aria-invalid="true"
      // when there is a message or remove aria-invalid when there is not
    }
    const city = document.querySelector("#city");
    setError(city, "Enter a city");
    console.log(city.getAttribute("aria-invalid"), city.getAttribute("aria-describedby"), document.querySelector("#city-error").textContent);
   """,
   "instructions": ["Complete `setError(field, message)` as the comments describe.", "Calling it with `\"\"` clears the text and removes `aria-invalid`.", "Press **Run Tests**."],
   "sampleInput": "Enter a city", "expectedOutput": "true city-error Enter a city",
   "hints": ["const id = field.id + \"-error\";", "field.setAttribute(\"aria-describedby\", id);", "message ? setAttribute(...) : removeAttribute(\"aria-invalid\")"],
   "solution": """
    function setError(field, message) {
      const id = field.id + "-error";
      document.getElementById(id).textContent = message;
      field.setAttribute("aria-describedby", id);
      if (message) field.setAttribute("aria-invalid", "true");
      else field.removeAttribute("aria-invalid");
    }
    const city = document.querySelector("#city");
    setError(city, "Enter a city");
    console.log(city.getAttribute("aria-invalid"), city.getAttribute("aria-describedby"), document.querySelector("#city-error").textContent);
   """,
   "tests": [{"name": "Shows the error", "kind": "output", "expect": ["true city-error Enter a city"]}, {"name": "Clears the error", "kind": "value", "expr": "(setError(city, \"\"), [city.hasAttribute(\"aria-invalid\"), document.querySelector(\"#city-error\").textContent])", "expect": [False, ""]}]},
  {"type": "C", "slug": "accessible-submit", "title": "Accessible form submission", "objective": "Combine validation, messages, focus and a live status.", "env": "dom",
   "html": """
    <form id="f" novalidate>
      <label for="n">Name</label> <input id="n" name="name" required>
      <p id="n-error"></p>
      <label for="m">Email</label> <input id="m" name="email" type="email" required>
      <p id="m-error"></p>
      <button>Join</button>
    </form>
    <p id="status" role="status"></p>
   """,
   "starter": """
    // On submit (preventDefault): for each named field, set its "<id>-error"
    // text ("Required" for valueMissing, "Invalid" for any other problem, ""
    // if valid) and aria-invalid; focus the first invalid field; set #status
    // to "N error(s)" or "Thanks!".
    // Then fill only the name with "Ana" and submit.
   """,
   "instructions": ["On submit, call preventDefault and check each named field with its `validity`.", "Write `Required`, `Invalid` or `\"\"` into the field's `<id>-error` element, set or remove `aria-invalid`, focus the first invalid field, and set `#status` to `N error(s)` or `Thanks!`.", "Fill only the name with `Ana`, submit, log the status text and the focused element's id, then press **Run Tests**."],
   "sampleInput": "name Ana, email empty", "expectedOutput": "1 error(s) m",
   "hints": ["[...form.elements].filter((el) => el.name)", "el.validity.valueMissing ? \"Required\" : el.validity.valid ? \"\" : \"Invalid\"", "document.activeElement.id"],
   "solution": """
    const form = document.querySelector("#f");
    const status = document.querySelector("#status");
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const fields = [...form.elements].filter((el) => el.name);
      const invalid = [];
      for (const el of fields) {
        const v = el.validity;
        const message = v.valueMissing ? "Required" : v.valid ? "" : "Invalid";
        document.getElementById(el.id + "-error").textContent = message;
        if (message) {
          el.setAttribute("aria-invalid", "true");
          invalid.push(el);
        } else el.removeAttribute("aria-invalid");
      }
      if (invalid.length) invalid[0].focus();
      status.textContent = invalid.length ? invalid.length + " error(s)" : "Thanks!";
    });
    form.elements.name.value = "Ana";
    form.requestSubmit();
    console.log(status.textContent, document.activeElement.id);
   """,
   "tests": [{"name": "Reports one error and focuses email", "kind": "output", "expect": ["1 error(s) m"]}, {"name": "Email error says Required", "kind": "value", "expr": "[document.querySelector(\"#m-error\").textContent, document.querySelector(\"#m\").getAttribute(\"aria-invalid\")]", "expect": ["Required", "true"]}, {"name": "Valid form says Thanks!", "kind": "value", "expr": "(form.elements.email.value = \"ana@example.com\", form.requestSubmit(), [status.textContent, form.elements.email.hasAttribute(\"aria-invalid\")])", "expect": ["Thanks!", False]}]}
 ],
 "prediction": {"code": "// HTML: <label for=\"q\">Search</label><input id=\"q\" aria-describedby=\"hint\"><p id=\"hint\">Try a city</p>\nconst q = document.getElementById(\"q\");\nconsole.log(q.labels[0].textContent, document.getElementById(q.getAttribute(\"aria-describedby\")).textContent);\n", "question": "What is printed?", "options": ["Search Try a city", "q hint", "undefined Try a city", "Search hint"], "answer": 0, "explanation": "labels holds the connected label and aria-describedby names the id of the hint element."},
 "debugging": "debug-065",
 "scenario": {"title": "Public service forms", "text": "Government services are required to meet accessibility standards. Their forms show an error summary with links, inline messages connected by aria-describedby, and move focus to the summary after submission, so every visitor can complete them with a keyboard or screen reader.", "code": "const checks = [\"labels\", \"text errors\", \"aria-describedby\", \"aria-invalid\", \"focus\", \"live status\"];\nconsole.log(checks.length + \" checks:\", checks.join(\", \"));\n"},
 "quiz": [
  Q("q-065-1", "Concept", "Why is a red border alone not enough to show an error?", ["Borders are slow", "Some people cannot perceive colour and screen readers do not announce it", "Red is not allowed", "Browsers remove borders"], 1, ["Not related.", "Correct.", "It is allowed.", "No."]),
  Q("q-065-2", "Concept", "What does aria-describedby do?", ["Hides an element", "Links a field to the element(s) that describe it", "Validates a field", "Sets a placeholder"], 1, ["Not related.", "Correct.", "It does not validate.", "No."]),
  Q("q-065-3", "Concept", "Where should focus go after a failed submit?", ["Stay on the button", "The first invalid field or an error summary", "The page title", "The browser address bar"], 1, ["Leaves people searching.", "Correct.", "Not helpful.", "Not reachable."]),
  Q("q-065-4", "Identify the bug", "Why is the Saved message not announced by screen readers?", ["The live region is created at the same moment as its text", "textContent is wrong", "status must be a div", "Messages cannot be announced"], 0, ["Correct: create the region empty first, then change its text.", "It is fine.", "Any element can have the role.", "They can."], 'const p = document.createElement("p");\np.setAttribute("role", "status");\np.textContent = "Saved";\ndocument.body.append(p);'),
  Q("q-065-5", "Concept", "Is a placeholder a substitute for a label?", ["Yes", "No, it disappears when typing and is not reliably announced", "Only for emails", "Only on mobile"], 1, ["It is not.", "Correct.", "No.", "No."]),
  Q("q-065-6", "Compare two solutions", "Which is better for announcing an urgent payment failure?", ["role=\"alert\"", "A console.log", "A colour change", "A title change"], 0, ["Correct: alert is announced immediately.", "Not visible to users.", "Not perceivable by everyone.", "Easy to miss."])
 ],
 "summary": ["Errors must be text, not only colour.", "Link messages with aria-describedby and mark fields with aria-invalid.", "Move focus to the first problem or an error summary.", "Use live regions that already exist for dynamic messages."],
 "relatedProject": "project-09", "next": "lesson-066",
 "prompts": PR("accessible form feedback", "Explain labels, aria-describedby, aria-invalid, focus management and live regions for form errors.", "Give me six small form snippets and ask what a screen reader user would hear or where focus ends up.", "Screen reader users say they cannot tell which field is wrong.", "Create three exercises that add accessible feedback to a form.", "Review my form for missing labels, colour-only errors and lost focus.")
}
D65 = {"id": "debug-065", "slug": "error-not-linked", "lesson": "lesson-065", "level": 3, "category": "Accessibility", "title": "The error is invisible to screen readers", "env": "dom",
 "html": """
  <label for="phone">Phone</label>
  <input id="phone">
  <p id="phone-msg"></p>
 """,
 "problem": "Sighted users see \"Use digits only\", but screen reader users hear nothing about the error when they return to the field.",
 "reproduce": ["Press **Run Code**.", "Log the field's aria-describedby and aria-invalid.", "Ask how assistive technology finds the message."],
 "expected": "phone-msg true Use digits only", "actual": "null null Use digits only",
 "broken": """
  const phone = document.getElementById("phone");
  function report(field, message) {
    document.getElementById(field.id + "-msg").textContent = message;
    field.style.borderColor = message ? "red" : "";
  }
  report(phone, "Use digits only");
  console.log(phone.getAttribute("aria-describedby"), phone.getAttribute("aria-invalid"), document.getElementById("phone-msg").textContent);
 """,
 "fixed": """
  const phone = document.getElementById("phone");
  function report(field, message) {
    const id = field.id + "-msg";
    document.getElementById(id).textContent = message;
    field.style.borderColor = message ? "red" : "";
    field.setAttribute("aria-describedby", id);
    if (message) field.setAttribute("aria-invalid", "true");
    else field.removeAttribute("aria-invalid");
  }
  report(phone, "Use digits only");
  console.log(phone.getAttribute("aria-describedby"), phone.getAttribute("aria-invalid"), document.getElementById("phone-msg").textContent);
 """,
 "hints": ["The message is near the field visually, but is it connected?", "Nothing links the paragraph to the input or marks the input invalid.", "Add aria-describedby and aria-invalid."],
 "tests": [{"name": "The message is linked", "kind": "output", "expect": ["phone-msg true Use digits only"]}, {"name": "Clearing removes aria-invalid", "kind": "value", "expr": "(report(phone, \"\"), phone.hasAttribute(\"aria-invalid\"))", "expect": False}],
 "rootCause": "The error was shown only visually (text placed nearby and a red border). Nothing connected it to the field, so assistive technology could not announce it.",
 "prevention": ["Link every message with aria-describedby.", "Set aria-invalid while a field is invalid.", "Test forms with a screen reader or an accessibility checker."]}

if __name__ == "__main__":
    for L in (L61, L62, L63, L64, L65): write_lesson(L)
    for D in (D61, D62, D63, D64, D65): write_debug(D)
    print("module 13 written")
