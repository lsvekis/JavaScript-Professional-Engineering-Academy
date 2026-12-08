"""Module 29 · Production Readiness (Lessons 141–145)."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR
from lv3 import DEX

PROD_NOTE = "Production work is mostly checks: is it accessible, does it fit every screen, is the bundle small, does the pipeline stop bad builds, will you know when it breaks? Each check here is plain JavaScript you can run, the same logic real tools apply at larger scale."

# ------------------------------------------------------------------ Lesson 141
L141 = {
 "number": 141,
 "openingQuestion": "About one in five people has a disability that affects how they use the web. How do you build an application that works with a keyboard, a screen reader and zoom, and keep it that way as the code changes?",
 "objective": "Engineer accessibility: use semantic HTML first, give every control a name, manage focus and keyboard interaction, announce changes with live regions, meet contrast requirements and automate accessibility checks.",
 "prerequisites": ["lesson-140", "lesson-074"], "estimatedMinutes": 55, "skills": ["production-readiness", "accessibility"],
 "starter": {"code": "const buttons = [\n  { html: \"<button>Book class</button>\", name: \"Book class\" },\n  { html: \"<button><svg></svg></button>\", name: \"\" },\n  { html: \"<button aria-label=\\\"Close dialog\\\">×</button>\", name: \"Close dialog\" }\n];\nfor (const b of buttons) console.log(b.name ? \"✓\" : \"✗ no accessible name:\", b.html);\n",
  "note": PROD_NOTE},
 "beginner": [
  "**Accessibility** (a11y) means people can use your application however they interact: keyboard only, screen reader, voice control, zoom, reduced motion.",
  "Start with **semantic HTML**: a real `<button>` is focusable, works with Enter and Space and is announced as a button. A `<div onclick>` is none of these.",
  "Every control needs an **accessible name**: visible text, a `<label>` for inputs, or `aria-label` when there is no text (an icon button).",
  "Text needs enough **contrast** with its background: at least 4.5:1 for normal text (WCAG AA). Colour must never be the only way information is shown."
 ],
 "professional": [
  "Manage **focus**: move it into a dialog when it opens, keep it there, and return it to the trigger when it closes. Never remove focus outlines without a visible replacement.",
  "Announce dynamic changes (\"3 results\", \"Saved\") with an `aria-live` region; screen readers do not notice DOM updates otherwise.",
  "Use ARIA only to fill gaps HTML cannot: roles and states (`aria-expanded`, `aria-selected`) must be kept in sync by your JavaScript.",
  "Automate what you can (axe-core, lint rules, tests that query by role and name) and test manually with a keyboard and a screen reader for what you cannot."
 ],
 "definitions": [
  {"term": "Accessible name", "definition": "The text assistive technology announces for an element, from its content, label or aria-label."},
  {"term": "Semantic HTML", "definition": "Elements chosen for their meaning (button, nav, label) so browsers expose the right behaviour."},
  {"term": "Focus management", "definition": "Deliberately moving and restoring keyboard focus as the interface changes."},
  {"term": "Live region", "definition": "An element with aria-live whose changes are announced by screen readers."},
  {"term": "Contrast ratio", "definition": "A measure from 1:1 to 21:1 of the luminance difference between text and background."}
 ],
 "visual": {"object": "object-054", "title": "Accessible interaction laboratory", "caption": "Try components with the keyboard and see what a screen reader would announce."},
 "examples": [
  DEX("audit", "A small accessibility audit", "Check images, inputs and buttons in a page fragment for missing names.", """
    <img src="data:," alt="Studio front desk">
    <img src="data:,">
    <label for="email">Email</label><input id="email" type="email">
    <input id="phone" type="tel" placeholder="Phone">
    <button>Book</button>
    <button><span class="icon"></span></button>
    <button aria-label="Close">×</button>
   """, """
    const problems = [];
    document.querySelectorAll("img").forEach((img, i) => { if (!img.hasAttribute("alt")) problems.push("image " + (i + 1) + " has no alt"); });
    document.querySelectorAll("input").forEach((input) => {
      const labelled = (input.id && document.querySelector('label[for="' + input.id + '"]')) || input.getAttribute("aria-label");
      if (!labelled) problems.push("input #" + input.id + " has no label (placeholder is not a label)");
    });
    document.querySelectorAll("button").forEach((b, i) => {
      const name = (b.getAttribute("aria-label") || b.textContent).trim();
      if (!name) problems.push("button " + (i + 1) + " has no accessible name");
    });
    console.log(problems.length + " problems");
    problems.forEach((p) => console.log("- " + p));
   """, ["3 problems", "- image 2 has no alt", "- input #phone has no label (placeholder is not a label)", "- button 2 has no accessible name"], ["Treating placeholder text as a label; it disappears when typing and is often not announced."], "Add a check for links whose text is just 'click here'.", ["accessibility audit", "accessible names"], "accessibility", "booking page", difficulty="intermediate"),
  EX("contrast", "Computing contrast ratios", "The WCAG formula from relative luminance, applied to a palette.", """
    function luminance(hex) {
      const [r, g, b] = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255)
        .map((c) => (c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4));
      return 0.2126 * r + 0.7152 * g + 0.0722 * b;
    }
    function contrast(a, b) {
      const [hi, lo] = [luminance(a), luminance(b)].sort((x, y) => y - x);
      return (hi + 0.05) / (lo + 0.05);
    }
    const pairs = [["#1f2328", "#ffffff"], ["#8b949e", "#ffffff"], ["#0969da", "#ffffff"], ["#ffffff", "#ffd33d"]];
    for (const [fg, bg] of pairs) {
      const r = contrast(fg, bg);
      console.log(fg, "on", bg, r.toFixed(2) + ":1", r >= 4.5 ? "AA pass" : "AA fail");
    }
   """, ["#1f2328 on #ffffff 15.80:1 AA pass", "#8b949e on #ffffff 3.08:1 AA fail", "#0969da on #ffffff 5.19:1 AA pass", "#ffffff on #ffd33d 1.43:1 AA fail"], ["Choosing grey text by eye on a bright monitor."], "Find the darkest grey that still fails, then the lightest that passes.", ["contrast", "WCAG"], "accessibility", "design system", difficulty="advanced"),
  DEX("live-region", "Announcing changes with a live region", "Search results update silently unless a live region says what changed.", """
    <label for="q">Search classes</label>
    <input id="q" type="search">
    <ul id="results"></ul>
    <p id="status" aria-live="polite" class="visually-hidden"></p>
   """, """
    const classes = ["Yoga basics", "Power yoga", "Spin", "Pilates", "Yin yoga"];
    const results = document.getElementById("results");
    const status = document.getElementById("status");
    function search(term) {
      const found = classes.filter((c) => c.toLowerCase().includes(term.toLowerCase()));
      results.replaceChildren(...found.map((c) => Object.assign(document.createElement("li"), { textContent: c })));
      status.textContent = found.length + (found.length === 1 ? " class found" : " classes found");
    }
    search("yoga");
    console.log(status.getAttribute("aria-live"), "|", status.textContent, "|", results.children.length, "items");
    search("spin");
    console.log(status.textContent);
   """, ["polite | 3 classes found | 3 items", "1 class found"], ["Updating the list without telling screen-reader users anything changed."], "Announce 'No classes found' when the list is empty.", ["aria-live", "dynamic content"], "accessibility", "search", difficulty="intermediate"),
  DEX("disclosure", "A keyboard-friendly disclosure", "A real button with aria-expanded kept in sync by JavaScript.", """
    <button id="toggle" aria-expanded="false" aria-controls="details">Opening hours</button>
    <div id="details" hidden>Mon–Fri 6:00–21:00</div>
   """, """
    const button = document.getElementById("toggle");
    const panel = document.getElementById(button.getAttribute("aria-controls"));
    button.addEventListener("click", () => {
      const open = button.getAttribute("aria-expanded") === "true";
      button.setAttribute("aria-expanded", String(!open));
      panel.hidden = open;
    });
    button.click();
    console.log(button.getAttribute("aria-expanded"), panel.hidden);
    button.click();
    console.log(button.getAttribute("aria-expanded"), panel.hidden);
   """, ["true false", "false true"], ["Using a div with a click handler: no focus, no keyboard support, no role."], "Add a second disclosure and close the first when the second opens.", ["aria-expanded", "keyboard"], "accessibility", "info panel", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "div-button", "title": "The div that pretends to be a button", "objective": "See why a div is not a button, and fix it.", "env": "dom",
   "html": """
    <main id="app"></main>
   """,
   "starter": """
    const el = document.createElement("div");
    el.id = "buy";
    el.className = "btn";
    el.textContent = "Buy ticket";
    el.addEventListener("click", () => console.log("bought"));
    document.getElementById("app").append(el);
    console.log("focusable:", el.tabIndex >= 0, "| role:", el.getAttribute("role") ?? el.tagName.toLowerCase());
   """,
   "prediction": {"question": "What is printed?", "options": ["focusable: true | role: button", "focusable: false | role: div", "focusable: true | role: div", "An error"], "answer": 1, "explanation": "A div has tabIndex -1 and no button role, so keyboard and screen-reader users cannot use it."},
   "instructions": ["Predict, then run.", "Create a real `<button>` instead of a div (same id, class, text and click handler).", "Press **Run Tests**."],
   "sampleInput": "one control", "expectedOutput": "focusable: true | role: button",
   "hints": ["Which element is focusable and announced as a button by default?", "Only the createElement argument needs to change.", "document.createElement(\"button\")"],
   "solution": """
    const el = document.createElement("button");
    el.id = "buy";
    el.className = "btn";
    el.textContent = "Buy ticket";
    el.addEventListener("click", () => console.log("bought"));
    document.getElementById("app").append(el);
    console.log("focusable:", el.tabIndex >= 0, "| role:", el.getAttribute("role") ?? el.tagName.toLowerCase());
   """,
   "tests": [{"name": "A real button", "kind": "output", "expect": ["focusable: true | role: button"]}, {"name": "Element is a button", "kind": "value", "expr": "document.getElementById(\"buy\").tagName", "expect": "BUTTON"}]},
  {"type": "B", "slug": "contrast-check", "title": "Check a palette", "objective": "Write a contrast checker and apply WCAG thresholds.",
   "starter": """
    // ratio(fg, bg) returns the WCAG contrast ratio of two #rrggbb colours (see the lesson example).
    // grade(r, large) returns "AAA" when r >= 7 (>= 4.5 for large text), "AA" when r >= 4.5 (>= 3 for large), else "fail".
    const checks = [["#595959", "#ffffff", false], ["#767676", "#ffffff", false], ["#949494", "#ffffff", true], ["#ffffff", "#2da44e", false]];
    for (const [fg, bg, large] of checks) console.log(fg, bg, large ? "large" : "normal", grade(ratio(fg, bg), large));
   """,
   "instructions": ["Write `ratio` and `grade`.", "Press **Run Tests**."],
   "sampleInput": "four pairs", "expectedOutput": "#595959 #ffffff normal AAA\n#767676 #ffffff normal AA\n#949494 #ffffff large AA\n#ffffff #2da44e normal fail",
   "hints": ["Convert each channel: c / 255, then c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4.", "L = 0.2126 R + 0.7152 G + 0.0722 B; ratio = (lighter + 0.05) / (darker + 0.05).", "For large text the thresholds are 4.5 (AAA) and 3 (AA)."],
   "solution": """
    function lum(hex) {
      const [r, g, b] = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255).map((c) => (c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4));
      return 0.2126 * r + 0.7152 * g + 0.0722 * b;
    }
    function ratio(fg, bg) { const [a, b] = [lum(fg), lum(bg)].sort((x, y) => y - x); return (a + 0.05) / (b + 0.05); }
    function grade(r, large) {
      const [aaa, aa] = large ? [4.5, 3] : [7, 4.5];
      return r >= aaa ? "AAA" : r >= aa ? "AA" : "fail";
    }
    const checks = [["#595959", "#ffffff", false], ["#767676", "#ffffff", false], ["#949494", "#ffffff", true], ["#ffffff", "#2da44e", false]];
    for (const [fg, bg, large] of checks) console.log(fg, bg, large ? "large" : "normal", grade(ratio(fg, bg), large));
   """,
   "tests": [{"name": "Grades the palette", "kind": "output", "expect": ["#595959 #ffffff normal AAA", "#767676 #ffffff normal AA", "#949494 #ffffff large AA", "#ffffff #2da44e normal fail"]},
             {"name": "Black on white", "kind": "value", "expr": "Math.round(ratio(\"#000000\", \"#ffffff\"))", "expect": 21},
             {"name": "Order does not matter", "kind": "value", "expr": "ratio(\"#ffffff\", \"#000000\") === ratio(\"#000000\", \"#ffffff\")", "expect": True}]},
  {"type": "C", "slug": "a11y-linter", "title": "An accessibility linter", "objective": "Write a checker that reports common accessibility problems in a page with rule ids.", "env": "dom",
   "html": """
    <h1>Book a class</h1>
    <h3>Today</h3>
    <img src="data:," alt="">
    <img src="data:,">
    <a href="/terms">click here</a>
    <input id="name"><label for="name">Name</label>
    <input id="code" aria-label="Discount code">
    <input id="notes">
    <button></button>
    <div tabindex="3">Promo</div>
   """,
   "starter": """
    // lint(root) returns an array of "<rule>: <detail>" strings, in this rule order:
    //   img-alt:        "<img> missing alt" for each img without an alt attribute (alt="" is allowed for decoration)
    //   label:          "#<id>" for each input with no <label for>, no aria-label and no aria-labelledby
    //   button-name:    "button <n>" (1-based among buttons) for each button with no text and no aria-label
    //   link-text:      "<text>" for each link whose trimmed text is "click here", "here" or "more" (any case)
    //   heading-order:  "h<a> -> h<b>" when a heading level jumps by more than one (compare each heading to the previous)
    //   tabindex:       "<tag> tabindex=<n>" for each element with a tabindex greater than 0
    for (const p of lint(document)) console.log(p);
   """,
   "instructions": ["Write `lint(root)`.", "Press **Run Tests**."],
   "sampleInput": "a page fragment", "expectedOutput": "img-alt: <img> missing alt\nlabel: #notes\nbutton-name: button 1\nlink-text: click here\nheading-order: h1 -> h3\ntabindex: div tabindex=3",
   "hints": ["Use root.querySelectorAll for each rule.", "Headings: querySelectorAll(\"h1,h2,h3,h4,h5,h6\") and Number(tagName[1]).", "tabindex: querySelectorAll(\"[tabindex]\") and Number(el.getAttribute(\"tabindex\")) > 0."],
   "solution": """
    function lint(root) {
      const out = [];
      root.querySelectorAll("img").forEach((img) => { if (!img.hasAttribute("alt")) out.push("img-alt: <img> missing alt"); });
      root.querySelectorAll("input").forEach((input) => {
        const label = input.id && root.querySelector('label[for="' + input.id + '"]');
        if (!label && !input.hasAttribute("aria-label") && !input.hasAttribute("aria-labelledby")) out.push("label: #" + input.id);
      });
      root.querySelectorAll("button").forEach((b, i) => { if (!b.textContent.trim() && !b.getAttribute("aria-label")) out.push("button-name: button " + (i + 1)); });
      root.querySelectorAll("a").forEach((a) => { const t = a.textContent.trim(); if (["click here", "here", "more"].includes(t.toLowerCase())) out.push("link-text: " + t); });
      let prev = null;
      root.querySelectorAll("h1,h2,h3,h4,h5,h6").forEach((h) => { const n = Number(h.tagName[1]); if (prev !== null && n > prev + 1) out.push("heading-order: h" + prev + " -> h" + n); prev = n; });
      root.querySelectorAll("[tabindex]").forEach((el) => { const n = Number(el.getAttribute("tabindex")); if (n > 0) out.push("tabindex: " + el.tagName.toLowerCase() + " tabindex=" + n); });
      return out;
    }
    for (const p of lint(document)) console.log(p);
   """,
   "tests": [{"name": "Finds every problem", "kind": "output", "expect": ["img-alt: <img> missing alt", "label: #notes", "button-name: button 1", "link-text: click here", "heading-order: h1 -> h3", "tabindex: div tabindex=3"]}]}
 ],
 "prediction": {"code": "const label = \"\";\nconst ariaLabel = null;\nconst text = \"  \";\nconst name = (ariaLabel ?? label) || text.trim() || \"(no name)\";\nconsole.log(name);\n", "question": "What is printed?", "options": ["(empty line)", "null", "(no name)", "An error"], "answer": 2, "explanation": "ariaLabel is null so ?? gives \"\", and the trimmed text is also empty, so the fallback is used."},
 "debugging": "debug-141",
 "scenario": {"title": "Fixing a booking form for keyboard users", "text": "A gym's booking form could not be completed with a keyboard: the time slots were divs, the error message was red text only and focus vanished after submitting. Replacing the slots with radio buttons, adding a live error summary and moving focus to it fixed all three issues in a day. An automated check in CI now fails the build when a control has no name.", "code": "const issuesFixed = 3, newCiChecks = 1;\nconsole.log(issuesFixed + \" barriers removed, \" + newCiChecks + \" check guards them\");\n"},
 "quiz": [
  Q("q-141-1", "Concept", "Why prefer <button> over <div onclick>?", ["It looks better", "It is focusable, keyboard-operable and announced as a button by default", "It is faster", "Divs cannot have handlers"], 1, ["Styling is separate.", "Correct.", "No.", "They can."]),
  Q("q-141-2", "Concept", "What gives an icon-only button an accessible name?", ["A title on the icon", "aria-label (or visually hidden text)", "A tooltip on hover", "A CSS class"], 1, ["Unreliable.", "Correct.", "Not for keyboard or screen readers.", "No."]),
  Q("q-141-3", "Concept", "Minimum WCAG AA contrast for normal text?", ["3:1", "4.5:1", "7:1", "2:1"], 1, ["That is large text.", "Correct.", "That is AAA.", "Too low."]),
  Q("q-141-4", "Identify the bug", "Search results update but screen-reader users hear nothing. Fix?", ["Louder colours", "Announce the count in an aria-live region", "Reload the page", "Add more results"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-141-5", "Concept", "A dialog closes. Where should focus go?", ["Nowhere", "Back to the element that opened it", "The page top", "The first link"], 1, ["Lost focus.", "Correct.", "Disorienting.", "No."]),
  Q("q-141-6", "Compare two solutions", "Only automated checks, or automated checks plus keyboard and screen-reader testing?", ["Automated only", "Both", "Manual only", "Neither"], 1, ["Misses many issues.", "Correct.", "Does not scale.", "No."])
 ],
 "summary": ["Use semantic HTML first.", "Give every control an accessible name.", "Manage focus and announce changes with live regions.", "Meet contrast ratios and automate checks in CI."],
 "relatedProject": "project-57", "next": "lesson-142",
 "prompts": PR("accessibility engineering", "Explain accessible names, focus and live regions using a guided tour for someone who cannot see the building, as the analogy.", "Give me five HTML snippets and ask which are inaccessible and why.", "Keyboard users get stuck in my modal.", "Give me three components to make fully keyboard and screen-reader accessible.", "Review my component for semantics, names, focus management, live updates and contrast.")
}
D141 = {"id": "debug-141", "slug": "focus-lost", "lesson": "lesson-141", "level": 6, "category": "Accessibility", "title": "Focus is lost when the dialog closes", "env": "dom",
 "html": """
  <button id="open">Edit booking</button>
  <div id="dialog" role="dialog" aria-modal="true" aria-labelledby="dlg-title" hidden>
    <h2 id="dlg-title">Edit booking</h2>
    <button id="close">Close</button>
  </div>
 """,
 "problem": "After the dialog closes, keyboard users have to tab from the top of the page again. Focus should return to the Edit booking button.",
 "reproduce": ["Press **Run Code**.", "Check document.activeElement after closing.", "Find where close() leaves focus."],
 "expected": "focus in dialog: close\nfocus after close: open", "actual": "focus after close: (body)",
 "broken": """
  const opener = document.getElementById("open");
  const dialog = document.getElementById("dialog");
  const closeBtn = document.getElementById("close");
  function open() { dialog.hidden = false; closeBtn.focus(); }
  function close() { dialog.hidden = true; }
  opener.addEventListener("click", open);
  closeBtn.addEventListener("click", close);
  opener.focus(); opener.click();
  console.log("focus in dialog: " + (document.activeElement.id || "(body)"));
  closeBtn.click();
  console.log("focus after close: " + (document.activeElement.id || "(body)"));
 """,
 "fixed": """
  const opener = document.getElementById("open");
  const dialog = document.getElementById("dialog");
  const closeBtn = document.getElementById("close");
  let returnTo = null;
  function open() { returnTo = document.activeElement; dialog.hidden = false; closeBtn.focus(); }
  function close() { dialog.hidden = true; if (returnTo) returnTo.focus(); }
  opener.addEventListener("click", open);
  closeBtn.addEventListener("click", close);
  opener.focus(); opener.click();
  console.log("focus in dialog: " + (document.activeElement.id || "(body)"));
  closeBtn.click();
  console.log("focus after close: " + (document.activeElement.id || "(body)"));
 """,
 "hints": ["Where is focus after the focused element is hidden?", "Hiding the focused button drops focus to the body.", "Remember document.activeElement when opening and focus it again when closing."],
 "tests": [{"name": "Focus returns to the opener", "kind": "output", "expect": ["focus in dialog: close", "focus after close: open"]}],
 "rootCause": "close() hid the dialog containing the focused button without moving focus anywhere, so focus fell back to the document body.",
 "prevention": ["Store the opener when a dialog opens and restore focus on close.", "Use the native <dialog> element where possible.", "Test components with the keyboard only."]}

# ------------------------------------------------------------------ Lesson 142
L142 = {
 "number": 142,
 "openingQuestion": "The same booking app is used on a 5-inch phone, a tablet in portrait and a 34-inch monitor. How do you design one interface that adapts to all of them without three separate code bases?",
 "objective": "Build responsive interfaces: mobile-first layouts with fluid grids, breakpoints and container queries, fluid typography, responsive images with srcset, touch-friendly targets and JavaScript that reacts to size changes efficiently.",
 "prerequisites": ["lesson-141", "lesson-075"], "estimatedMinutes": 50, "skills": ["production-readiness", "responsive-design"],
 "starter": {"code": "const breakpoints = [{ name: \"phone\", min: 0 }, { name: \"tablet\", min: 600 }, { name: \"desktop\", min: 1024 }];\nconst layoutFor = (width) => breakpoints.filter((b) => width >= b.min).at(-1).name;\nfor (const w of [360, 768, 1440]) console.log(w + \"px ->\", layoutFor(w));\n",
  "note": PROD_NOTE},
 "beginner": [
  "A **responsive** interface changes its layout to fit the space available instead of having a fixed width.",
  "Design **mobile first**: start with the narrow, single-column layout, then add columns and extras as space grows with `@media (min-width: ...)`.",
  "Use **flexible units** (%, fr, rem, min(), clamp()) and let grids wrap (`repeat(auto-fit, minmax(16rem, 1fr))`) so content decides where to break.",
  "Always include `<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">`, or phones will show a zoomed-out desktop page."
 ],
 "professional": [
  "**Container queries** (`@container (min-width: 30rem)`) let a component adapt to the space its parent gives it, so the same card works in a sidebar and a main column.",
  "Serve the right image size with `srcset` and `sizes`, and use `loading=\"lazy\"` below the fold. Images are usually the heaviest part of a page.",
  "Touch targets should be at least 24×24 CSS pixels (44×44 is better), and nothing should depend on hover alone.",
  "In JavaScript, prefer CSS for layout; when code must react, use `matchMedia` listeners or `ResizeObserver` instead of polling `window.innerWidth` on every resize event."
 ],
 "definitions": [
  {"term": "Mobile first", "definition": "Writing base styles for small screens and adding enhancements for larger ones."},
  {"term": "Breakpoint", "definition": "A width at which the layout changes."},
  {"term": "Container query", "definition": "A CSS rule that applies based on the size of a component's container rather than the viewport."},
  {"term": "srcset", "definition": "An image attribute listing candidate files and widths so the browser picks the best one."},
  {"term": "Fluid typography", "definition": "Font sizes that scale smoothly between a minimum and maximum, often with clamp()."}
 ],
 "visual": {"object": "object-055", "title": "Responsive application preview", "caption": "Resize the preview and watch layouts, images and targets adapt."},
 "examples": [
  EX("grid-columns", "How auto-fit grids decide columns", "Compute how many columns repeat(auto-fit, minmax(240px, 1fr)) creates at different widths.", """
    function autoFitColumns(containerWidth, minCol, gap) {
      return Math.max(1, Math.floor((containerWidth + gap) / (minCol + gap)));
    }
    for (const width of [320, 600, 900, 1280]) {
      const cols = autoFitColumns(width, 240, 16);
      const colWidth = (width - gap(cols)) / cols;
      function gap(n) { return (n - 1) * 16; }
      console.log(width + "px:", cols, "column(s) of", Math.round(colWidth) + "px");
    }
   """, ["320px: 1 column(s) of 320px", "600px: 2 column(s) of 292px", "900px: 3 column(s) of 289px", "1280px: 5 column(s) of 243px"], ["Hard-coding 3 columns that become 90px wide on a phone."], "Change the minimum column to 300px and compare.", ["CSS grid", "auto-fit"], "responsive design", "class cards", difficulty="intermediate"),
  EX("clamp", "Fluid typography with clamp()", "Calculate what clamp(1rem, 0.75rem + 1.5vw, 1.5rem) gives at different viewport widths.", """
    const rem = 16;
    function fluid(viewport, min = 1, preferredRem = 0.75, preferredVw = 1.5, max = 1.5) {
      const preferred = preferredRem * rem + (preferredVw / 100) * viewport;
      return Math.min(Math.max(preferred, min * rem), max * rem);
    }
    for (const vw of [320, 768, 1200, 1920]) console.log(vw + "px viewport -> " + fluid(vw).toFixed(1) + "px text");
   """, ["320px viewport -> 16.8px text", "768px viewport -> 23.5px text", "1200px viewport -> 24.0px text", "1920px viewport -> 24.0px text"], ["Using vw alone, so text becomes tiny on phones and huge on wide screens."], "Change the preferred value so 24px is reached at 1440px instead.", ["clamp()", "fluid typography"], "responsive design", "headings", difficulty="intermediate"),
  EX("srcset", "Which image does srcset choose?", "Simulate the browser picking the smallest candidate that covers the slot at the device's pixel density.", """
    const candidates = [{ file: "hall-480.jpg", w: 480 }, { file: "hall-960.jpg", w: 960 }, { file: "hall-1600.jpg", w: 1600 }];
    function pick(slotCssPx, dpr) {
      const needed = slotCssPx * dpr;
      return (candidates.find((c) => c.w >= needed) ?? candidates.at(-1)).file;
    }
    const cases = [["phone, full width", 375, 3], ["phone, half width", 180, 2], ["laptop, 50vw", 640, 1], ["4K monitor, 50vw", 960, 2]];
    for (const [label, slot, dpr] of cases) console.log(label.padEnd(18), pick(slot, dpr));
   """, ["phone, full width  hall-1600.jpg", "phone, half width  hall-480.jpg", "laptop, 50vw       hall-960.jpg", "4K monitor, 50vw   hall-1600.jpg"], ["Serving one 3000px image to every device."], "Add a 1200w candidate and see which cases change.", ["srcset", "responsive images"], "responsive design", "gallery", difficulty="advanced"),
  DEX("observer", "Reacting to a container's size", "A component switches between compact and wide layouts from its own width, using classes the CSS styles.", """
    <div id="card" class="card"><h3>Spin class</h3><p>Tue 18:00 · 12 places</p></div>
   """, """
    function layoutFor(width) { return width >= 400 ? "wide" : "compact"; }
    function apply(el, width) {
      const layout = layoutFor(width);
      el.classList.toggle("card--wide", layout === "wide");
      el.classList.toggle("card--compact", layout === "compact");
      return layout;
    }
    const card = document.getElementById("card");
    // In a page you would call apply from a ResizeObserver:
    //   new ResizeObserver(([entry]) => apply(card, entry.contentRect.width)).observe(card);
    for (const w of [320, 480, 360]) console.log(w, apply(card, w), card.className);
   """, ["320 compact card card--compact", "480 wide card card--wide", "360 compact card card--compact"], ["Listening to window resize for a component that only cares about its own width."], "Add a third layout, 'large', at 700px.", ["ResizeObserver", "container queries"], "responsive design", "class card", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "desktop-first", "title": "Desktop-first breakpoints", "objective": "See why breakpoint order matters.",
   "starter": """
    // max-width rules written desktop-first, checked in the wrong order
    const rules = [{ max: 1200, cols: 3 }, { max: 900, cols: 2 }, { max: 600, cols: 1 }];
    const columns = (width) => (rules.find((r) => width <= r.max) ?? { cols: 4 }).cols;
    console.log(columns(400), columns(800), columns(1100), columns(1600));
   """,
   "prediction": {"question": "What is printed?", "options": ["1 2 3 4", "3 3 3 4", "1 1 1 4", "3 2 1 4"], "answer": 1, "explanation": "find returns the first match, and 400, 800 and 1100 are all <= 1200."},
   "instructions": ["Predict, then run.", "Rewrite it mobile first: rules with a min width, checked from the largest down, so the output is 1 2 3 4.", "Press **Run Tests**."],
   "sampleInput": "four widths", "expectedOutput": "1 2 3 4",
   "hints": ["Use min instead of max.", "Rules: min 0 -> 1, 600 -> 2, 900 -> 3, 1200 -> 4.", "Find the last rule whose min <= width (or sort descending and use find)."],
   "solution": """
    const rules = [{ min: 0, cols: 1 }, { min: 600, cols: 2 }, { min: 900, cols: 3 }, { min: 1200, cols: 4 }];
    const columns = (width) => rules.filter((r) => width >= r.min).at(-1).cols;
    console.log(columns(400), columns(800), columns(1100), columns(1600));
   """,
   "tests": [{"name": "Correct columns", "kind": "output", "expect": ["1 2 3 4"]}, {"name": "Boundary", "kind": "value", "expr": "columns(600)", "expect": 2}]},
  {"type": "B", "slug": "pick-image", "title": "Choose the image", "objective": "Implement srcset selection with sizes.",
   "starter": """
    // slotWidth(viewport, sizes): sizes is an array like [[600, "100vw"], [Infinity, "50vw"]]:
    //   use the first entry whose max >= viewport; "Nvw" means N% of the viewport, "Npx" means N pixels.
    // pickImage(candidates, viewport, dpr, sizes): smallest candidate with w >= slotWidth * dpr, or the largest.
    const candidates = [{ src: "a-400.jpg", w: 400 }, { src: "a-800.jpg", w: 800 }, { src: "a-1600.jpg", w: 1600 }];
    const sizes = [[600, "100vw"], [1000, "50vw"], [Infinity, "480px"]];
    for (const [vw, dpr] of [[375, 2], [800, 1], [1400, 2], [1400, 4]]) console.log(vw, dpr, pickImage(candidates, vw, dpr, sizes));
   """,
   "instructions": ["Write `slotWidth` and `pickImage`.", "Press **Run Tests**."],
   "sampleInput": "four devices", "expectedOutput": "375 2 a-800.jpg\n800 1 a-400.jpg\n1400 2 a-1600.jpg\n1400 4 a-1600.jpg",
   "hints": ["Parse with parseFloat and endsWith(\"vw\").", "375 at 100vw × 2 = 750 → a-800.", "Sort candidates by w and find the first that is big enough."],
   "solution": """
    function slotWidth(viewport, sizes) {
      const [, size] = sizes.find(([max]) => viewport <= max);
      return size.endsWith("vw") ? (parseFloat(size) / 100) * viewport : parseFloat(size);
    }
    function pickImage(candidates, viewport, dpr, sizes) {
      const needed = slotWidth(viewport, sizes) * dpr;
      const sorted = [...candidates].sort((a, b) => a.w - b.w);
      return (sorted.find((c) => c.w >= needed) ?? sorted.at(-1)).src;
    }
    const candidates = [{ src: "a-400.jpg", w: 400 }, { src: "a-800.jpg", w: 800 }, { src: "a-1600.jpg", w: 1600 }];
    const sizes = [[600, "100vw"], [1000, "50vw"], [Infinity, "480px"]];
    for (const [vw, dpr] of [[375, 2], [800, 1], [1400, 2], [1400, 4]]) console.log(vw, dpr, pickImage(candidates, vw, dpr, sizes));
   """,
   "tests": [{"name": "Picks images", "kind": "output", "expect": ["375 2 a-800.jpg", "800 1 a-400.jpg", "1400 2 a-1600.jpg", "1400 4 a-1600.jpg"]},
             {"name": "Slot in px", "kind": "value", "expr": "slotWidth(1400, [[Infinity, \"480px\"]])", "expect": 480}]},
  {"type": "C", "slug": "layout-report", "title": "A responsive layout report", "objective": "Check a screen design against responsive rules at several widths.",
   "starter": """
    // report(design, widths) returns one line per width: "<width>px: ok" or "<width>px: <problems joined with '; '>".
    // design = { minColumn, gap, targets: [{ name, size }], fixedWidths: [{ name, width }] }
    //   columns = max(1, floor((width + gap) / (minColumn + gap)))
    //   problem "<name> wider than screen" for each fixed width greater than the screen width
    //   problem "<name> target too small" for each target smaller than 24 (checked once per width line)
    //   problem "single column" only when columns is 1 and width >= 768 (a wide screen wasting space)
    // Problems are listed in that order: fixed widths, targets, single column.
    const design = { minColumn: 280, gap: 16, targets: [{ name: "close icon", size: 20 }, { name: "book button", size: 44 }], fixedWidths: [{ name: "timetable", width: 720 }] };
    console.log(report(design, [360, 800, 1280]).join("\\n"));
    console.log(report({ ...design, minColumn: 900, targets: [], fixedWidths: [] }, [800]).join("\\n"));
   """,
   "instructions": ["Write `report(design, widths)`.", "Press **Run Tests**."],
   "sampleInput": "three widths", "expectedOutput": "360px: timetable wider than screen; close icon target too small\n800px: close icon target too small\n1280px: close icon target too small\n800px: single column",
   "hints": ["Build an array of problems for each width.", "fixedWidths.filter((f) => f.width > width).", "Join with \"; \" or use \"ok\" when empty."],
   "solution": """
    function report(design, widths) {
      return widths.map((width) => {
        const problems = [];
        for (const f of design.fixedWidths) if (f.width > width) problems.push(f.name + " wider than screen");
        for (const t of design.targets) if (t.size < 24) problems.push(t.name + " target too small");
        const columns = Math.max(1, Math.floor((width + design.gap) / (design.minColumn + design.gap)));
        if (columns === 1 && width >= 768) problems.push("single column");
        return width + "px: " + (problems.length ? problems.join("; ") : "ok");
      });
    }
    const design = { minColumn: 280, gap: 16, targets: [{ name: "close icon", size: 20 }, { name: "book button", size: 44 }], fixedWidths: [{ name: "timetable", width: 720 }] };
    console.log(report(design, [360, 800, 1280]).join("\\n"));
    console.log(report({ ...design, minColumn: 900, targets: [], fixedWidths: [] }, [800]).join("\\n"));
   """,
   "tests": [{"name": "Reports each width", "kind": "output", "expect": ["360px: timetable wider than screen; close icon target too small\n800px: close icon target too small\n1280px: close icon target too small", "800px: single column"]},
             {"name": "All ok", "kind": "value", "expr": "report({ minColumn: 200, gap: 0, targets: [], fixedWidths: [] }, [1000])[0]", "expect": "1000px: ok"}]}
 ],
 "prediction": {"code": "const cols = (w) => Math.max(1, Math.floor((w + 20) / (300 + 20)));\nconsole.log(cols(300), cols(619), cols(620));\n", "question": "What is printed?", "options": ["1 1 2", "1 2 2", "0 1 2", "1 1 1"], "answer": 0, "explanation": "Two 300px columns plus a 20px gap need 620px; 619 is one pixel short."},
 "debugging": "debug-142",
 "scenario": {"title": "Making a timetable work on phones", "text": "A studio's timetable was a 7-column table, 980px wide. On phones it was unreadable and needed sideways scrolling. The team switched to a mobile-first list grouped by day that becomes a grid from 900px, added container queries to the class card and srcset to the instructor photos. Mobile bounce rate on the timetable page fell by a third.", "code": "const before = 0.54, after = 0.36;\nconsole.log(\"bounce rate \" + before * 100 + \"% -> \" + after * 100 + \"%\");\n"},
 "quiz": [
  Q("q-142-1", "Concept", "What does mobile first mean?", ["Building an app before a site", "Base styles for small screens, enhanced with min-width media queries", "Only supporting phones", "Testing on phones last"], 1, ["No.", "Correct.", "No.", "Opposite."]),
  Q("q-142-2", "Concept", "What does a container query respond to?", ["The viewport width", "The size of the component's container", "The device type", "The user agent"], 1, ["That is a media query.", "Correct.", "No.", "No."]),
  Q("q-142-3", "Concept", "Why use srcset?", ["For animations", "So the browser downloads an image size that fits the slot and pixel density", "For accessibility", "To lazy-load"], 1, ["No.", "Correct.", "Alt text does that.", "That is loading=lazy."]),
  Q("q-142-4", "Identify the bug", "A page looks tiny and zoomed out on every phone. Most likely?", ["Wrong font", "Missing viewport meta tag", "Too many images", "Slow network"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-142-5", "Compare two solutions", "Recalculate layout in a window resize listener, or let CSS handle it and use ResizeObserver only where code must react?", ["Resize listener", "CSS plus ResizeObserver where needed", "setInterval polling", "Reload on resize"], 1, ["Busy and global.", "Correct.", "Wasteful.", "No."]),
  Q("q-142-6", "Concept", "Minimum touch target size in WCAG 2.2 AA?", ["10×10 px", "24×24 CSS px", "100×100 px", "No minimum"], 1, ["Too small.", "Correct (44×44 recommended).", "Too big.", "There is one."])
 ],
 "summary": ["Design mobile first with fluid grids and units.", "Use breakpoints for pages and container queries for components.", "Serve fitting images with srcset and sizes.", "Keep targets large and react to size with CSS or ResizeObserver."],
 "relatedProject": "project-57", "next": "lesson-143",
 "prompts": PR("responsive application interfaces", "Explain responsive design and container queries using furniture that rearranges itself to fit different rooms, as the analogy.", "Give me four layouts and ask how each should adapt from phone to desktop.", "My layout breaks between 600 and 900 pixels.", "Give me three components to make responsive with container queries.", "Review my CSS and images for desktop-first rules, fixed widths, small targets and oversized images.")
}
D142 = {"id": "debug-142", "slug": "breakpoint-gap", "lesson": "lesson-142", "level": 6, "category": "Responsive design", "title": "Tablets get no layout", "env": "worker",
 "problem": "Some widths get no layout at all, and the page falls back to an unstyled state. It happens around common tablet widths.",
 "reproduce": ["Press **Run Code**.", "Look at which widths return undefined.", "Compare the end of one range with the start of the next."],
 "expected": "599 phone\n600 tablet\n767 tablet\n768 tablet\n1023 tablet\n1024 desktop", "actual": "767 undefined …",
 "broken": """
  const ranges = [{ name: "phone", min: 0, max: 599 }, { name: "tablet", min: 600, max: 767 }, { name: "tablet", min: 800, max: 1023 }, { name: "desktop", min: 1024, max: Infinity }];
  const layout = (w) => ranges.find((r) => w >= r.min && w < r.max)?.name;
  for (const w of [599, 600, 767, 768, 1023, 1024]) console.log(w, layout(w));
 """,
 "fixed": """
  const ranges = [{ name: "phone", min: 0 }, { name: "tablet", min: 600 }, { name: "desktop", min: 1024 }];
  const layout = (w) => ranges.filter((r) => w >= r.min).at(-1).name;
  for (const w of [599, 600, 767, 768, 1023, 1024]) console.log(w, layout(w));
 """,
 "hints": ["Check 599, 767 and 768 against each range.", "w < r.max excludes the max itself, and 768–799 is in no range at all.", "Use only min widths (mobile first) so ranges cannot have gaps."],
 "tests": [{"name": "Every width has a layout", "kind": "output", "expect": ["599 phone", "600 tablet", "767 tablet", "768 tablet", "1023 tablet", "1024 desktop"]}],
 "rootCause": "Ranges with both min and max had gaps (768–799) and an exclusive max that dropped boundary widths, so some widths matched no layout.",
 "prevention": ["Use min-width breakpoints only, mobile first.", "Test the widths at and around every breakpoint.", "Avoid overlapping or gapped max/min ranges."]}

# ------------------------------------------------------------------ Lesson 143
L143 = {
 "number": 143,
 "openingQuestion": "Your source code is many small modules with comments and long names. Users need a few small, fast files that browsers can cache. What happens between the two?",
 "objective": "Understand build tools and production bundles: resolve a module graph, bundle and split code, remove unused exports, minify, add content hashes for caching, replace environment values and keep source maps.",
 "prerequisites": ["lesson-142", "lesson-094", "lesson-105"], "estimatedMinutes": 50, "skills": ["production-readiness", "build-tools"],
 "starter": {"code": "const modules = {\n  \"main.js\": { imports: [\"cart.js\", \"ui.js\"], size: 4 },\n  \"cart.js\": { imports: [\"money.js\"], size: 6 },\n  \"ui.js\": { imports: [\"money.js\"], size: 9 },\n  \"money.js\": { imports: [], size: 2 }\n};\nconst seen = new Set();\nconst visit = (f) => { if (seen.has(f)) return; seen.add(f); modules[f].imports.forEach(visit); };\nvisit(\"main.js\");\nconsole.log([...seen].join(\" -> \"), \"|\", [...seen].reduce((s, f) => s + modules[f].size, 0) + \" KB\");\n",
  "note": PROD_NOTE},
 "beginner": [
  "A **build tool** (Vite, esbuild, webpack, Rollup) turns your source files into files ready for production.",
  "**Bundling** follows `import` statements from an entry file and combines the modules it reaches, so the browser makes fewer requests.",
  "**Minification** removes comments and whitespace and shortens names. The code behaves the same but downloads faster.",
  "Production builds also replace values like `import.meta.env.MODE` and remove development-only code such as extra warnings."
 ],
 "professional": [
  "**Tree shaking** drops exports nothing imports. It works best with ES modules and code without side effects at import time.",
  "**Code splitting** with dynamic `import()` loads rarely used features (an admin panel, a chart library) only when needed.",
  "**Content hashes** in file names (`app.3f9a2c.js`) let you cache files for a year: any change produces a new name.",
  "Ship **source maps** to your error monitoring (not necessarily to the public) so minified stack traces can be read, and set a **bundle budget** that fails the build when files grow too large."
 ],
 "definitions": [
  {"term": "Bundler", "definition": "A tool that follows imports from entry points and combines modules into output files."},
  {"term": "Tree shaking", "definition": "Removing exports that are never imported from the final bundle."},
  {"term": "Code splitting", "definition": "Breaking a bundle into chunks loaded on demand."},
  {"term": "Content hash", "definition": "A short hash of a file's contents added to its name for safe long-term caching."},
  {"term": "Source map", "definition": "A file that maps minified output back to the original source lines."}
 ],
 "visual": {"object": "object-075", "title": "Module dependency graph", "caption": "See which modules an entry point reaches and which chunks they end up in."},
 "examples": [
  EX("tree-shake", "Tree shaking unused exports", "Keep only the exports that something imports.", """
    const modules = {
      "money.js": { exports: { format: 120, parse: 200, convert: 900 } },
      "dates.js": { exports: { today: 80, addDays: 150, holidays: 4000 } }
    };
    const usedImports = [["money.js", "format"], ["dates.js", "today"], ["dates.js", "addDays"]];
    let before = 0, after = 0;
    for (const [file, m] of Object.entries(modules)) {
      for (const [name, bytes] of Object.entries(m.exports)) {
        before += bytes;
        const used = usedImports.some(([f, n]) => f === file && n === name);
        if (used) after += bytes; else console.log("removed", file + "#" + name, bytes + " B");
      }
    }
    console.log("bundle:", before, "B ->", after, "B");
   """, ["removed money.js#parse 200 B", "removed money.js#convert 900 B", "removed dates.js#holidays 4000 B", "bundle: 5450 B -> 350 B"], ["Importing a whole utility library as one object, which defeats tree shaking."], "Mark holidays as having side effects and keep it in the bundle.", ["tree shaking", "ES modules"], "build tools", "bundle size", difficulty="intermediate"),
  EX("minify", "A tiny minifier", "Strip comments and extra whitespace (real minifiers parse the code; this shows the idea).", """
    const source = `
    // Calculate the order total
    function orderTotal(items) {
      /* sum prices */
      let total = 0;
      for (const item of items) {
        total += item.price * item.qty;   // line total
      }
      return total;
    }`;
    const minified = source
      .replace(/\\/\\*[\\s\\S]*?\\*\\//g, "")
      .replace(/\\/\\/.*$/gm, "")
      .replace(/\\s+/g, " ")
      .replace(/\\s*([{}();=+*,])\\s*/g, "$1")
      .trim();
    console.log(minified);
    console.log(source.length, "->", minified.length, "characters");
    const orderTotal = new Function(minified + " return orderTotal;")();
    console.log("still works:", orderTotal([{ price: 5, qty: 2 }, { price: 3, qty: 1 }]));
   """, ["function orderTotal(items){let total=0;for(const item of items){total+=item.price*item.qty;}return total;}", "198 -> 106 characters", "still works: 13"], ["Minifying with regular expressions in real projects; strings containing // break them. Use a real tool."], "Measure how much shorter it gets if names are shortened too.", ["minification", "bundle size"], "build tools", "bundle size", difficulty="intermediate"),
  EX("hash", "Content hashes for caching", "Hash each file's contents into its name; only changed files get new names.", """
    async function hashName(name, content) {
      const bytes = new TextEncoder().encode(content);
      const digest = await crypto.subtle.digest("SHA-256", bytes);
      const hex = [...new Uint8Array(digest)].map((b) => b.toString(16).padStart(2, "0")).join("");
      return name.replace(/\\.(\\w+)$/, "." + hex.slice(0, 8) + ".$1");
    }
    (async () => {
      const v1 = { "app.js": "console.log('v1')", "vendor.js": "/* library */" };
      const v2 = { "app.js": "console.log('v2')", "vendor.js": "/* library */" };
      for (const file of Object.keys(v1)) {
        const a = await hashName(file, v1[file]), b = await hashName(file, v2[file]);
        console.log(file.padEnd(10), a === b ? "same name, cache kept" : "new name, users download it");
      }
    })();
   """, ["app.js     new name, users download it", "vendor.js  same name, cache kept"], ["Caching app.js for a year without a hash, so users keep old code after a release."], "Print the hashed names themselves.", ["content hashing", "caching"], "build tools", "deployment", difficulty="advanced"),
  EX("split", "Code splitting with dynamic import", "Load a heavy module only when it is needed.", """
    const chartModule = "export function chart(values) { return values.map((v) => '#'.repeat(v)).join('\\\\n'); }";
    const url = "data:text/javascript," + encodeURIComponent(chartModule);
    let loaded = false;
    async function showReport(values) {
      const { chart } = await import(url);          // loaded on first use only
      loaded = true;
      return chart(values);
    }
    console.log("before click, chart loaded:", loaded);
    showReport([3, 5, 2]).then((text) => { console.log(text); console.log("after click, chart loaded:", loaded); });
   """, ["before click, chart loaded: false", "###\n#####\n##", "after click, chart loaded: true"], ["Importing a 300 KB charting library on every page for one admin report."], "Cache the import promise so a second call does not import again.", ["code splitting", "dynamic import"], "build tools", "reports", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "dev-only", "title": "Development code in production", "objective": "Remove development-only code by replacing an environment value.",
   "starter": """
    const MODE = "development";
    function save(record) {
      if (MODE !== "production") console.log("[dev] saving", record);
      return { ...record, saved: true };
    }
    console.log(save({ id: 1 }));
   """,
   "prediction": {"question": "What is printed?", "options": ["[dev] saving {id: 1}, then {id: 1, saved: true}", "{id: 1, saved: true}", "Nothing", "An error"], "answer": 0, "explanation": "MODE is development, so the debug line runs. In a production build the bundler replaces MODE and can remove the whole branch."},
   "instructions": ["Predict, then run.", "Set MODE to \"production\", as a production build would, so the debug line disappears.", "Press **Run Tests**."],
   "sampleInput": "one record", "expectedOutput": "{id: 1, saved: true}",
   "hints": ["Only the first line of the file changes.", "Production output has no [dev] line.", "const MODE = \"production\";"],
   "solution": """
    const MODE = "production";
    function save(record) {
      if (MODE !== "production") console.log("[dev] saving", record);
      return { ...record, saved: true };
    }
    console.log(save({ id: 1 }));
   """,
   "tests": [{"name": "No debug output in production", "kind": "output", "expect": ["{id: 1, saved: true}"]}]},
  {"type": "B", "slug": "graph", "title": "Resolve a module graph", "objective": "Find every module an entry reaches and the order a bundler would include them.",
   "starter": """
    // bundleOrder(modules, entry) returns module names so each module comes after everything it imports
    // (dependencies first, depth-first in import order), each once. Throw Error("Missing module <name>")
    // when an import names a module that does not exist.
    const modules = {
      "main.js": ["router.js", "store.js"],
      "router.js": ["utils.js"],
      "store.js": ["utils.js", "api.js"],
      "api.js": [],
      "utils.js": [],
      "unused.js": ["utils.js"]
    };
    console.log(bundleOrder(modules, "main.js"));
    try { bundleOrder({ "a.js": ["b.js"] }, "a.js"); } catch (e) { console.log(e.message); }
   """,
   "instructions": ["Write `bundleOrder(modules, entry)`.", "Press **Run Tests**."],
   "sampleInput": "six modules", "expectedOutput": "[\"utils.js\", \"router.js\", \"api.js\", \"store.js\", \"main.js\"]\nMissing module b.js",
   "hints": ["Use a recursive visit with a Set of visited names.", "Visit all imports, then push the module itself.", "unused.js is never reached from main.js."],
   "solution": """
    function bundleOrder(modules, entry) {
      const order = [], seen = new Set();
      const visit = (name) => {
        if (!(name in modules)) throw new Error("Missing module " + name);
        if (seen.has(name)) return;
        seen.add(name);
        for (const dep of modules[name]) visit(dep);
        order.push(name);
      };
      visit(entry);
      return order;
    }
    const modules = {
      "main.js": ["router.js", "store.js"],
      "router.js": ["utils.js"],
      "store.js": ["utils.js", "api.js"],
      "api.js": [],
      "utils.js": [],
      "unused.js": ["utils.js"]
    };
    console.log(bundleOrder(modules, "main.js"));
    try { bundleOrder({ "a.js": ["b.js"] }, "a.js"); } catch (e) { console.log(e.message); }
   """,
   "tests": [{"name": "Dependencies first", "kind": "output", "expect": ["[\"utils.js\", \"router.js\", \"api.js\", \"store.js\", \"main.js\"]", "Missing module b.js"]},
             {"name": "Handles cycles", "kind": "value", "expr": "bundleOrder({ \"a\": [\"b\"], \"b\": [\"a\"] }, \"a\").join()", "expect": "b,a"}]},
  {"type": "C", "slug": "bundle-budget", "title": "A bundle budget check", "objective": "Fail a build when chunks exceed their budgets, and explain why.",
   "starter": """
    // checkBudgets(chunks, budgets) where chunks = [{ name, bytes, gzipBytes }] and
    // budgets = { "<name or *>": maxGzipKB } ("*" applies to chunks without their own budget; no "*" means unlimited).
    // Returns { ok, lines } where lines (one per chunk, sorted by gzipBytes descending) look like
    //   "<name> <gzip KB with 1 decimal> KB / <budget> KB ok"   or "... over by <KB over, 1 decimal> KB"
    //   or "<name> <gzip KB> KB (no budget)". 1 KB = 1024 bytes. ok is false when any chunk is over.
    const chunks = [
      { name: "main", bytes: 410000, gzipBytes: 128000 },
      { name: "vendor", bytes: 900000, gzipBytes: 240000 },
      { name: "admin", bytes: 120000, gzipBytes: 30000 }
    ];
    const result = checkBudgets(chunks, { main: 150, vendor: 200, "*": 50 });
    console.log(result.ok);
    console.log(result.lines.join("\\n"));
   """,
   "instructions": ["Write `checkBudgets(chunks, budgets)`.", "Press **Run Tests**."],
   "sampleInput": "three chunks", "expectedOutput": "false\nvendor 234.4 KB / 200 KB over by 34.4 KB\nmain 125.0 KB / 150 KB ok\nadmin 29.3 KB / 50 KB ok",
   "hints": ["const kb = c.gzipBytes / 1024.", "budget = budgets[c.name] ?? budgets[\"*\"].", "Sort a copy by gzipBytes descending."],
   "solution": """
    function checkBudgets(chunks, budgets) {
      let ok = true;
      const lines = [...chunks].sort((a, b) => b.gzipBytes - a.gzipBytes).map((c) => {
        const kb = c.gzipBytes / 1024;
        const budget = budgets[c.name] ?? budgets["*"];
        if (budget === undefined) return c.name + " " + kb.toFixed(1) + " KB (no budget)";
        if (kb > budget) { ok = false; return c.name + " " + kb.toFixed(1) + " KB / " + budget + " KB over by " + (kb - budget).toFixed(1) + " KB"; }
        return c.name + " " + kb.toFixed(1) + " KB / " + budget + " KB ok";
      });
      return { ok, lines };
    }
    const chunks = [
      { name: "main", bytes: 410000, gzipBytes: 128000 },
      { name: "vendor", bytes: 900000, gzipBytes: 240000 },
      { name: "admin", bytes: 120000, gzipBytes: 30000 }
    ];
    const result = checkBudgets(chunks, { main: 150, vendor: 200, "*": 50 });
    console.log(result.ok);
    console.log(result.lines.join("\\n"));
   """,
   "tests": [{"name": "Reports budgets", "kind": "output", "expect": ["false", "vendor 234.4 KB / 200 KB over by 34.4 KB\nmain 125.0 KB / 150 KB ok\nadmin 29.3 KB / 50 KB ok"]},
             {"name": "No budget", "kind": "value", "expr": "checkBudgets([{ name: \"x\", bytes: 1, gzipBytes: 2048 }], {}).lines[0]", "expect": "x 2.0 KB (no budget)"},
             {"name": "All within", "kind": "value", "expr": "checkBudgets([{ name: \"x\", bytes: 1, gzipBytes: 1024 }], { \"*\": 5 }).ok", "expect": True}]}
 ],
 "prediction": {"code": "const files = { \"app.js\": \"v2\", \"lib.js\": \"v1\" };\nconst previous = { \"app.js\": \"v1\", \"lib.js\": \"v1\" };\nconsole.log(Object.keys(files).filter((f) => files[f] !== previous[f]).length);\n", "question": "With content hashes, how many files must users download again?", "options": ["0", "1", "2", "All"], "answer": 1, "explanation": "Only app.js changed, so only its hashed name changes; lib.js stays cached."},
 "debugging": "debug-143",
 "scenario": {"title": "Halving a dashboard's JavaScript", "text": "A dashboard shipped 1.1 MB of JavaScript. A bundle analysis showed a date library imported whole for one function and a charting library loaded on every page. Importing one function and moving charts behind a dynamic import cut the initial bundle to 480 KB. A budget in CI now fails any build where the main chunk grows past 200 KB gzipped.", "code": "const beforeKB = 1100, afterKB = 480;\nconsole.log(\"initial JavaScript cut by \" + Math.round((1 - afterKB / beforeKB) * 100) + \"%\");\n"},
 "quiz": [
  Q("q-143-1", "Concept", "What does a bundler start from?", ["Every file in the folder", "Entry points, following their imports", "node_modules", "The HTML only"], 1, ["No.", "Correct.", "No.", "Partly."]),
  Q("q-143-2", "Concept", "What does tree shaking remove?", ["Comments", "Exports nothing imports", "Tests", "Whitespace"], 1, ["That is minification.", "Correct.", "Not by itself.", "Minification."]),
  Q("q-143-3", "Concept", "Why add content hashes to file names?", ["Security", "So files can be cached for a long time and changed files get new names", "Smaller files", "SEO"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-143-4", "Identify the bug", "Users still run old JavaScript a week after a release. Most likely?", ["Slow CDN", "A long cache on a file whose name did not change", "Minification", "Source maps"], 1, ["Not usually.", "Correct.", "No.", "No."]),
  Q("q-143-5", "Concept", "Why keep source maps?", ["Faster loading", "To read minified stack traces in error reports", "SEO", "Licensing"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-143-6", "Compare two solutions", "Load a heavy admin chart library on every page, or with dynamic import() when the admin page opens?", ["Every page", "Dynamic import", "Never", "Inline it in HTML"], 1, ["Wasteful.", "Correct.", "Feature needed.", "Worse."])
 ],
 "summary": ["Bundlers follow imports from entry points.", "Tree shake, minify and split code for smaller loads.", "Hash file names for safe long-term caching.", "Keep source maps and enforce bundle budgets."],
 "relatedProject": "project-58", "next": "lesson-144",
 "prompts": PR("build tools and production bundles", "Explain bundling, tree shaking and hashing using packing a suitcase for a trip, as the analogy.", "Give me four import statements and ask which defeat tree shaking.", "My production bundle is huge and I do not know why.", "Give me three bundle problems to fix with splitting, tree shaking or budgets.", "Review my build configuration for missing hashing, source maps, budgets and code splitting.")
}
D143 = {"id": "debug-143", "slug": "stale-cache", "lesson": "lesson-143", "level": 6, "category": "Build tools", "title": "Users keep the old version after a release", "env": "worker",
 "problem": "After every release some users run old code for days. The build script names files with a hash, but the name does not change when the content does.",
 "reproduce": ["Press **Run Code**.", "Compare the names for v1 and v2.", "Look at what the hash is calculated from."],
 "expected": "v1: app.a689.js\nv2: app.aa4a.js\nchanged: true", "actual": "v1 and v2 have the same name",
 "broken": """
  const hash = (text) => { let h = 0; for (const ch of text) h = (h * 31 + ch.charCodeAt(0)) % 65536; return h.toString(16).padStart(4, "0"); };
  const outputName = (file, content) => file.replace(".js", "." + hash(file) + ".js");
  const a = outputName("app.js", "console.log('v1')");
  const b = outputName("app.js", "console.log('v2')");
  console.log("v1: " + a);
  console.log("v2: " + b);
  console.log("changed: " + (a !== b));
 """,
 "fixed": """
  const hash = (text) => { let h = 0; for (const ch of text) h = (h * 31 + ch.charCodeAt(0)) % 65536; return h.toString(16).padStart(4, "0"); };
  const outputName = (file, content) => file.replace(".js", "." + hash(content) + ".js");
  const a = outputName("app.js", "console.log('v1')");
  const b = outputName("app.js", "console.log('v2')");
  console.log("v1: " + a);
  console.log("v2: " + b);
  console.log("changed: " + (a !== b));
 """,
 "hints": ["What is passed to hash()?", "The file name, which never changes.", "Hash the content instead."],
 "tests": [{"name": "Name changes with content", "kind": "output", "expect": ["v1: app.a689.js", "v2: app.aa4a.js", "changed: true"]}],
 "rootCause": "The hash was computed from the file name instead of its content, so every release produced the same name and browsers kept the long-cached old file.",
 "prevention": ["Hash the output content.", "Test that changing content changes the name.", "Never long-cache files without content hashes (e.g. index.html)."]}

# ------------------------------------------------------------------ Lesson 144
L144 = {
 "number": 144,
 "openingQuestion": "Shipping used to mean copying files to a server late on Friday and hoping. How do teams release many times a day without breaking things?",
 "objective": "Deploy with confidence: build once and promote through environments, run CI checks as gates, validate configuration at start-up, use health checks, gradual rollouts and feature flags, and roll back quickly.",
 "prerequisites": ["lesson-143", "lesson-120"], "estimatedMinutes": 55, "skills": ["production-readiness", "deployment"],
 "starter": {"code": "const pipeline = [\"install\", \"lint\", \"test\", \"build\", \"deploy to staging\", \"smoke test\", \"deploy to production\"];\nconst results = { install: true, lint: true, test: false };\nfor (const step of pipeline) {\n  const ok = results[step] ?? true;\n  console.log(ok ? \"✓\" : \"✗\", step);\n  if (!ok) { console.log(\"pipeline stopped: nothing was deployed\"); break; }\n}\n",
  "note": PROD_NOTE},
 "beginner": [
  "**Continuous integration (CI)** runs checks (install, lint, tests, build) automatically on every push and pull request. A red check blocks the merge.",
  "**Continuous deployment (CD)** automatically ships changes that pass CI, first to a **staging** environment that mirrors production, then to production.",
  "**Configuration** that changes between environments (URLs, keys, feature switches) comes from environment variables, not from code.",
  "Every deployment should be **reversible**: you can roll back to the previous version in minutes."
 ],
 "professional": [
  "**Build once, deploy many**: the exact artefact tested in staging is the one promoted to production; rebuilding can change it.",
  "Validate configuration at start-up and fail fast with a clear message when a required variable is missing or malformed.",
  "Expose a **health check** endpoint (`/health`) that load balancers and deploy tools call before sending traffic to a new version.",
  "Reduce risk with **gradual rollouts** (canary, percentage-based), **feature flags** that separate deploying from releasing, and automatic rollback when error rates rise."
 ],
 "definitions": [
  {"term": "Continuous integration", "definition": "Automatically building and testing every change as it is pushed."},
  {"term": "Continuous deployment", "definition": "Automatically releasing changes that pass the pipeline."},
  {"term": "Staging environment", "definition": "A production-like environment for final checks before release."},
  {"term": "Feature flag", "definition": "A runtime switch that turns a feature on or off without deploying."},
  {"term": "Canary release", "definition": "Releasing a new version to a small share of users first and watching for problems."}
 ],
 "visual": {"object": "object-100", "title": "Production readiness assessment", "caption": "Walk a release through CI gates, staging, a canary and full rollout."},
 "examples": [
  EX("config", "Validate configuration at start-up", "Fail fast with every problem listed, instead of crashing later.", """
    function loadConfig(env) {
      const errors = [];
      const required = (k) => { if (!env[k]) errors.push(k + " is required"); return env[k]; };
      const config = {
        port: Number(env.PORT ?? 3000),
        databaseUrl: required("DATABASE_URL"),
        apiBase: required("API_BASE_URL"),
        logLevel: env.LOG_LEVEL ?? "info"
      };
      if (!Number.isInteger(config.port) || config.port < 1 || config.port > 65535) errors.push("PORT must be 1-65535");
      if (config.apiBase && !config.apiBase.startsWith("https://")) errors.push("API_BASE_URL must use https");
      if (!["debug", "info", "warn", "error"].includes(config.logLevel)) errors.push("LOG_LEVEL is invalid");
      if (errors.length) throw new Error("Invalid configuration:\\n- " + errors.join("\\n- "));
      return Object.freeze(config);
    }
    console.log(loadConfig({ DATABASE_URL: "sqlite:./app.db", API_BASE_URL: "https://api.example.com" }));
    try { loadConfig({ PORT: "99999", API_BASE_URL: "http://api.example.com", LOG_LEVEL: "loud" }); }
    catch (e) { console.log(e.message); }
   """, ["{port: 3000, databaseUrl: \"sqlite:./app.db\", apiBase: \"https://api.example.com\", logLevel: \"info\"}", "Invalid configuration:\n- DATABASE_URL is required\n- PORT must be 1-65535\n- API_BASE_URL must use https\n- LOG_LEVEL is invalid"], ["Reading process.env deep inside the code, so a missing value crashes the first request at 3 a.m."], "Add a REQUIRED_IN_PRODUCTION list that only applies when NODE_ENV is production.", ["configuration", "fail fast"], "deployment", "server start-up", difficulty="intermediate"),
  EX("health", "A health check endpoint", "Report whether the app and its dependencies are ready.", """
    let dbUp = true;
    const checks = { database: async () => dbUp, cache: async () => true };
    const server = academy.createServer(async (req, res) => {
      if (req.url !== "/health") { res.statusCode = 404; return res.end(); }
      const results = {};
      for (const [name, check] of Object.entries(checks)) results[name] = (await check()) ? "ok" : "down";
      const healthy = Object.values(results).every((v) => v === "ok");
      res.statusCode = healthy ? 200 : 503;
      res.setHeader("Content-Type", "application/json");
      res.end(JSON.stringify({ status: healthy ? "ok" : "degraded", version: "1.4.2", checks: results }));
    });
    (async () => {
      let r = await server.request("GET", "/health");
      console.log(r.status, r.body);
      dbUp = false;
      r = await server.request("GET", "/health");
      console.log(r.status, r.body);
    })();
   """, ["200 {\"status\":\"ok\",\"version\":\"1.4.2\",\"checks\":{\"database\":\"ok\",\"cache\":\"ok\"}}", "503 {\"status\":\"degraded\",\"version\":\"1.4.2\",\"checks\":{\"database\":\"down\",\"cache\":\"ok\"}}"], ["A health check that always returns 200, so traffic goes to a broken instance."], "Add a timeout so a hanging check counts as down.", ["health checks", "readiness"], "deployment", "server", difficulty="advanced"),
  EX("flags", "Feature flags with percentage rollout", "Deterministic bucketing: the same user always gets the same answer.", """
    function bucket(userId) {
      let h = 2166136261;
      for (const ch of userId) { h ^= ch.charCodeAt(0); h = Math.imul(h, 16777619) >>> 0; }
      return h % 100;
    }
    const flags = { newCheckout: { enabled: true, percent: 25, allow: ["staff-1"] }, darkMode: { enabled: false, percent: 100, allow: [] } };
    function isOn(flag, userId) {
      const f = flags[flag];
      if (!f || !f.enabled) return false;
      return f.allow.includes(userId) || bucket(userId) < f.percent;
    }
    const users = Array.from({ length: 1000 }, (_, i) => "user-" + i);
    const on = users.filter((u) => isOn("newCheckout", u)).length;
    console.log("newCheckout for", on, "of 1000 users (target 25%)");
    console.log("same answer twice:", isOn("newCheckout", "user-42") === isOn("newCheckout", "user-42"));
    console.log("staff override:", isOn("newCheckout", "staff-1"), "| darkMode:", isOn("darkMode", "user-1"));
   """, ["newCheckout for 246 of 1000 users (target 25%)", "same answer twice: true", "staff override: true | darkMode: false"], ["Using Math.random() for each check, so users flip between old and new versions."], "Raise the rollout to 50% and confirm everyone in the first 25% stays included.", ["feature flags", "canary releases"], "deployment", "checkout", difficulty="advanced"),
  EX("rollback", "Automatic rollback on errors", "Compare the canary's error rate with the stable version and decide.", """
    function decide(stable, canary, { minRequests = 200, maxRatio = 2, maxRate = 0.02 } = {}) {
      if (canary.requests < minRequests) return "wait: not enough traffic (" + canary.requests + ")";
      const s = stable.errors / stable.requests, c = canary.errors / canary.requests;
      if (c > maxRate || c > s * maxRatio) return "rollback: canary " + (c * 100).toFixed(1) + "% vs stable " + (s * 100).toFixed(1) + "%";
      return "promote: canary " + (c * 100).toFixed(1) + "% errors";
    }
    const stable = { requests: 20000, errors: 60 };
    console.log(decide(stable, { requests: 120, errors: 0 }));
    console.log(decide(stable, { requests: 1000, errors: 4 }));
    console.log(decide(stable, { requests: 1000, errors: 12 }));
   """, ["wait: not enough traffic (120)", "promote: canary 0.4% errors", "rollback: canary 1.2% vs stable 0.3%"], ["Promoting after one minute and twenty requests."], "Add a latency check: roll back if the canary's p95 is 50% slower.", ["canary releases", "rollback"], "deployment", "release automation", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "secret-in-code", "title": "The configuration in the code", "objective": "Move an environment-specific value to configuration.",
   "starter": """
    const env = { API_BASE_URL: "https://staging-api.example.com" };   // set by each environment
    const API_BASE_URL = "https://api.example.com";                    // hard-coded
    const ordersUrl = API_BASE_URL + "/orders";
    console.log(ordersUrl);
   """,
   "prediction": {"question": "Running in staging, what is printed?", "options": ["https://staging-api.example.com/orders", "https://api.example.com/orders", "undefined/orders", "An error"], "answer": 1, "explanation": "The hard-coded production URL ignores the environment, so staging calls production."},
   "instructions": ["Predict, then run.", "Read the URL from env.API_BASE_URL instead of hard-coding it.", "Press **Run Tests**."],
   "sampleInput": "staging environment", "expectedOutput": "https://staging-api.example.com/orders",
   "hints": ["Remove the hard-coded value.", "const API_BASE_URL = env.API_BASE_URL;", "Real apps read process.env and validate it at start-up."],
   "solution": """
    const env = { API_BASE_URL: "https://staging-api.example.com" };   // set by each environment
    const API_BASE_URL = env.API_BASE_URL;
    const ordersUrl = API_BASE_URL + "/orders";
    console.log(ordersUrl);
   """,
   "tests": [{"name": "Uses the environment", "kind": "output", "expect": ["https://staging-api.example.com/orders"]}]},
  {"type": "B", "slug": "semver", "title": "Version bumps from commits", "objective": "Compute the next semantic version from conventional commit messages.",
   "starter": """
    // nextVersion(current, commits): commits are messages like "feat: ...", "fix: ...", "docs: ...".
    //   any message containing "BREAKING CHANGE" or a type ending in "!" (e.g. "feat!: ...") -> major bump
    //   else any "feat" -> minor bump; else any "fix" or "perf" -> patch bump; else unchanged
    //   Bumping resets lower parts: 1.4.2 major -> 2.0.0, minor -> 1.5.0, patch -> 1.4.3
    console.log(nextVersion("1.4.2", ["fix: rounding", "docs: readme"]));
    console.log(nextVersion("1.4.2", ["feat: waiting list", "fix: email"]));
    console.log(nextVersion("1.4.2", ["feat!: new booking API"]));
    console.log(nextVersion("1.4.2", ["docs: typo", "chore: deps"]));
   """,
   "instructions": ["Write `nextVersion(current, commits)`.", "Press **Run Tests**."],
   "sampleInput": "four release candidates", "expectedOutput": "1.4.3\n1.5.0\n2.0.0\n1.4.2",
   "hints": ["Get the type with /^(\\w+)(!)?:/.", "Decide the bump level first, then compute the version.", "const [ma, mi, pa] = current.split(\".\").map(Number)."],
   "solution": """
    function nextVersion(current, commits) {
      let level = 0;
      for (const msg of commits) {
        const m = /^(\\w+)(!)?:/.exec(msg) || [];
        if (msg.includes("BREAKING CHANGE") || m[2]) level = Math.max(level, 3);
        else if (m[1] === "feat") level = Math.max(level, 2);
        else if (m[1] === "fix" || m[1] === "perf") level = Math.max(level, 1);
      }
      const [ma, mi, pa] = current.split(".").map(Number);
      if (level === 3) return (ma + 1) + ".0.0";
      if (level === 2) return ma + "." + (mi + 1) + ".0";
      if (level === 1) return ma + "." + mi + "." + (pa + 1);
      return current;
    }
    console.log(nextVersion("1.4.2", ["fix: rounding", "docs: readme"]));
    console.log(nextVersion("1.4.2", ["feat: waiting list", "fix: email"]));
    console.log(nextVersion("1.4.2", ["feat!: new booking API"]));
    console.log(nextVersion("1.4.2", ["docs: typo", "chore: deps"]));
   """,
   "tests": [{"name": "Bumps versions", "kind": "output", "expect": ["1.4.3", "1.5.0", "2.0.0", "1.4.2"]},
             {"name": "Breaking change footer", "kind": "value", "expr": "nextVersion(\"0.9.9\", [\"fix: x\\n\\nBREAKING CHANGE: removed y\"])", "expect": "1.0.0"}]},
  {"type": "C", "slug": "release-gate", "title": "A release gate", "objective": "Decide whether a build may be promoted to production from pipeline results.",
   "starter": """
    // gate(build) returns { allowed, reasons } for a build object:
    //   { checks: { lint, tests, build }, coverage, criticalVulns, stagingSmoke, approvedBy, frozen }
    // Rules, in this order (each failing rule adds one reason):
    //   every check must be "pass" -> reason "<check> is <status>" for each that is not
    //   coverage must be at least 80 -> "coverage <n>% below 80%"
    //   criticalVulns must be 0 -> "<n> critical vulnerabilities"
    //   stagingSmoke must be true -> "staging smoke test not passed"
    //   approvedBy must be a non-empty string -> "no approval"
    //   frozen must not be true -> "release freeze is active"
    // allowed is true only when there are no reasons.
    const good = { checks: { lint: "pass", tests: "pass", build: "pass" }, coverage: 86, criticalVulns: 0, stagingSmoke: true, approvedBy: "sam", frozen: false };
    console.log(gate(good));
    console.log(gate({ ...good, checks: { ...good.checks, tests: "fail" }, coverage: 72, approvedBy: "", frozen: true }));
   """,
   "instructions": ["Write `gate(build)`.", "Press **Run Tests**."],
   "sampleInput": "two builds", "expectedOutput": "{allowed: true, reasons: []}\n{allowed: false, reasons: [\"tests is fail\", \"coverage 72% below 80%\", \"no approval\", \"release freeze is active\"]}",
   "hints": ["Push reasons into an array in rule order.", "Object.entries(build.checks) for the checks.", "allowed: reasons.length === 0."],
   "solution": """
    function gate(build) {
      const reasons = [];
      for (const [name, status] of Object.entries(build.checks)) if (status !== "pass") reasons.push(name + " is " + status);
      if (!(build.coverage >= 80)) reasons.push("coverage " + build.coverage + "% below 80%");
      if (build.criticalVulns !== 0) reasons.push(build.criticalVulns + " critical vulnerabilities");
      if (build.stagingSmoke !== true) reasons.push("staging smoke test not passed");
      if (typeof build.approvedBy !== "string" || !build.approvedBy) reasons.push("no approval");
      if (build.frozen === true) reasons.push("release freeze is active");
      return { allowed: reasons.length === 0, reasons };
    }
    const good = { checks: { lint: "pass", tests: "pass", build: "pass" }, coverage: 86, criticalVulns: 0, stagingSmoke: true, approvedBy: "sam", frozen: false };
    console.log(gate(good));
    console.log(gate({ ...good, checks: { ...good.checks, tests: "fail" }, coverage: 72, approvedBy: "", frozen: true }));
   """,
   "tests": [{"name": "Gates releases", "kind": "output", "expect": ["{allowed: true, reasons: []}", "{allowed: false, reasons: [\"tests is fail\", \"coverage 72% below 80%\", \"no approval\", \"release freeze is active\"]}"]},
             {"name": "Vulnerabilities", "kind": "value", "expr": "gate({ checks: {}, coverage: 90, criticalVulns: 2, stagingSmoke: true, approvedBy: \"a\" }).reasons.join()", "expect": "2 critical vulnerabilities"}]}
 ],
 "prediction": {"code": "const env = { PORT: \"\" };\nconst port = Number(env.PORT ?? 3000);\nconsole.log(port);\n", "question": "What is printed?", "options": ["3000", "0", "NaN", "\"\""], "answer": 1, "explanation": "PORT is an empty string, not undefined, so ?? keeps it and Number(\"\") is 0: a good reason to validate configuration."},
 "debugging": "debug-144",
 "scenario": {"title": "From monthly releases to daily ones", "text": "A booking platform released once a month after a weekend of manual testing. The team added a CI pipeline with lint, 600 tests and a build, deployed every merge to staging automatically, and released to production behind feature flags with a 5% canary. Releases became daily; the one bad release that month rolled back automatically in four minutes.", "code": "const releasesPerMonth = { before: 1, after: 22 };\nconsole.log(releasesPerMonth.after + \" releases, 1 automatic rollback\");\n"},
 "quiz": [
  Q("q-144-1", "Concept", "What does CI do on every push?", ["Deploys to production", "Builds and runs automated checks", "Emails the team", "Backs up the database"], 1, ["That is CD, if at all.", "Correct.", "No.", "No."]),
  Q("q-144-2", "Concept", "What does 'build once, deploy many' mean?", ["Build in production", "The tested artefact is promoted unchanged through environments", "Only one deploy per build", "Build on every server"], 1, ["Risky.", "Correct.", "No.", "No."]),
  Q("q-144-3", "Concept", "What separates deploying from releasing a feature?", ["Git tags", "Feature flags", "Code review", "Minification"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-144-4", "Identify the bug", "Staging sends real emails to customers. Most likely?", ["A slow server", "Production configuration hard-coded or copied into staging", "Too many tests", "Feature flags"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-144-5", "Concept", "What should /health return when the database is down?", ["200 always", "A failure status such as 503 with details", "Nothing", "A redirect"], 1, ["Hides the problem.", "Correct.", "No.", "No."]),
  Q("q-144-6", "Compare two solutions", "Release to 100% at once, or a canary with automatic rollback on errors?", ["100% at once", "Canary with rollback", "Never release", "Release at night only"], 1, ["Higher risk.", "Correct.", "No.", "Does not reduce risk."])
 ],
 "summary": ["CI checks every change; CD ships what passes.", "Build once and promote the same artefact.", "Validate configuration and expose health checks.", "Roll out gradually with flags, canaries and fast rollback."],
 "relatedProject": "project-58", "next": "lesson-145",
 "prompts": PR("deployment and continuous integration", "Explain CI/CD, canaries and rollbacks using a restaurant testing a new dish on a few tables first, as the analogy.", "Give me four pipeline configurations and ask which are unsafe.", "Our releases keep breaking production.", "Give me three deployment improvements to design: config validation, health checks and a canary.", "Review my pipeline and deployment for missing gates, environment leaks and slow rollback.")
}
D144 = {"id": "debug-144", "slug": "flag-flapping", "lesson": "lesson-144", "level": 6, "category": "Deployment", "title": "Users flip between old and new checkout", "env": "worker",
 "problem": "The new checkout is rolled out to 30% of users, but the same user sees the new and the old checkout on different page loads.",
 "reproduce": ["Press **Run Code**.", "Check the same user five times.", "Look at how the flag decides."],
 "expected": "user-7: same answer every time", "actual": "user-7: answers differ",
 "broken": """
  const isOn = (userId, percent) => Math.random() * 100 < percent;
  const answers = new Set(Array.from({ length: 50 }, () => isOn("user-7", 30)));
  console.log("user-7: " + (answers.size === 1 ? "same answer every time" : "answers differ"));
 """,
 "fixed": """
  const bucket = (id) => { let h = 0; for (const ch of id) h = (h * 31 + ch.charCodeAt(0)) >>> 0; return h % 100; };
  const isOn = (userId, percent) => bucket(userId) < percent;
  const answers = new Set(Array.from({ length: 50 }, () => isOn("user-7", 30)));
  console.log("user-7: " + (answers.size === 1 ? "same answer every time" : "answers differ"));
 """,
 "hints": ["Does isOn use the userId?", "Math.random gives a new answer on each call.", "Hash the user id into a stable bucket from 0 to 99."],
 "tests": [{"name": "Stable per user", "kind": "output", "expect": ["user-7: same answer every time"]}],
 "rootCause": "The rollout used Math.random() on every check instead of a deterministic bucket from the user id, so each request was a new coin toss.",
 "prevention": ["Bucket users deterministically by id.", "Test that a user's flag value is stable.", "Log flag decisions with the user id when debugging rollouts."]}

# ------------------------------------------------------------------ Lesson 145
L145 = {
 "number": 145,
 "openingQuestion": "The application is live. How will you find out it is slow or failing before your users tell you, and how will the next developer understand and maintain it?",
 "objective": "Keep an application healthy: write structured logs, track metrics such as error rate and latency percentiles, alert on symptoms users feel, maintain dependencies and technical debt, and document the system with READMEs, API docs, runbooks and changelogs.",
 "prerequisites": ["lesson-144", "lesson-124"], "estimatedMinutes": 55, "skills": ["production-readiness", "monitoring-documentation"],
 "starter": {"code": "const log = (level, message, fields = {}) => console.log(JSON.stringify({ time: \"2026-06-01T09:00:00Z\", level, message, ...fields }));\nlog(\"info\", \"booking created\", { bookingId: \"bk_17\", classId: 42, ms: 38 });\nlog(\"error\", \"payment failed\", { bookingId: \"bk_18\", reason: \"card_declined\" });\n",
  "note": PROD_NOTE},
 "beginner": [
  "**Monitoring** tells you how the application behaves in production: is it up, how fast is it, how often does it fail?",
  "**Structured logs** are JSON objects with fields (level, message, ids, duration). Tools can search and count them; free text is hard to search.",
  "**Metrics** are numbers over time: requests per minute, error rate, response time. **Alerts** notify a person when a metric crosses a threshold.",
  "**Documentation** lets others (and you, later) use and change the system: a README that gets a new developer running, API docs, and notes on decisions."
 ],
 "professional": [
  "Measure latency with **percentiles** (p50, p95, p99), not averages: an average hides the slow requests that annoy users.",
  "Alert on **symptoms** (error rate, latency, failed checkouts) with sensible windows, not on every exception; noisy alerts get ignored.",
  "Never log secrets or personal data. Add a **correlation id** to every log line of a request so one user's journey can be followed across services.",
  "Plan **maintenance**: scheduled dependency updates, a visible technical-debt list, deprecation warnings before removals, **runbooks** for common incidents and a **changelog** for every release."
 ],
 "definitions": [
  {"term": "Structured logging", "definition": "Logging machine-readable records with named fields instead of free text."},
  {"term": "Percentile", "definition": "The value below which a given percentage of measurements fall, such as p95 latency."},
  {"term": "Alert", "definition": "An automatic notification when a monitored condition indicates a problem."},
  {"term": "Runbook", "definition": "Step-by-step instructions for handling a known operational situation."},
  {"term": "Technical debt", "definition": "Shortcuts in code or design that make future changes slower until they are paid back."}
 ],
 "visual": {"object": "object-100", "title": "Production readiness assessment", "caption": "Score an application's monitoring, alerting and documentation against a production checklist."},
 "examples": [
  EX("percentiles", "Averages hide slow requests", "Compare the mean with p50, p95 and p99 for a set of response times.", """
    const ms = [42, 38, 51, 47, 39, 44, 1200, 41, 45, 50, 36, 48, 43, 2400, 40, 46, 49, 37, 44, 41];
    const sorted = [...ms].sort((a, b) => a - b);
    const pct = (p) => sorted[Math.min(sorted.length - 1, Math.ceil((p / 100) * sorted.length) - 1)];
    const mean = ms.reduce((s, x) => s + x, 0) / ms.length;
    console.log("mean", Math.round(mean), "ms");
    console.log("p50", pct(50), "ms | p95", pct(95), "ms | p99", pct(99), "ms");
    console.log("requests over 1 s:", ms.filter((x) => x > 1000).length, "of", ms.length);
   """, ["mean 219 ms", "p50 44 ms | p95 1200 ms | p99 2400 ms", "requests over 1 s: 2 of 20"], ["Reporting the mean, which describes no real request."], "Remove the two slow requests and compare how much each statistic moves.", ["percentiles", "latency"], "monitoring", "API performance", difficulty="intermediate"),
  EX("logger", "A structured logger with redaction and correlation ids", "Every line is JSON, sensitive fields are hidden and a request id ties lines together.", """
    function createLogger(base = {}, { level = "info", out = (line) => console.log(line) } = {}) {
      const order = ["debug", "info", "warn", "error"];
      const SECRET = /pass(word)?|token|secret|card/i;
      const clean = (fields) => Object.fromEntries(Object.entries(fields).map(([k, v]) => [k, SECRET.test(k) ? "[redacted]" : v]));
      const log = (lvl) => (message, fields = {}) => {
        if (order.indexOf(lvl) < order.indexOf(level)) return;
        out(JSON.stringify({ level: lvl, message, ...base, ...clean(fields) }));
      };
      return { debug: log("debug"), info: log("info"), warn: log("warn"), error: log("error"), child: (more) => createLogger({ ...base, ...more }, { level, out }) };
    }
    const logger = createLogger({ service: "bookings" });
    const reqLog = logger.child({ requestId: "req-7f3a" });
    reqLog.debug("parsing body");
    reqLog.info("login", { user: "ada", password: "hunter2" });
    reqLog.error("payment failed", { cardNumber: "4111111111111111", reason: "declined" });
   """, ["{\"level\":\"info\",\"message\":\"login\",\"service\":\"bookings\",\"requestId\":\"req-7f3a\",\"user\":\"ada\",\"password\":\"[redacted]\"}", "{\"level\":\"error\",\"message\":\"payment failed\",\"service\":\"bookings\",\"requestId\":\"req-7f3a\",\"cardNumber\":\"[redacted]\",\"reason\":\"declined\"}"], ["Logging whole request bodies, including passwords and card numbers."], "Add a time field from an injected clock.", ["structured logging", "redaction", "correlation ids"], "monitoring", "API server", difficulty="advanced"),
  EX("alert", "Alerting on error rate over a window", "Alert only when the error rate stays high for several minutes, not on one bad minute.", """
    const minutes = [
      { requests: 500, errors: 3 }, { requests: 520, errors: 40 }, { requests: 480, errors: 2 },
      { requests: 510, errors: 31 }, { requests: 495, errors: 35 }, { requests: 505, errors: 28 }
    ];
    const threshold = 0.05, needed = 3;
    let streak = 0;
    minutes.forEach((m, i) => {
      const rate = m.errors / m.requests;
      streak = rate > threshold ? streak + 1 : 0;
      const state = streak >= needed ? "ALERT" : rate > threshold ? "watch" : "ok";
      console.log("minute " + (i + 1) + ": " + (rate * 100).toFixed(1) + "% " + state);
    });
   """, ["minute 1: 0.6% ok", "minute 2: 7.7% watch", "minute 3: 0.4% ok", "minute 4: 6.1% watch", "minute 5: 7.1% watch", "minute 6: 5.5% ALERT"], ["Paging someone for every single exception, until alerts are ignored."], "Change the rule to 'at least 3 of the last 5 minutes'.", ["alerting", "error rate"], "monitoring", "on-call", difficulty="intermediate"),
  EX("docs", "Generating docs from JSDoc comments", "Extract function documentation into a Markdown table.", """
    const source = `
    /**
     * Creates a booking for a member.
     * @param {string} memberId - The member's id.
     * @param {number} classId - The class to book.
     * @returns {Booking}
     */
    export function createBooking(memberId, classId) {}

    /**
     * Cancels a booking and frees the place.
     * @param {string} bookingId
     */
    export function cancelBooking(bookingId) {}

    export function internalHelper() {}
    `;
    const docs = [...source.matchAll(/\\/\\*\\*([\\s\\S]*?)\\*\\/\\s*export function (\\w+)\\(([^)]*)\\)/g)].map(([, body, name, params]) => {
      const summary = body.split("\\n").map((l) => l.replace(/^\\s*\\*\\s?/, "").trim()).find((l) => l && !l.startsWith("@"));
      return "| `" + name + "(" + params + ")` | " + summary + " |";
    });
    console.log(["| Function | Description |", "| --- | --- |", ...docs].join("\\n"));
    const undocumented = [...source.matchAll(/export function (\\w+)/g)].map((m) => m[1]).filter((n) => !docs.some((d) => d.includes("`" + n + "(")));
    console.log("undocumented exports:", undocumented);
   """, ["| Function | Description |\n| --- | --- |\n| `createBooking(memberId, classId)` | Creates a booking for a member. |\n| `cancelBooking(bookingId)` | Cancels a booking and frees the place. |", "undocumented exports: [\"internalHelper\"]"], ["Writing API docs by hand in a wiki that drifts away from the code."], "Fail the docs build when an export has no comment.", ["documentation", "JSDoc"], "documentation", "API reference", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "average-hides", "title": "The average that hides the outage", "objective": "See why percentiles matter.",
   "starter": """
    const ms = [100, 100, 100, 100, 100, 100, 100, 100, 100, 5000];
    const mean = ms.reduce((s, x) => s + x, 0) / ms.length;
    console.log("mean:", mean, "ms");
   """,
   "prediction": {"question": "What is printed?", "options": ["mean: 100 ms", "mean: 590 ms", "mean: 5000 ms", "mean: 509 ms"], "answer": 1, "explanation": "5900 / 10 = 590: no real request took 590 ms; nine took 100 and one took 5 seconds."},
   "instructions": ["Predict, then run.", "Also print `p90: <value> ms` and `max: <value> ms` using the sorted list (p90 is the 9th of 10 sorted values).", "Press **Run Tests**."],
   "sampleInput": "ten response times", "expectedOutput": "mean: 590 ms\np90: 100 ms\nmax: 5000 ms",
   "hints": ["Sort a copy numerically.", "The 9th value is index 8.", "Math.max(...ms) for the maximum."],
   "solution": """
    const ms = [100, 100, 100, 100, 100, 100, 100, 100, 100, 5000];
    const mean = ms.reduce((s, x) => s + x, 0) / ms.length;
    console.log("mean:", mean, "ms");
    const sorted = [...ms].sort((a, b) => a - b);
    console.log("p90:", sorted[8], "ms");
    console.log("max:", Math.max(...ms), "ms");
   """,
   "tests": [{"name": "Mean, p90 and max", "kind": "output", "expect": ["mean: 590 ms", "p90: 100 ms", "max: 5000 ms"]}]},
  {"type": "B", "slug": "changelog", "title": "Generate a changelog", "objective": "Turn conventional commits into a grouped changelog entry.",
   "starter": """
    // changelog(version, date, commits) returns Markdown lines:
    //   "## <version> · <date>", then for each group that has entries, in this order:
    //   "### Breaking changes" (type ending in !), "### Features" (feat), "### Fixes" (fix),
    //   each entry "- <description>" with the first letter capitalised. Other types are left out.
    const commits = ["feat: waiting list for full classes", "fix: time zone in reminder emails", "chore: update deps", "feat!: bookings API v2", "fix: double booking on slow networks", "docs: readme"];
    console.log(changelog("2.0.0", "2026-06-01", commits).join("\\n"));
   """,
   "instructions": ["Write `changelog(version, date, commits)`.", "Press **Run Tests**."],
   "sampleInput": "six commits", "expectedOutput": "## 2.0.0 · 2026-06-01\n### Breaking changes\n- Bookings API v2\n### Features\n- Waiting list for full classes\n### Fixes\n- Time zone in reminder emails\n- Double booking on slow networks",
   "hints": ["Parse with /^(\\w+)(!)?:\\s*(.*)$/.", "Collect three arrays, then output the non-empty ones.", "d[0].toUpperCase() + d.slice(1)."],
   "solution": """
    function changelog(version, date, commits) {
      const groups = { breaking: [], feat: [], fix: [] };
      for (const c of commits) {
        const m = /^(\\w+)(!)?:\\s*(.*)$/.exec(c);
        if (!m) continue;
        const text = m[3][0].toUpperCase() + m[3].slice(1);
        if (m[2]) groups.breaking.push(text);
        else if (m[1] === "feat") groups.feat.push(text);
        else if (m[1] === "fix") groups.fix.push(text);
      }
      const lines = ["## " + version + " · " + date];
      for (const [key, title] of [["breaking", "Breaking changes"], ["feat", "Features"], ["fix", "Fixes"]]) {
        if (groups[key].length) lines.push("### " + title, ...groups[key].map((t) => "- " + t));
      }
      return lines;
    }
    const commits = ["feat: waiting list for full classes", "fix: time zone in reminder emails", "chore: update deps", "feat!: bookings API v2", "fix: double booking on slow networks", "docs: readme"];
    console.log(changelog("2.0.0", "2026-06-01", commits).join("\\n"));
   """,
   "tests": [{"name": "Grouped changelog", "kind": "output", "expect": ["## 2.0.0 · 2026-06-01\n### Breaking changes\n- Bookings API v2\n### Features\n- Waiting list for full classes\n### Fixes\n- Time zone in reminder emails\n- Double booking on slow networks"]},
             {"name": "Only fixes", "kind": "value", "expr": "changelog(\"1.0.1\", \"d\", [\"fix: a\"]).join(\"|\")", "expect": "## 1.0.1 · d|### Fixes|- A"}]},
  {"type": "C", "slug": "slo-report", "title": "A service level report", "objective": "Compute availability, latency percentiles and error budget from request logs.",
   "starter": """
    // sloReport(requests, { availabilityTarget, latencyTargetMs, latencyPercentile })
    //   requests: [{ status, ms }]; a request is "good" when status < 500.
    //   availability = good / total, as a percentage with 2 decimals (e.g. "99.50%")
    //   latency = the latencyPercentile (e.g. 95) value of ms using the nearest-rank method:
    //     sorted[ceil(p / 100 * n) - 1]
    //   errorBudget: allowed bad = (1 - availabilityTarget / 100) * total;
    //     "used <bad> of <allowed rounded to 1 decimal> (<percent used, whole number>%)"
    //   status: "ok" when availability >= target and latency <= latencyTargetMs, otherwise "breach: " + the failing parts
    //     joined with " and " ("availability", "latency").
    const requests = [];
    for (let i = 0; i < 400; i++) requests.push({ status: i % 100 === 0 ? 503 : 200, ms: 40 + (i % 20) * 10 });
    console.log(sloReport(requests, { availabilityTarget: 99.5, latencyTargetMs: 250, latencyPercentile: 95 }));
    console.log(sloReport(requests, { availabilityTarget: 99.5, latencyTargetMs: 200, latencyPercentile: 95 }).status);
   """,
   "instructions": ["Write `sloReport`.", "Press **Run Tests**."],
   "sampleInput": "400 requests", "expectedOutput": "{availability: \"99.00%\", latency: 220, errorBudget: \"used 4 of 2.0 (200%)\", status: \"breach: availability\"}\nbreach: availability and latency",
   "hints": ["good = requests.filter((r) => r.status < 500).length.", "Sort the ms values numerically before taking the percentile.", "used percent = Math.round(bad / allowed * 100)."],
   "solution": """
    function sloReport(requests, { availabilityTarget, latencyTargetMs, latencyPercentile }) {
      const total = requests.length;
      const good = requests.filter((r) => r.status < 500).length;
      const bad = total - good;
      const availabilityPct = (good / total) * 100;
      const sorted = requests.map((r) => r.ms).sort((a, b) => a - b);
      const latency = sorted[Math.ceil((latencyPercentile / 100) * total) - 1];
      const allowed = (1 - availabilityTarget / 100) * total;
      const failing = [];
      if (availabilityPct < availabilityTarget) failing.push("availability");
      if (latency > latencyTargetMs) failing.push("latency");
      return {
        availability: availabilityPct.toFixed(2) + "%",
        latency,
        errorBudget: "used " + bad + " of " + allowed.toFixed(1) + " (" + Math.round((bad / allowed) * 100) + "%)",
        status: failing.length ? "breach: " + failing.join(" and ") : "ok"
      };
    }
    const requests = [];
    for (let i = 0; i < 400; i++) requests.push({ status: i % 100 === 0 ? 503 : 200, ms: 40 + (i % 20) * 10 });
    console.log(sloReport(requests, { availabilityTarget: 99.5, latencyTargetMs: 250, latencyPercentile: 95 }));
    console.log(sloReport(requests, { availabilityTarget: 99.5, latencyTargetMs: 200, latencyPercentile: 95 }).status);
   """,
   "tests": [{"name": "Report", "kind": "output", "expect": ["{availability: \"99.00%\", latency: 220, errorBudget: \"used 4 of 2.0 (200%)\", status: \"breach: availability\"}", "breach: availability and latency"]},
             {"name": "Healthy service", "kind": "value", "expr": "sloReport([{ status: 200, ms: 10 }, { status: 404, ms: 20 }], { availabilityTarget: 99, latencyTargetMs: 50, latencyPercentile: 50 }).status", "expect": "ok"}]}
 ],
 "prediction": {"code": "const sorted = [10, 20, 30, 40, 1000];\nconst p = (q) => sorted[Math.ceil(q / 100 * sorted.length) - 1];\nconsole.log(p(50), p(80), p(99));\n", "question": "What is printed?", "options": ["30 40 1000", "20 40 1000", "30 1000 1000", "30 40 40"], "answer": 0, "explanation": "ceil(2.5)=3 -> 30; ceil(4)=4 -> 40; ceil(4.95)=5 -> 1000."},
 "debugging": "debug-145",
 "scenario": {"title": "Catching a slowdown before customers did", "text": "A booking API had an alert on p95 latency above 400 ms for five minutes. One Monday it fired at 07:52: a new index was missing after a migration. The runbook linked from the alert listed the three checks to make, the on-call developer found the missing index in ten minutes, and the morning rush started at 08:30 with normal response times.", "code": "const alertAt = \"07:52\", fixedAt = \"08:04\", rushAt = \"08:30\";\nconsole.log(\"fixed at \" + fixedAt + \", \" + 26 + \" minutes before the rush\");\n"},
 "quiz": [
  Q("q-145-1", "Concept", "Why use p95 instead of the average response time?", ["It is smaller", "It shows what slow requests are like; averages hide them", "Tools require it", "It is cheaper"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-145-2", "Concept", "What makes a log structured?", ["Colour", "Named fields in a machine-readable format such as JSON", "Timestamps only", "Uppercase levels"], 1, ["No.", "Correct.", "Not enough.", "No."]),
  Q("q-145-3", "Concept", "What should an alert be based on?", ["Every exception", "Symptoms users feel, over a time window", "CPU only", "Log volume"], 1, ["Too noisy.", "Correct.", "Not the user's view.", "No."]),
  Q("q-145-4", "Identify the bug", "Customer card numbers appear in the log search. Fix?", ["Delete logs weekly", "Redact sensitive fields in the logger before writing", "Encrypt the screen", "Log less often"], 1, ["Too late.", "Correct.", "No.", "Still leaks."]),
  Q("q-145-5", "Concept", "What is a runbook?", ["A fitness plan", "Step-by-step instructions for handling a known operational situation", "The test suite", "A changelog"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-145-6", "Compare two solutions", "Docs in a wiki edited by hand, or docs generated from code comments and kept in the repository?", ["Wiki only", "Generated and versioned with the code", "No docs", "Slides"], 1, ["Drifts from the code.", "Correct.", "No.", "No."])
 ],
 "summary": ["Log structured JSON with correlation ids and no secrets.", "Track error rates and latency percentiles.", "Alert on user-facing symptoms over windows.", "Maintain dependencies, debt lists, runbooks, READMEs and changelogs."],
 "relatedProject": "project-58", "next": "lesson-146",
 "prompts": PR("monitoring, maintenance and documentation", "Explain monitoring, alerts and runbooks using a hospital's patient monitors and procedures, as the analogy.", "Give me four log lines and alert rules and ask which are useful or dangerous.", "We find out about outages from customer emails.", "Give me three services to design monitoring, alerts and a runbook for.", "Review my logging, alerts and documentation for missing context, leaked data, noisy alerts and stale docs.")
}
D145 = {"id": "debug-145", "slug": "percentile-unsorted", "lesson": "lesson-145", "level": 6, "category": "Monitoring", "title": "The p95 latency is impossibly low", "env": "worker",
 "problem": "The dashboard shows p95 = 45 ms even though several requests took over a second.",
 "reproduce": ["Press **Run Code**.", "Print the array the percentile is read from.", "Check whether it is sorted."],
 "expected": "p95: 1800 ms", "actual": "p95: 45 ms",
 "broken": """
  const ms = [42, 1800, 38, 51, 47, 1200, 39, 44, 41, 45];
  const p = (values, q) => values[Math.ceil((q / 100) * values.length) - 1];
  console.log("p95: " + p(ms, 95) + " ms");
 """,
 "fixed": """
  const ms = [42, 1800, 38, 51, 47, 1200, 39, 44, 41, 45];
  const p = (values, q) => { const sorted = [...values].sort((a, b) => a - b); return sorted[Math.ceil((q / 100) * sorted.length) - 1]; };
  console.log("p95: " + p(ms, 95) + " ms");
 """,
 "hints": ["A percentile is a position in what kind of list?", "The list is in arrival order, not sorted.", "Sort a copy numerically first."],
 "tests": [{"name": "Correct percentile", "kind": "output", "expect": ["p95: 1800 ms"]}],
 "rootCause": "The percentile was read from the unsorted list of measurements, so it returned whatever value happened to be at that position.",
 "prevention": ["Sort a copy numerically before computing percentiles.", "Test percentile code with a known distribution.", "Compare p95 with max as a sanity check."]}

if __name__ == "__main__":
    for L in (L141, L142, L143, L144, L145): write_lesson(L)
    for D in (D141, D142, D143, D144, D145): write_debug(D)
    print("module 29 written")
