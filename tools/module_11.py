"""Module 11 · The Document Object Model (Lessons 51–55)."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR
from lv3 import DEX

# ------------------------------------------------------------------ Lesson 51
L51 = {
 "number": 51,
 "openingQuestion": "A web page looks like text and boxes, but JavaScript sees something else. What does a page look like to your code?",
 "objective": "Describe the DOM as a tree of nodes, move between parents, children and siblings, and tell element nodes from text nodes.",
 "prerequisites": ["lesson-038", "lesson-001"], "estimatedMinutes": 40, "skills": ["dom", "dom-tree"],
 "starter": {"code": "const menu = document.getElementById(\"menu\");\nconsole.log(menu.tagName, menu.children.length);\nconsole.log(menu.firstElementChild.textContent);\n", "note": "The HTML panel holds a list. JavaScript reads it as objects: the list element, its children and their text."},
 "beginner": [
  "When a browser loads HTML it builds the **DOM** (Document Object Model): one JavaScript object for every element and piece of text, arranged as a **tree**.",
  "`document` is the root object. `document.body` is the `<body>` element, and every tag inside it is a **node** in the tree.",
  "An element's **children** are the elements directly inside it. Its **parent** is the element that contains it, and elements side by side are **siblings**.",
  "Text inside a tag is a separate **text node**. Properties like `children` and `firstElementChild` skip text nodes; `childNodes` includes them."
 ],
 "professional": [
  "Nodes have a `nodeType`: 1 for elements, 3 for text, 8 for comments. `Element` extends `Node`, so elements get extra APIs such as `classList` and `querySelector`.",
  "Whitespace between tags becomes text nodes. That is why `firstChild` is often an empty-looking text node while `firstElementChild` is the tag you expect.",
  "`children` is a live `HTMLCollection` that updates as the DOM changes; `querySelectorAll` (next lesson) returns a static `NodeList` snapshot.",
  "The DOM is not the HTML source: the browser fixes invalid markup, and scripts change the tree after loading. DevTools' Elements panel shows the live DOM, not the original file."
 ],
 "definitions": [
  {"term": "DOM", "definition": "The Document Object Model: the browser's tree of objects representing a page."},
  {"term": "Node", "definition": "Any item in the DOM tree: an element, a text node or a comment."},
  {"term": "Element", "definition": "A node created from an HTML tag, such as a p or li element."},
  {"term": "Text node", "definition": "A node holding the text between tags, including whitespace."},
  {"term": "Parent, child and sibling", "definition": "Relationships in the DOM tree: the container, the elements directly inside, and elements at the same level."}
 ],
 "visual": {"object": "object-036", "title": "DOM tree inspector", "caption": "Type HTML and see the tree the browser builds: elements, text nodes and attributes, level by level."},
 "examples": [
  DEX("children", "Children of an element", "children lists the elements directly inside another element.", """
    <ul id="menu">
      <li>Home</li>
      <li>Shop</li>
      <li>Contact</li>
    </ul>
   """, """
    const menu = document.getElementById("menu");
    console.log(menu.tagName, menu.children.length);
    console.log(menu.firstElementChild.textContent, menu.lastElementChild.textContent);
   """, ["UL 3", "Home Contact"], ["Expecting tagName in lower case; HTML element names are reported in upper case."], "Add a fourth item to the HTML and run again.", ["DOM tree", "children"], "DOM navigation", "site menu", api="Element.children"),
  DEX("relatives", "Parents and siblings", "Every element knows its parent and its neighbours.", """
    <article>
      <h2>Release notes</h2>
      <p id="body">Version 2 is out.</p>
    </article>
   """, """
    const body = document.getElementById("body");
    console.log(body.parentElement.tagName);
    console.log(body.previousElementSibling.textContent);
    console.log(body.nextElementSibling);
   """, ["ARTICLE", "Release notes", "null"], ["Expecting nextElementSibling to be an empty element; it is null when there is none."], "Log the article's parent tag too.", ["parentElement", "siblings"], "DOM navigation", "blog", api="Element.parentElement"),
  DEX("text-nodes", "Elements and text nodes", "childNodes includes text; children includes only elements.", """
    <p id="note">Hello <b>world</b>!</p>
   """, """
    const note = document.getElementById("note");
    console.log(note.childNodes.length, note.children.length);
    const kinds = [...note.childNodes].map((n) => n.nodeType === 1 ? n.tagName : "#text");
    console.log(kinds.join(" "));
   """, ["3 1", "#text B #text"], ["Using childNodes[0] and getting a text node instead of the element you wanted."], "Remove the exclamation mark and predict both numbers.", ["text nodes", "nodeType"], "node types", "rich text", difficulty="intermediate", api="Node.childNodes"),
  DEX("depth", "How deep is an element?", "Walking up with parentElement until there is none measures depth.", """
    <h1>Shop</h1>
    <main>
      <section>
        <p>Featured</p>
      </section>
    </main>
   """, """
    function depth(el) {
      let d = 0;
      while (el.parentElement) {
        d++;
        el = el.parentElement;
      }
      return d;
    }
    console.log(document.documentElement.tagName);
    console.log(document.body.children.length);
    console.log(depth(document.querySelector("p")));
   """, ["HTML", "2", "4"], ["Forgetting that html and body are part of the tree too."], "Return the list of tag names on the way up instead of a number.", ["tree", "loops"], "tree walking", "page outline", difficulty="intermediate", api="Element.parentElement")
 ],
 "exercises": [
  {"type": "A", "slug": "last-menu-item", "title": "Read the last menu item", "objective": "Use the length of children instead of a fixed index.", "env": "dom",
   "html": """
    <ul id="menu">
      <li>Home</li>
      <li>Shop</li>
      <li>Contact</li>
    </ul>
   """,
   "starter": """
    const items = document.getElementById("menu").children;
    console.log(items[3].textContent);
   """,
   "prediction": {"question": "What happens with the starter?", "options": ["It prints Contact", "A TypeError: items[3] is undefined", "It prints undefined", "It prints Home"], "answer": 1, "explanation": "There are three items at indexes 0, 1 and 2, so items[3] is undefined."},
   "instructions": ["Predict, then run.", "Print the last item's text without hard-coding its index, so it still works if items are added.", "Press **Run Tests**."],
   "sampleInput": "three menu items", "expectedOutput": "Contact",
   "hints": ["Indexes start at 0.", "The last index is length - 1, or use lastElementChild.", "items[items.length - 1].textContent"],
   "solution": """
    const items = document.getElementById("menu").children;
    console.log(items[items.length - 1].textContent);
   """,
   "tests": [{"name": "Prints Contact", "kind": "output", "expect": ["Contact"]}, {"name": "No fixed index 2 or 3", "kind": "check", "code": r"return !/items\[\s*[23]\s*\]/.test(__jspa.source)", "expectText": "no hard-coded last index"}]},
  {"type": "B", "slug": "list-summary", "title": "List summary", "objective": "Read a heading and count list items.", "env": "dom",
   "html": """
    <h2 id="title">Groceries</h2>
    <ul id="list">
      <li>Milk</li>
      <li>Bread</li>
      <li>Eggs</li>
      <li>Apples</li>
    </ul>
   """,
   "starter": """
    const title = document.getElementById("title");
    const list = document.getElementById("list");
    // TODO: print "Groceries: 4 items" using the DOM (do not type the number)
   """,
   "instructions": ["Print `Groceries: 4 items` by reading the heading text and counting the list's children.", "Press **Run Tests**."],
   "sampleInput": "a heading and four items", "expectedOutput": "Groceries: 4 items",
   "hints": ["textContent gives the heading text.", "children.length counts the items.", "console.log(`${title.textContent}: ${list.children.length} items`);"],
   "solution": """
    const title = document.getElementById("title");
    const list = document.getElementById("list");
    console.log(`${title.textContent}: ${list.children.length} items`);
   """,
   "tests": [{"name": "Prints the summary", "kind": "output", "expect": ["Groceries: 4 items"]}, {"name": "Counts with children", "kind": "check", "code": r"return /children\.length/.test(__jspa.source) && !/\b4 items/.test(__jspa.source)", "expectText": "children.length, no typed 4"}]},
  {"type": "C", "slug": "page-outline", "title": "Page outline", "objective": "Walk the DOM tree recursively.", "env": "dom",
   "html": """
    <div id="page">
      <header><h1>Shop</h1></header>
      <main>
        <p>Welcome</p>
        <ul><li>Tea</li></ul>
      </main>
    </div>
   """,
   "starter": """
    // Write outline(el, depth = 0)
   """,
   "instructions": ["`outline(el, depth = 0)` returns an array of tag names for el and every element inside it, each prefixed with \"- \" once per level of depth.", "Print each line of `outline(document.getElementById(\"page\"))` with console.log.", "Press **Run Tests**."],
   "sampleInput": "the page in the HTML panel", "expectedOutput": "DIV\n- HEADER\n- - H1\n- MAIN\n- - P\n- - UL\n- - - LI",
   "hints": ["Start the array with this element's line.", "Loop over el.children and add the lines from outline(child, depth + 1).", "\"- \".repeat(depth) + el.tagName"],
   "solution": """
    function outline(el, depth = 0) {
      const lines = ["- ".repeat(depth) + el.tagName];
      for (const child of el.children) lines.push(...outline(child, depth + 1));
      return lines;
    }
    for (const line of outline(document.getElementById("page"))) console.log(line);
   """,
   "tests": [{"name": "Prints the outline", "kind": "output", "expect": ["DIV", "- HEADER", "- - H1", "- MAIN", "- - P", "- - UL", "- - - LI"]}, {"name": "Works on a smaller tree", "kind": "value", "expr": "outline(document.querySelector(\"header\"))", "expect": ["HEADER", "- H1"]}]}
 ],
 "prediction": {"code": "// HTML: <ul id=\"u\">\n//   <li>A</li>\n// </ul>\nconst u = document.getElementById(\"u\");\nconsole.log(u.childNodes.length, u.children.length);\n", "question": "What is printed?", "options": ["1 1", "3 1", "2 1", "3 3"], "answer": 1, "explanation": "The whitespace before and after the li becomes two text nodes, so childNodes has 3 nodes but children has 1 element."},
 "debugging": "debug-051",
 "scenario": {"title": "Reading a page before changing it", "text": "A help widget needs the page's headings to build a table of contents. It walks the DOM tree from the main element and collects every h2, without the page author adding anything special.", "code": "// In a page: [...document.querySelector(\"main\").children]\n//   .filter((el) => el.tagName === \"H2\")\n//   .map((h) => h.textContent)\nconsole.log(\"Collect the h2 elements inside main\");\n"},
 "quiz": [
  Q("q-051-1", "Concept", "What is the DOM?", ["The HTML file on disk", "The browser's tree of objects representing the page", "A CSS framework", "The JavaScript console"], 1, ["The DOM is built from it and can differ.", "Correct.", "Not related.", "Not related."]),
  Q("q-051-2", "Predict the output", "What is printed for `<ul id=\"m\"><li>A</li><li>B</li></ul>`?", ["2", "1", "0", "3"], 0, ["Correct.", "There are two li elements.", "There are children.", "No whitespace between tags here, and children skips text anyway."], 'console.log(document.getElementById("m").children.length);'),
  Q("q-051-3", "Concept", "Which property skips text nodes?", ["childNodes", "firstChild", "children", "nodeValue"], 2, ["It includes text nodes.", "It can be a text node.", "Correct.", "That is a node's text value."]),
  Q("q-051-4", "Identify the bug", "Why is the label empty for `<ul>\\n  <li>Milk</li>\\n</ul>`?", ["firstChild is the whitespace text node", "li elements have no text", "trim removes the text", "ul has no children"], 0, ["Correct: use firstElementChild.", "It has text.", "trim keeps Milk.", "It has one."], 'const label = document.querySelector("ul").firstChild.textContent.trim();'),
  Q("q-051-5", "Predict the output", "What does the tagName of a paragraph element print?", ["p", "P", "<p>", "paragraph"], 1, ["HTML tag names are upper case in tagName.", "Correct.", "Only the name.", "It is the tag name."]),
  Q("q-051-6", "Compare two solutions", "To get the last item of a list element `list`, which is more robust?", ["list.children[2]", "list.lastElementChild", "list.childNodes[2]", "list.lastChild"], 1, ["Breaks when the list changes length.", "Correct.", "May be a text node and fixed index.", "May be a text node."])
 ],
 "summary": ["The DOM is a tree of objects built from the page.", "Elements have parents, children and siblings.", "Text is stored in separate text nodes.", "children and the *ElementChild properties skip text nodes."],
 "relatedProject": "project-09", "next": "lesson-052",
 "prompts": PR("the DOM tree", "Explain the DOM tree with a small HTML page, showing parents, children, siblings and text nodes.", "Give me six small HTML snippets with DOM navigation code and ask what each prints.", "My code reads firstChild and gets an empty value instead of the element.", "Create three exercises that walk and summarise a DOM tree.", "Review my DOM navigation code and suggest more robust properties.")
}
D51 = {"id": "debug-051", "slug": "first-item-blank", "lesson": "lesson-051", "level": 3, "category": "Text nodes", "title": "The first item shows a blank label", "env": "dom",
 "html": """
  <ul id="list">
    <li>Milk</li>
    <li>Bread</li>
  </ul>
 """,
 "problem": "The shopping widget should say \"First: Milk\", but it shows \"First: \" with nothing after it.",
 "reproduce": ["Press **Run Code**.", "Log `list.childNodes` and look at the first node.", "Compare childNodes with children."],
 "expected": "First: Milk", "actual": "First: ",
 "broken": """
  const list = document.getElementById("list");
  const first = list.childNodes[0];
  const label = "First: " + first.textContent.trim();
  console.log(label);
 """,
 "fixed": """
  const list = document.getElementById("list");
  const first = list.children[0];
  const label = "First: " + first.textContent.trim();
  console.log(label);
 """,
 "hints": ["What kind of node is childNodes[0]?", "The line break and spaces before the first li form a text node.", "Use children[0] or firstElementChild, which skip text nodes."],
 "tests": [{"name": "Prints First: Milk", "kind": "output", "expect": ["First: Milk"]}, {"name": "label is correct", "kind": "value", "expr": "label", "expect": "First: Milk"}],
 "rootCause": "childNodes includes the whitespace text node before the first li, so the code read a blank text node instead of the element.",
 "prevention": ["Use children, firstElementChild and the other *Element* properties for elements.", "Log nodeType when a node is not what you expect.", "Prefer querySelector for specific elements."]}

# ------------------------------------------------------------------ Lesson 52
L52 = {
 "number": 52,
 "openingQuestion": "A page has hundreds of elements. How does your code find exactly the price, the button or the list it needs?",
 "objective": "Select elements with getElementById, querySelector and querySelectorAll using CSS selectors, handle missing elements, and search inside a container.",
 "prerequisites": ["lesson-051"], "estimatedMinutes": 40, "skills": ["dom", "selectors"],
 "starter": {"code": "const intro = document.querySelector(\"#intro\");\nconsole.log(intro.textContent);\nconst items = document.querySelectorAll(\".item\");\nconsole.log(items.length);\n", "note": "querySelector takes a CSS selector and returns the first match; querySelectorAll returns all matches."},
 "beginner": [
  "`document.getElementById(\"total\")` finds the element with `id=\"total\"`. Note: no `#` here.",
  "`document.querySelector(selector)` accepts any CSS selector (`#id`, `.class`, `tag`, `[attr]`) and returns the **first** match, or `null`.",
  "`document.querySelectorAll(selector)` returns a **NodeList** of every match. It has `length` and `forEach`, and you can spread it into an array.",
  "Call `querySelector` on an element instead of `document` to search only inside that element."
 ],
 "professional": [
  "A missing element gives `null`, and calling a method on null throws. Decide whether a missing element is a bug (fail loudly) or optional (use `?.`).",
  "querySelectorAll returns a static snapshot; elements added later are not included. getElementsByClassName returns a live collection.",
  "Prefer stable hooks for scripts, such as ids or `data-*` attributes, over styling classes that designers may rename.",
  "Scoped queries (`card.querySelector(\".price\")`) keep components independent and avoid matching the same class elsewhere on the page."
 ],
 "definitions": [
  {"term": "Selector", "definition": "A CSS pattern such as #id, .class or tag that matches elements."},
  {"term": "querySelector", "definition": "Returns the first element matching a selector, or null."},
  {"term": "querySelectorAll", "definition": "Returns a static NodeList of all elements matching a selector."},
  {"term": "NodeList", "definition": "A list-like collection of nodes with length and forEach."}
 ],
 "visual": {"object": "object-037", "title": "CSS selector explorer", "caption": "Type a selector and see exactly which elements in the HTML it matches, in document order."},
 "examples": [
  DEX("selectors", "Three kinds of selector", "Ids use #, classes use ., attributes use [ ].", """
    <nav>
      <a href="/" class="active">Home</a>
      <a href="/shop">Shop</a>
    </nav>
    <p id="intro">Welcome back</p>
   """, """
    console.log(document.querySelector("#intro").textContent);
    console.log(document.querySelector(".active").textContent);
    console.log(document.querySelector('a[href="/shop"]').textContent);
    console.log(document.getElementById("intro") === document.querySelector("#intro"));
   """, ["Welcome back", "Home", "Shop", "true"], ["Writing getElementById(\"#intro\"); getElementById takes the bare id."], "Select the first a element with the tag selector.", ["querySelector", "CSS selectors"], "selecting elements", "navigation bar", api="document.querySelector"),
  DEX("all-matches", "Every match", "querySelectorAll returns all matching elements.", """
    <ul>
      <li class="item">Tea</li>
      <li class="item sold-out">Cake</li>
      <li class="item">Juice</li>
    </ul>
   """, """
    const items = document.querySelectorAll(".item");
    console.log(items.length);
    items.forEach((li) => console.log(li.textContent));
    console.log(document.querySelectorAll(".sold-out").length);
   """, ["3", "Tea", "Cake", "Juice", "1"], ["Using querySelector and getting only the first match."], "Select only the items that are not sold out with .item:not(.sold-out).", ["querySelectorAll", "NodeList"], "selecting many", "menu"),
  DEX("missing", "When nothing matches", "A selector with no match gives null.", """
    <p id="status">Online</p>
   """, """
    const banner = document.querySelector("#banner");
    console.log(banner);
    console.log(banner?.textContent ?? "no banner on this page");
    console.log(document.querySelectorAll(".none").length);
   """, ["null", "no banner on this page", "0"], ["Calling banner.textContent without checking, which throws a TypeError."], "Add a banner element and run again.", ["null", "optional chaining"], "missing elements", "status page", difficulty="intermediate"),
  DEX("scoped", "Search inside a container", "Calling querySelector on an element searches only inside it.", """
    <div class="card" id="card-1"><h3>Mug</h3><span class="price">$8</span></div>
    <div class="card" id="card-2"><h3>Lamp</h3><span class="price">$30</span></div>
   """, """
    const card = document.querySelector("#card-2");
    console.log(card.querySelector(".price").textContent);
    console.log(document.querySelector(".price").textContent);
   """, ["$30", "$8"], ["Searching the whole document and getting the first card's price."], "Loop over every .card and print its name and price.", ["scoped queries"], "components", "product grid", difficulty="intermediate"),
  DEX("to-array", "NodeList to array", "Spreading a NodeList unlocks map, filter and reduce.", """
    <span class="price">12</span>
    <span class="price">5.5</span>
    <span class="price">20</span>
   """, """
    const prices = [...document.querySelectorAll(".price")].map((el) => Number(el.textContent));
    console.log(prices);
    console.log(prices.reduce((a, b) => a + b, 0));
   """, ["[12, 5.5, 20]", "37.5"], ["Calling map directly on a NodeList, which does not have map."], "Print only the prices above 10.", ["NodeList", "map"], "collecting values", "price list", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-selector", "title": "Fix the selector", "objective": "Use the right selector syntax for an id.", "env": "dom",
   "html": """
    <p id="total">$42</p>
   """,
   "starter": """
    const total = document.querySelector("total");
    console.log("Total: " + total.textContent);
   """,
   "prediction": {"question": "What happens with the starter?", "options": ["Total: $42", "A TypeError because querySelector returned null", "Total: undefined", "Total: total"], "answer": 1, "explanation": "\"total\" is a tag selector; there is no <total> element, so the result is null."},
   "instructions": ["Predict, then run.", "Fix the selector so it prints `Total: $42`.", "Press **Run Tests**."],
   "sampleInput": "one paragraph", "expectedOutput": "Total: $42",
   "hints": ["Which character marks an id in CSS?", "A selector without # or . matches tag names.", "document.querySelector(\"#total\")"],
   "solution": """
    const total = document.querySelector("#total");
    console.log("Total: " + total.textContent);
   """,
   "tests": [{"name": "Prints the total", "kind": "output", "expect": ["Total: $42"]}]},
  {"type": "B", "slug": "sum-prices", "title": "Sum the prices", "objective": "Collect values from every matching element.", "env": "dom",
   "html": """
    <ul>
      <li>Tea <span class="price">4</span></li>
      <li>Cake <span class="price">6</span></li>
      <li>Soup <span class="price">25</span></li>
    </ul>
   """,
   "starter": """
    // TODO: select every .price, add up the numbers and print "Sum: 35"
   """,
   "instructions": ["Use querySelectorAll to read every `.price` and print `Sum: 35`.", "Do not type the total.", "Press **Run Tests**."],
   "sampleInput": "three prices", "expectedOutput": "Sum: 35",
   "hints": ["querySelectorAll(\".price\") gives all three.", "Convert each textContent with Number.", "let sum = 0; document.querySelectorAll(\".price\").forEach((el) => sum += Number(el.textContent));"],
   "solution": """
    let sum = 0;
    document.querySelectorAll(".price").forEach((el) => {
      sum += Number(el.textContent);
    });
    console.log(`Sum: ${sum}`);
   """,
   "tests": [{"name": "Prints Sum: 35", "kind": "output", "expect": ["Sum: 35"]}, {"name": "Uses querySelectorAll", "kind": "check", "code": r"return /querySelectorAll\(/.test(__jspa.source) && !/\b35\b/.test(__jspa.source)", "expectText": "querySelectorAll, no typed total"}]},
  {"type": "C", "slug": "query-helpers", "title": "Query helpers", "objective": "Write reusable selection helpers with scoped searches.", "env": "dom",
   "html": """
    <section id="todo">
      <h2>To do</h2>
      <ul><li class="task">Write report</li><li class="task urgent">Pay invoice</li></ul>
    </section>
    <section id="done">
      <h2>Done</h2>
      <ul><li class="task">Book venue</li></ul>
    </section>
   """,
   "starter": """
    // Write textsOf(selector, root = document) and countIn(sectionId, selector)
   """,
   "instructions": ["`textsOf(selector, root = document)` returns an array of the trimmed text of every match inside root.", "`countIn(sectionId, selector)` returns how many matches are inside the section with that id, or 0 if the section does not exist.", "Print `textsOf(\".task\")` and `countIn(\"todo\", \".task\")`.", "Press **Run Tests**."],
   "sampleInput": "two sections", "expectedOutput": "[\"Write report\", \"Pay invoice\", \"Book venue\"]\n2",
   "hints": ["root.querySelectorAll(selector) searches inside root.", "Spread into an array and map to textContent.trim().", "const section = document.getElementById(sectionId); if (!section) return 0;"],
   "solution": """
    function textsOf(selector, root = document) {
      return [...root.querySelectorAll(selector)].map((el) => el.textContent.trim());
    }
    function countIn(sectionId, selector) {
      const section = document.getElementById(sectionId);
      if (!section) return 0;
      return section.querySelectorAll(selector).length;
    }
    console.log(textsOf(".task"));
    console.log(countIn("todo", ".task"));
   """,
   "tests": [{"name": "Prints texts and count", "kind": "output", "expect": ["[\"Write report\", \"Pay invoice\", \"Book venue\"]", "2"]}, {"name": "Scoped texts", "kind": "value", "expr": "textsOf(\".task\", document.getElementById(\"done\"))", "expect": ["Book venue"]}, {"name": "Missing section", "kind": "value", "expr": "countIn(\"archive\", \".task\")", "expect": 0}]}
 ],
 "prediction": {"code": "// HTML: <p class=\"x\">A</p><p class=\"x\">B</p>\nconsole.log(document.querySelector(\".x\").textContent);\nconsole.log(document.querySelectorAll(\".x\").length);\n", "question": "What is printed?", "options": ["A then 2", "B then 2", "AB then 1", "A then 1"], "answer": 0, "explanation": "querySelector returns the first match; querySelectorAll finds both."},
 "debugging": "debug-052",
 "scenario": {"title": "Updating every price", "text": "A sale banner applies a discount to every price on a product page. The script selects all price elements with one selector, reads each value and writes the new price back, so adding a product to the page needs no script change.", "code": "// document.querySelectorAll(\"[data-price]\").forEach((el) => {\n//   el.textContent = (Number(el.dataset.price) * 0.9).toFixed(2);\n// });\nconsole.log(\"One selector updates every price\");\n"},
 "quiz": [
  Q("q-052-1", "Concept", "What does querySelector return when nothing matches?", ["undefined", "null", "An empty NodeList", "It throws"], 1, ["It returns null.", "Correct.", "That is querySelectorAll.", "It does not throw."]),
  Q("q-052-2", "Concept", "Which selects the element with id=\"cart\"?", ["document.querySelector(\"cart\")", "document.getElementById(\"#cart\")", "document.querySelector(\"#cart\")", "document.querySelector(\".cart\")"], 2, ["That matches a <cart> tag.", "getElementById takes the bare id.", "Correct.", "That matches a class."]),
  Q("q-052-3", "Identify the bug", "Why does this throw TypeError: buttons.map is not a function?", ["NodeList has no map; spread it into an array first", "There are no buttons", "map needs two arguments", "querySelectorAll returns null"], 0, ["Correct: [...buttons].map(...).", "Then the list is just empty.", "Not the cause.", "It never returns null."], 'const buttons = document.querySelectorAll("button");\nbuttons.map((b) => b.textContent);'),
  Q("q-052-4", "Predict the output", "For two .card elements each with one .price inside, what is printed?", ["1", "2", "0", "An error"], 0, ["Correct: the search is limited to the first card.", "Only one card is searched.", "The first card has a price.", "Valid."], 'const first = document.querySelector(".card");\nconsole.log(first.querySelectorAll(".price").length);'),
  Q("q-052-5", "Concept", "Which selector matches buttons with a data-action attribute?", ["button.data-action", "button[data-action]", "button#data-action", "data-action button"], 1, ["That is a class.", "Correct.", "That is an id.", "That is a descendant selector."]),
  Q("q-052-6", "Compare two solutions", "Which is the more stable hook for a script to find a delete button?", ["button.red.small", "[data-action=\"delete\"]", "div > div > button:nth-child(3)", "button:last-child"], 1, ["Styling classes change.", "Correct: a purpose-named attribute.", "Breaks when layout changes.", "Breaks when buttons move."])
 ],
 "summary": ["getElementById takes a bare id; querySelector takes any CSS selector.", "querySelector returns the first match or null.", "querySelectorAll returns a NodeList of all matches.", "Search inside a container to keep queries local."],
 "relatedProject": "project-09", "next": "lesson-053",
 "prompts": PR("selecting DOM elements", "Explain getElementById, querySelector and querySelectorAll with id, class and attribute selectors.", "Give me six HTML snippets with selector code and ask what each prints, including null cases.", "My querySelector call returns null even though the element is on the page.", "Create three exercises that select and summarise elements on a product page.", "Review my selectors for fragility and missing-element handling.")
}
D52 = {"id": "debug-052", "slug": "only-first-price-discounted", "lesson": "lesson-052", "level": 3, "category": "Selection", "title": "The sale discount crashes the page", "env": "dom",
 "html": """
  <span class="price">10.00</span>
  <span class="price">20.00</span>
  <span class="price">40.00</span>
 """,
 "problem": "The sale script should take 10% off every price, but it stops with a TypeError and no price changes.",
 "reproduce": ["Press **Run Code**.", "Read the error message.", "Log what `prices` holds."],
 "expected": "9.00, 18.00, 36.00", "actual": "TypeError: prices.forEach is not a function",
 "broken": """
  const prices = document.querySelector(".price");
  prices.forEach((el) => {
    el.textContent = (Number(el.textContent) * 0.9).toFixed(2);
  });
  console.log([...document.querySelectorAll(".price")].map((el) => el.textContent).join(", "));
 """,
 "fixed": """
  const prices = document.querySelectorAll(".price");
  prices.forEach((el) => {
    el.textContent = (Number(el.textContent) * 0.9).toFixed(2);
  });
  console.log([...document.querySelectorAll(".price")].map((el) => el.textContent).join(", "));
 """,
 "hints": ["What does querySelector return: one element or a list?", "An element has no forEach method.", "Use querySelectorAll to get every price."],
 "tests": [{"name": "Prints the discounted prices", "kind": "output", "expect": ["9.00, 18.00, 36.00"]}, {"name": "Last price changed", "kind": "value", "expr": "document.querySelectorAll(\".price\")[2].textContent", "expect": "36.00"}],
 "rootCause": "querySelector returns only the first matching element, which has no forEach method; the code needed querySelectorAll.",
 "prevention": ["Name variables for what they hold: price (one) or prices (many).", "Use querySelectorAll whenever you mean every match.", "Log the selection before looping over it."]}

# ------------------------------------------------------------------ Lesson 53
L53 = {
 "number": 53,
 "openingQuestion": "A cart badge shows \"3\". After a click it should show \"4\". How does JavaScript change what the page says, and how do you avoid showing a visitor's input as code?",
 "objective": "Read and change element text with textContent, read input values, understand when innerHTML is appropriate, and avoid injecting untrusted HTML.",
 "prerequisites": ["lesson-052"], "estimatedMinutes": 40, "skills": ["dom", "dom-content"],
 "starter": {"code": "const title = document.querySelector(\"#title\");\ntitle.textContent = \"Welcome back, Ada\";\nconsole.log(title.textContent);\n", "note": "Assigning to textContent replaces an element's text, and the preview updates at once."},
 "beginner": [
  "`el.textContent` reads all the text inside an element. Assigning to it replaces the content with plain text.",
  "Form fields store what the user typed in `.value`, which is always a **string**, even for numbers.",
  "`el.innerHTML` reads or writes the HTML markup inside an element. Writing it makes the browser parse tags.",
  "Never put untrusted text (anything a user typed or a server returned) into innerHTML. Use textContent, which shows it as plain text."
 ],
 "professional": [
  "Writing untrusted strings with innerHTML enables cross-site scripting (XSS), for example through an `<img onerror>` attribute. textContent is safe by design.",
  "`innerText` is layout-aware: it skips hidden elements and applies CSS text transforms, and reading it forces a layout. Prefer textContent unless you need what is visible.",
  "Assigning innerHTML or textContent destroys the old child elements and any listeners attached to them.",
  "Convert input values explicitly with Number() and check the result with Number.isNaN before calculating."
 ],
 "definitions": [
  {"term": "textContent", "definition": "The text inside an element; assigning it replaces the content with plain text."},
  {"term": "innerHTML", "definition": "The HTML markup inside an element; assigning it parses the string as HTML."},
  {"term": "value", "definition": "The current text of a form field, always a string."},
  {"term": "XSS", "definition": "Cross-site scripting: running attacker-supplied code by inserting untrusted HTML into a page."}
 ],
 "visual": {"object": "object-039", "title": "DOM update visualizer", "caption": "Run updates on a live preview and compare what textContent and innerHTML do with the same string."},
 "examples": [
  DEX("text", "Change text", "textContent reads and replaces an element's text.", """
    <h1 id="title">Welcome</h1>
    <p id="count">0 items</p>
   """, """
    const title = document.querySelector("#title");
    const count = document.querySelector("#count");
    title.textContent = "Your cart";
    count.textContent = `${3} items`;
    console.log(title.textContent, "|", count.textContent);
   """, ["Your cart | 3 items"], ["Assigning to el.text or el.value on a heading, which does nothing visible."], "Make the count say 1 item (singular) when the number is 1.", ["textContent"], "changing text", "shopping cart", api="Node.textContent", preview="The heading reads Your cart and the paragraph reads 3 items."),
  DEX("safe-vs-html", "textContent versus innerHTML", "The same string becomes text or markup.", """
    <p id="a"></p>
    <p id="b"></p>
   """, """
    const name = "<b>Ada</b>";
    document.querySelector("#a").textContent = name;
    document.querySelector("#b").innerHTML = name;
    console.log(document.querySelector("#a").textContent);
    console.log(document.querySelector("#b").textContent);
    console.log(document.querySelector("#b").children.length);
   """, ["<b>Ada</b>", "Ada", "1"], ["Using innerHTML for a name a visitor typed."], "Try the name <img src=x alt=\"x\"> in both and compare.", ["innerHTML", "XSS"], "safe output", "profile page", difficulty="intermediate", api="Element.innerHTML"),
  DEX("input-value", "Read an input", "value is always a string; convert before calculating.", """
    <label>Quantity <input id="qty" value="3"></label>
   """, """
    const qty = document.querySelector("#qty");
    console.log(qty.value, typeof qty.value);
    console.log(qty.value + 2);
    console.log(Number(qty.value) + 2);
   """, ["3 string", "32", "5"], ["Adding to value directly and getting string concatenation."], "Set qty.value = \"10\" from code and log it.", ["value", "type conversion"], "form values", "order form"),
  DEX("visible-text", "textContent versus innerText", "innerText only includes text that is rendered.", """
    <p id="msg">Saved<span class="hidden"> (draft)</span></p>
   """, """
    const msg = document.querySelector("#msg");
    console.log(msg.textContent);
    console.log(msg.innerText);
   """, ["Saved (draft)", "Saved"], ["Expecting textContent to hide text that CSS hides."], "Remove the hidden class from the CSS and compare again.", ["innerText", "textContent"], "visible text", "editor", difficulty="advanced", css=".hidden { display: none; }"),
  DEX("summary", "Write a summary from data", "Build the text in JavaScript, then write it once.", """
    <p id="summary"></p>
   """, """
    const cart = [{ name: "Tea", qty: 2 }, { name: "Cake", qty: 1 }];
    const items = cart.reduce((n, line) => n + line.qty, 0);
    const text = `${items} items: ${cart.map((l) => l.name).join(", ")}`;
    document.querySelector("#summary").textContent = text;
    console.log(document.querySelector("#summary").textContent);
   """, ["3 items: Tea, Cake"], ["Writing to the page inside a loop many times instead of once."], "Add a third product and run again.", ["textContent", "reduce"], "rendering text", "cart summary", difficulty="intermediate")
 ],
 "exercises": [
  {"type": "A", "slug": "show-greeting", "title": "Show the greeting", "objective": "Use textContent to change a paragraph.", "env": "dom",
   "html": """
    <p id="greeting">Hello</p>
   """,
   "starter": """
    const greeting = document.querySelector("#greeting");
    greeting.value = "Hello, Ada";
    console.log(greeting.textContent);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Hello, Ada", "Hello", "undefined", "An error"], "answer": 1, "explanation": "A paragraph has no value; assigning it adds an unused property and the text is unchanged."},
   "instructions": ["Predict, then run.", "Make the paragraph show `Hello, Ada`.", "Press **Run Tests**."],
   "sampleInput": "one paragraph", "expectedOutput": "Hello, Ada",
   "hints": ["value is for form fields.", "Text inside an element is textContent.", "greeting.textContent = \"Hello, Ada\";"],
   "solution": """
    const greeting = document.querySelector("#greeting");
    greeting.textContent = "Hello, Ada";
    console.log(greeting.textContent);
   """,
   "tests": [{"name": "The page shows the greeting", "kind": "value", "expr": "document.querySelector(\"#greeting\").textContent", "expect": "Hello, Ada"}, {"name": "Prints it", "kind": "output", "expect": ["Hello, Ada"]}]},
  {"type": "B", "slug": "order-total", "title": "Order total", "objective": "Read inputs, convert them and write a result.", "env": "dom",
   "html": """
    <label>Price <input id="price" value="4.5"></label>
    <label>Quantity <input id="qty" value="3"></label>
    <p id="total"></p>
   """,
   "starter": """
    const price = document.querySelector("#price");
    const qty = document.querySelector("#qty");
    const total = document.querySelector("#total");
    // TODO: show "Total: $13.50" in #total
   """,
   "instructions": ["Convert both values to numbers, multiply them and show `Total: $13.50` in `#total` with two decimals.", "Press **Run Tests**."],
   "sampleInput": "price 4.5, quantity 3", "expectedOutput": "#total shows Total: $13.50",
   "hints": ["Number(price.value)", "Multiply, then toFixed(2).", "total.textContent = `Total: $${(Number(price.value) * Number(qty.value)).toFixed(2)}`;"],
   "solution": """
    const price = document.querySelector("#price");
    const qty = document.querySelector("#qty");
    const total = document.querySelector("#total");
    const amount = Number(price.value) * Number(qty.value);
    total.textContent = `Total: $${amount.toFixed(2)}`;
   """,
   "tests": [{"name": "#total shows the total", "kind": "value", "expr": "document.querySelector(\"#total\").textContent", "expect": "Total: $13.50"}, {"name": "Uses the inputs", "kind": "check", "code": "const p = document.querySelector(\"#price\"); return /\\.value/.test(__jspa.source) && !/13\\.5/.test(__jspa.source);", "expectText": "reads .value, no typed total"}]},
  {"type": "C", "slug": "safe-scoreboard", "title": "Safe scoreboard", "objective": "Write untrusted text safely.", "env": "dom",
   "html": """
    <ol id="board"></ol>
   """,
   "starter": """
    // Write renderScore(el, name, score)
   """,
   "instructions": ["`renderScore(el, name, score)` sets el's text to `\"NAME: SCORE pts\"` and returns el.", "The name may contain HTML typed by a visitor: it must appear as plain text and never create elements.", "Create two li elements inside `#board` with `document.createElement(\"li\")` and `append`, render `(\"Ada\", 90)` and `(\"<b>Eve</b>\", 75)`, and print each li's textContent.", "Press **Run Tests**."],
   "sampleInput": "two players", "expectedOutput": "Ada: 90 pts\n<b>Eve</b>: 75 pts",
   "hints": ["Use textContent, not innerHTML.", "Return the element so calls can be chained.", "const li = document.createElement(\"li\"); board.append(li); renderScore(li, name, score);"],
   "solution": """
    function renderScore(el, name, score) {
      el.textContent = `${name}: ${score} pts`;
      return el;
    }
    const board = document.querySelector("#board");
    for (const [name, score] of [["Ada", 90], ["<b>Eve</b>", 75]]) {
      const li = document.createElement("li");
      board.append(li);
      console.log(renderScore(li, name, score).textContent);
    }
   """,
   "tests": [{"name": "Prints both scores", "kind": "output", "expect": ["Ada: 90 pts", "<b>Eve</b>: 75 pts"]}, {"name": "No HTML was created", "kind": "value", "expr": "document.querySelectorAll(\"#board b\").length", "expect": 0}, {"name": "Two list items", "kind": "value", "expr": "document.querySelectorAll(\"#board li\").length", "expect": 2}]}
 ],
 "prediction": {"code": "// HTML: <input id=\"n\" value=\"7\">\nconst n = document.querySelector(\"#n\").value;\nconsole.log(n + 1, n * 2);\n", "question": "What is printed?", "options": ["8 14", "71 14", "71 77", "8 77"], "answer": 1, "explanation": "value is the string \"7\": + joins strings, but * converts to a number."},
 "debugging": "debug-053",
 "scenario": {"title": "Showing user-generated content", "text": "A comments widget shows names and messages typed by visitors. Every value is written with textContent, so a message containing HTML tags or script attributes appears as harmless text instead of running in other visitors' browsers.", "code": "// li.textContent = `${comment.author}: ${comment.message}`;\nconsole.log(\"Untrusted text goes into textContent\");\n"},
 "quiz": [
  Q("q-053-1", "Concept", "Which property safely writes text a visitor typed?", ["innerHTML", "textContent", "outerHTML", "insertAdjacentHTML"], 1, ["Parses HTML: unsafe for untrusted text.", "Correct.", "Parses HTML.", "Parses HTML."]),
  Q("q-053-2", "Predict the output", "With `<input id=\"q\" value=\"2\">`, what is printed?", ["22", "4", "\"2\"2", "NaN"], 0, ["Correct: value is a string.", "It concatenates.", "Values are printed without quotes.", "Concatenation gives 22."], 'console.log(document.querySelector("#q").value + 2);'),
  Q("q-053-3", "Predict the output", "What is printed?", ["1", "0", "<i>x</i>", "An error"], 0, ["Correct: innerHTML parsed an i element.", "An element was created.", "That is the markup, not the count.", "Valid."], 'const p = document.createElement("p");\np.innerHTML = "<i>x</i>";\nconsole.log(p.children.length);'),
  Q("q-053-4", "Identify the bug", "Why does the page still show the old total?", ["A paragraph has no value; use textContent", "The total is wrong", "innerHTML is required", "Numbers cannot be shown"], 0, ["Correct.", "The value is right; it is never shown.", "textContent is the right tool.", "They can."], 'document.querySelector("p#total").value = "Total: 10";'),
  Q("q-053-5", "Concept", "What happens to elements inside a div when you assign div.textContent = \"Hi\"?", ["They stay and Hi is added", "They are removed and replaced by the text", "Only text nodes change", "Nothing happens"], 1, ["textContent replaces everything.", "Correct.", "Elements are removed too.", "The content changes."]),
  Q("q-053-6", "Compare two solutions", "A server returns a product name. How should it be displayed?", ["el.innerHTML = name", "el.textContent = name", "document.write(name)", "eval(name)"], 1, ["Unsafe if the data is untrusted.", "Correct.", "Outdated and unsafe.", "Never."])
 ],
 "summary": ["textContent reads and writes plain text.", "Input value is always a string: convert it.", "innerHTML parses markup; never use it with untrusted text.", "innerText reflects only visible text."],
 "relatedProject": "project-09", "next": "lesson-054",
 "prompts": PR("changing page content safely", "Explain textContent, innerHTML and input value, including why innerHTML with user input is dangerous.", "Give me six snippets that read and write content and ask what each prints or shows.", "My page shows 32 instead of 5 when I add two input values.", "Create three exercises that read inputs and update text safely.", "Review my DOM output code for XSS risks and missing type conversion.")
}
D53 = {"id": "debug-053", "slug": "total-shows-23", "lesson": "lesson-053", "level": 3, "category": "Type conversion", "title": "The calculator shows 23 instead of 5", "env": "dom",
 "html": """
  <input id="a" value="2">
  <input id="b" value="3">
  <p id="sum"></p>
 """,
 "problem": "Adding 2 and 3 in the quick calculator shows 23.",
 "reproduce": ["Press **Run Code**.", "Log `typeof a.value`.", "Check what + does with two strings."],
 "expected": "Sum: 5", "actual": "Sum: 23",
 "broken": """
  const a = document.querySelector("#a");
  const b = document.querySelector("#b");
  const sum = document.querySelector("#sum");
  sum.textContent = "Sum: " + (a.value + b.value);
  console.log(sum.textContent);
 """,
 "fixed": """
  const a = document.querySelector("#a");
  const b = document.querySelector("#b");
  const sum = document.querySelector("#sum");
  sum.textContent = "Sum: " + (Number(a.value) + Number(b.value));
  console.log(sum.textContent);
 """,
 "hints": ["What type is an input's value?", "\"2\" + \"3\" joins strings.", "Convert each value with Number() before adding."],
 "tests": [{"name": "Shows Sum: 5", "kind": "value", "expr": "document.querySelector(\"#sum\").textContent", "expect": "Sum: 5"}],
 "rootCause": "Input values are strings, so + concatenated \"2\" and \"3\" instead of adding numbers.",
 "prevention": ["Convert input values with Number() as soon as you read them.", "Check Number.isNaN for invalid input.", "Use input type=\"number\" and valueAsNumber where appropriate."]}

# ------------------------------------------------------------------ Lesson 54
L54 = {
 "number": 54,
 "openingQuestion": "A to-do app starts empty and grows as you add tasks. Where do those new list items come from?",
 "objective": "Create elements with createElement, insert them with append, prepend, before and after, remove them, re-render lists from data, and clone templates.",
 "prerequisites": ["lesson-053", "lesson-032"], "estimatedMinutes": 45, "skills": ["dom", "dom-creation"],
 "starter": {"code": "const list = document.querySelector(\"#list\");\nconst li = document.createElement(\"li\");\nli.textContent = \"Walk the dog\";\nlist.append(li);\nconsole.log(list.children.length);\n", "note": "createElement makes a new element in memory; append puts it on the page."},
 "beginner": [
  "`document.createElement(\"li\")` creates a new element that is not on the page yet.",
  "Set its content with textContent, then place it with `parent.append(el)` (at the end) or `parent.prepend(el)` (at the start).",
  "`el.before(other)` and `el.after(other)` insert next to an existing element; `el.remove()` takes an element off the page.",
  "To show a list from an array, create one element per item. `parent.replaceChildren(...elements)` swaps the old content for the new in one step."
 ],
 "professional": [
  "Re-rendering from data (clear, then build from the array) keeps the page in sync with the data and avoids duplicates.",
  "A node can only be in one place: appending an element that is already on the page moves it.",
  "`<template>` holds inert markup you can `cloneNode(true)` and fill in, which keeps HTML structure out of JavaScript strings.",
  "Each DOM insertion can trigger layout work. Build many elements first and insert them together (replaceChildren or a DocumentFragment)."
 ],
 "definitions": [
  {"term": "createElement", "definition": "Creates a new element node that is not yet in the page."},
  {"term": "append / prepend", "definition": "Insert nodes or text at the end or start of an element."},
  {"term": "remove", "definition": "Takes an element out of the DOM."},
  {"term": "replaceChildren", "definition": "Replaces all of an element's children with the given nodes."},
  {"term": "template element", "definition": "An HTML element whose content is inert until cloned with JavaScript."}
 ],
 "visual": {"object": "object-038", "title": "Element creation laboratory", "caption": "Create, insert, move and remove elements in a live preview and watch the list change."},
 "examples": [
  DEX("append", "Create and append", "A new element appears only after it is inserted.", """
    <ul id="list"><li>Buy milk</li><li>Call Sam</li></ul>
   """, """
    const list = document.querySelector("#list");
    const li = document.createElement("li");
    li.textContent = "Book dentist";
    console.log(list.children.length);
    list.append(li);
    console.log(list.children.length, list.lastElementChild.textContent);
   """, ["2", "3 Book dentist"], ["Creating the element and forgetting to append it."], "Use prepend instead and check firstElementChild.", ["createElement", "append"], "adding elements", "to-do list", api="Element.append", preview="The list shows three items, ending with Book dentist."),
  DEX("render-array", "Render a list from data", "One element per array item, inserted in one step.", """
    <ul id="products"></ul>
   """, """
    const products = ["Tea", "Cake", "Juice"];
    const list = document.querySelector("#products");
    const items = products.map((name) => {
      const li = document.createElement("li");
      li.textContent = name;
      return li;
    });
    list.replaceChildren(...items);
    console.log([...list.children].map((li) => li.textContent).join(", "));
   """, ["Tea, Cake, Juice"], ["Building an HTML string with user data and assigning innerHTML."], "Add a price to each product and show it in the text.", ["replaceChildren", "map"], "rendering lists", "product list"),
  DEX("remove", "Remove elements", "remove() takes an element off the page.", """
    <ul id="tasks">
      <li class="done">Pay rent</li>
      <li>Write report</li>
      <li class="done">Buy stamps</li>
    </ul>
   """, """
    document.querySelectorAll("#tasks .done").forEach((li) => li.remove());
    const left = document.querySelectorAll("#tasks li");
    console.log(left.length, left[0].textContent);
   """, ["1 Write report"], ["Removing items while looping over a live children collection and skipping some."], "Remove the remaining task too and check the length.", ["remove"], "removing elements", "task list", difficulty="intermediate"),
  DEX("positions", "Insert in the right place", "before, after and prepend control the position.", """
    <ol id="steps"><li id="b">Mix</li></ol>
   """, """
    const mix = document.querySelector("#b");
    const make = (text) => Object.assign(document.createElement("li"), { textContent: text });
    mix.before(make("Measure"));
    mix.after(make("Bake"));
    document.querySelector("#steps").prepend(make("Preheat"));
    console.log([...document.querySelectorAll("#steps li")].map((li) => li.textContent).join(" > "));
   """, ["Preheat > Measure > Mix > Bake"], ["Appending everything and then trying to sort the elements."], "Move Bake to the start by prepending the existing element.", ["before", "after", "prepend"], "insert positions", "recipe steps", difficulty="intermediate"),
  DEX("template", "Clone a template", "A template keeps markup in HTML; JavaScript clones and fills it.", """
    <template id="card-tpl">
      <article class="card"><h3></h3><p class="price"></p></article>
    </template>
    <div id="cards"></div>
   """, """
    const tpl = document.querySelector("#card-tpl");
    const cards = document.querySelector("#cards");
    for (const p of [{ name: "Mug", price: 8 }, { name: "Lamp", price: 30 }]) {
      const card = tpl.content.cloneNode(true);
      card.querySelector("h3").textContent = p.name;
      card.querySelector(".price").textContent = `$${p.price}`;
      cards.append(card);
    }
    console.log(cards.children.length, cards.querySelector("h3").textContent);
   """, ["2 Mug", ], ["Appending tpl itself instead of a clone of tpl.content."], "Add a third product.", ["template", "cloneNode"], "templates", "product cards", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "add-the-item", "title": "Add the missing item", "objective": "Insert a created element into the page.", "env": "dom",
   "html": """
    <ul id="list"><li>Milk</li><li>Bread</li></ul>
   """,
   "starter": """
    const list = document.querySelector("#list");
    const li = document.createElement("li");
    li.textContent = "Eggs";
    console.log(list.children.length);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["3", "2", "1", "An error"], "answer": 1, "explanation": "The new li is created but never inserted into the list."},
   "instructions": ["Predict, then run.", "Put the new item at the end of the list so it prints `3`.", "Press **Run Tests**."],
   "sampleInput": "two items", "expectedOutput": "3",
   "hints": ["Creating an element does not place it.", "Which method adds at the end?", "list.append(li);"],
   "solution": """
    const list = document.querySelector("#list");
    const li = document.createElement("li");
    li.textContent = "Eggs";
    list.append(li);
    console.log(list.children.length);
   """,
   "tests": [{"name": "Prints 3", "kind": "output", "expect": ["3"]}, {"name": "Eggs is last", "kind": "value", "expr": "document.querySelector(\"#list\").lastElementChild.textContent", "expect": "Eggs"}]},
  {"type": "B", "slug": "render-names", "title": "Render the team", "objective": "Create one element per array item.", "env": "dom",
   "html": """
    <ul id="team"></ul>
   """,
   "starter": """
    const names = ["Ada", "Grace", "Linus"];
    const team = document.querySelector("#team");
    // TODO: add one li per name with createElement and textContent
   """,
   "instructions": ["Add an `li` for each name, in order, using createElement and textContent (not innerHTML).", "Press **Run Tests**."],
   "sampleInput": "three names", "expectedOutput": "#team has Ada, Grace, Linus",
   "hints": ["Loop over names.", "Create, set textContent, append.", "for (const n of names) { const li = document.createElement(\"li\"); li.textContent = n; team.append(li); }"],
   "solution": """
    const names = ["Ada", "Grace", "Linus"];
    const team = document.querySelector("#team");
    for (const name of names) {
      const li = document.createElement("li");
      li.textContent = name;
      team.append(li);
    }
   """,
   "tests": [{"name": "Three items in order", "kind": "value", "expr": "[...document.querySelectorAll(\"#team li\")].map((li) => li.textContent)", "expect": ["Ada", "Grace", "Linus"]}, {"name": "No innerHTML", "kind": "check", "code": r"return /createElement\(/.test(__jspa.source) && !/innerHTML/.test(__jspa.source)", "expectText": "createElement and no innerHTML"}]},
  {"type": "C", "slug": "render-todos", "title": "Re-render the to-do list", "objective": "Render from data so repeated renders never duplicate items.", "env": "dom",
   "html": """
    <ul id="todos"></ul>
   """,
   "starter": """
    // Write renderTodos(list, todos)
   """,
   "instructions": ["`renderTodos(list, todos)` shows one `li` per todo (`{ text, done }`). Done items have the text `\"✓ TEXT\"` and the class `done`.", "Calling it again must replace the old items, not add more. Return the number of items shown.", "Render `[{ text: \"Pay rent\", done: true }, { text: \"Call Sam\", done: false }]` twice, then print `document.querySelectorAll(\"#todos li\").length`.", "Press **Run Tests**."],
   "sampleInput": "two todos, rendered twice", "expectedOutput": "2",
   "hints": ["Build an array of li elements with map.", "list.replaceChildren(...items) clears and inserts in one step.", "if (t.done) li.classList.add(\"done\");"],
   "solution": """
    function renderTodos(list, todos) {
      const items = todos.map((t) => {
        const li = document.createElement("li");
        li.textContent = t.done ? `✓ ${t.text}` : t.text;
        if (t.done) li.classList.add("done");
        return li;
      });
      list.replaceChildren(...items);
      return items.length;
    }
    const list = document.querySelector("#todos");
    const todos = [{ text: "Pay rent", done: true }, { text: "Call Sam", done: false }];
    renderTodos(list, todos);
    renderTodos(list, todos);
    console.log(document.querySelectorAll("#todos li").length);
   """,
   "tests": [{"name": "Prints 2", "kind": "output", "expect": ["2"]}, {"name": "Done item text and class", "kind": "value", "expr": "[document.querySelector(\"#todos li\").textContent, document.querySelector(\"#todos li\").className]", "expect": ["✓ Pay rent", "done"]}, {"name": "Empty list clears", "kind": "value", "expr": "renderTodos(document.querySelector(\"#todos\"), []) + document.querySelectorAll(\"#todos li\").length", "expect": 0}]}
 ],
 "prediction": {"code": "// HTML: <div id=\"a\"><p id=\"p\">x</p></div><div id=\"b\"></div>\nconst p = document.querySelector(\"#p\");\ndocument.querySelector(\"#b\").append(p);\nconsole.log(document.querySelector(\"#a\").children.length, document.querySelector(\"#b\").children.length);\n", "question": "What is printed?", "options": ["1 1", "0 1", "1 0", "2 1"], "answer": 1, "explanation": "An element can only be in one place: appending it to #b moves it out of #a."},
 "debugging": "debug-054",
 "scenario": {"title": "Rendering from data", "text": "A notes app keeps its notes in an array. Whenever a note is added or deleted, a render function rebuilds the list from the array with replaceChildren, so the page always matches the data.", "code": "// function render() {\n//   list.replaceChildren(...notes.map(noteElement));\n// }\nconsole.log(\"Data changes, then render() rebuilds the list\");\n"},
 "quiz": [
  Q("q-054-1", "Concept", "Where is an element right after document.createElement(\"li\")?", ["At the end of the body", "Nowhere on the page yet", "Inside the first ul", "In the head"], 1, ["It is not inserted automatically.", "Correct: insert it with append or similar.", "Not inserted.", "Not inserted."]),
  Q("q-054-2", "Predict the output", "With `<ul id=\"u\"><li>A</li></ul>`, what is printed?", ["A", "B", "AB", "An error"], 1, ["prepend puts B first.", "Correct.", "Only the first child's text.", "Valid."], 'const li = document.createElement("li");\nli.textContent = "B";\ndocument.querySelector("#u").prepend(li);\nconsole.log(document.querySelector("#u").firstElementChild.textContent);'),
  Q("q-054-3", "Identify the bug", "Why does the list grow by three items every time render() runs?", ["It appends without clearing the old items", "map returns too many items", "createElement duplicates", "append copies elements"], 0, ["Correct: use replaceChildren.", "map returns three.", "It creates one.", "It inserts the given nodes."], 'function render() {\n  for (const n of ["A", "B", "C"]) list.append(Object.assign(document.createElement("li"), { textContent: n }));\n}'),
  Q("q-054-4", "Concept", "What does el.remove() do?", ["Deletes the variable", "Takes the element out of the DOM", "Clears its text only", "Hides it with CSS"], 1, ["The variable still exists.", "Correct.", "It removes the element.", "It removes it from the tree."]),
  Q("q-054-5", "Concept", "Why clone tpl.content instead of appending it?", ["Templates cannot be cloned", "So the template can be reused for every item", "To make it faster only", "content is read-only text"], 1, ["They can.", "Correct.", "Reuse is the main reason.", "It is a fragment of nodes."]),
  Q("q-054-6", "Compare two solutions", "Showing a list of user comments: which is safer?", ["list.innerHTML += `<li>${c}</li>` for each comment", "Create li elements and set textContent", "document.write each comment", "Use eval to build HTML"], 1, ["Unsafe with user text and re-parses the list each time.", "Correct.", "Outdated.", "Never."])
 ],
 "summary": ["createElement makes an element; append, prepend, before and after insert it.", "remove() takes an element out of the page.", "Render lists from data with replaceChildren to avoid duplicates.", "Templates keep reusable markup in HTML."],
 "relatedProject": "project-09", "next": "lesson-055",
 "prompts": PR("creating and removing DOM elements", "Explain createElement, append, remove and replaceChildren with a to-do list.", "Give me six snippets that insert, move and remove elements and ask what the page shows.", "My list shows every item twice after I add a new one.", "Create three exercises that render lists from arrays.", "Review my rendering code for duplicates, innerHTML with user data and unnecessary DOM writes.")
}
D54 = {"id": "debug-054", "slug": "list-duplicates-on-render", "lesson": "lesson-054", "level": 3, "category": "Rendering", "title": "Tasks appear twice after adding one", "env": "dom",
 "html": """
  <ul id="tasks"></ul>
 """,
 "problem": "After adding \"Call Sam\", the list shows five items: the first two tasks appear twice.",
 "reproduce": ["Press **Run Code**.", "Count the items in the preview.", "Follow what render() does on its second call."],
 "expected": "Items shown: 3", "actual": "Items shown: 5",
 "broken": """
  const tasks = ["Pay rent", "Buy milk"];
  const list = document.querySelector("#tasks");
  function render() {
    for (const t of tasks) {
      const li = document.createElement("li");
      li.textContent = t;
      list.append(li);
    }
  }
  render();
  tasks.push("Call Sam");
  render();
  console.log("Items shown: " + list.children.length);
 """,
 "fixed": """
  const tasks = ["Pay rent", "Buy milk"];
  const list = document.querySelector("#tasks");
  function render() {
    const items = tasks.map((t) => {
      const li = document.createElement("li");
      li.textContent = t;
      return li;
    });
    list.replaceChildren(...items);
  }
  render();
  tasks.push("Call Sam");
  render();
  console.log("Items shown: " + list.children.length);
 """,
 "hints": ["What is already in the list when render() runs the second time?", "render() adds items but never removes the old ones.", "Rebuild the list with replaceChildren (or clear it first)."],
 "tests": [{"name": "Prints Items shown: 3", "kind": "output", "expect": ["Items shown: 3"]}, {"name": "No duplicates", "kind": "value", "expr": "[...document.querySelectorAll(\"#tasks li\")].map((li) => li.textContent)", "expect": ["Pay rent", "Buy milk", "Call Sam"]}],
 "rootCause": "render() appended every task on each call without removing the items from the previous render.",
 "prevention": ["Make render functions replace the whole list from the data.", "Call render twice in a test to catch duplication.", "Keep the data, not the DOM, as the source of truth."]}

# ------------------------------------------------------------------ Lesson 55
L55 = {
 "number": 55,
 "openingQuestion": "A tab looks selected, a button looks disabled, a row is highlighted. How does JavaScript change how elements look and behave without rewriting the CSS?",
 "objective": "Add, remove and toggle classes, read and set attributes and data-* values, set inline styles sparingly, and keep ARIA attributes in sync with the visual state.",
 "prerequisites": ["lesson-054"], "estimatedMinutes": 40, "skills": ["dom", "attributes-classes"],
 "starter": {"code": "const tab = document.querySelector(\"#tab-2\");\ntab.classList.add(\"active\");\ntab.setAttribute(\"aria-selected\", \"true\");\nconsole.log(tab.className, tab.getAttribute(\"aria-selected\"));\n", "html": "<div role=\"tablist\">\n  <button id=\"tab-1\" class=\"tab\" role=\"tab\" aria-selected=\"false\">Overview</button>\n  <button id=\"tab-2\" class=\"tab\" role=\"tab\" aria-selected=\"false\">Details</button>\n</div>\n", "note": "Classes carry the styling; attributes describe state for the browser and assistive technology."},
 "beginner": [
  "`el.classList.add(\"active\")`, `.remove(...)`, `.toggle(...)` and `.contains(...)` manage CSS classes. Let CSS decide what a class looks like.",
  "`el.getAttribute(\"href\")` and `el.setAttribute(\"href\", \"/shop\")` read and write HTML attributes; `removeAttribute` deletes one.",
  "`data-*` attributes store small values on elements: `data-id=\"7\"` is read with `el.dataset.id` (always a string).",
  "`el.style.color = \"red\"` sets an inline style. Use it for values computed in JavaScript (positions, sizes); prefer classes for everything else."
 ],
 "professional": [
  "Boolean attributes such as disabled, hidden and checked are on when present, whatever their value: `setAttribute(\"disabled\", \"false\")` still disables. Use the property (`btn.disabled = false`) or removeAttribute.",
  "Keep ARIA state in sync with visuals: `aria-selected`, `aria-expanded` and `aria-pressed` tell screen readers what the classes show.",
  "`getComputedStyle(el)` returns the final styles after CSS is applied; `el.style` shows only inline styles.",
  "dataset converts names: `data-product-id` becomes `dataset.productId`."
 ],
 "definitions": [
  {"term": "classList", "definition": "An element's list of CSS classes with add, remove, toggle and contains."},
  {"term": "Attribute", "definition": "A name-value pair written on an HTML tag, such as href or alt."},
  {"term": "dataset", "definition": "Access to an element's data-* attributes as properties."},
  {"term": "Boolean attribute", "definition": "An attribute such as disabled or hidden that is on whenever it is present."},
  {"term": "ARIA attribute", "definition": "An aria-* attribute that communicates role and state to assistive technology."}
 ],
 "visual": {"object": "object-039", "title": "DOM update visualizer", "caption": "Toggle classes, attributes and styles on a live preview and see the element's markup change."},
 "examples": [
  DEX("classlist", "Classes", "classList adds, removes, toggles and checks classes.", """
    <button id="fav" class="btn">Favourite</button>
   """, """
    const fav = document.querySelector("#fav");
    fav.classList.add("active");
    console.log(fav.className);
    fav.classList.toggle("active");
    console.log(fav.classList.contains("active"), fav.className);
   """, ["btn active", "false btn"], ["Assigning className = \"active\" and losing the btn class."], "Toggle twice and predict the result.", ["classList"], "classes", "favourites", api="Element.classList", css=".active { background: gold; }"),
  DEX("attributes", "Attributes", "getAttribute and setAttribute work with any attribute.", """
    <a id="link" href="/home">Home</a>
    <img id="logo" src="logo.png" alt="">
   """, """
    const link = document.querySelector("#link");
    console.log(link.getAttribute("href"));
    link.setAttribute("href", "/shop");
    link.textContent = "Shop";
    const logo = document.querySelector("#logo");
    logo.setAttribute("alt", "Shop logo");
    console.log(link.getAttribute("href"), logo.alt);
   """, ["/home", "/shop Shop logo"], ["Reading link.href and getting the full absolute URL instead of the attribute text."], "Remove the alt attribute and log hasAttribute(\"alt\").", ["attributes"], "attributes", "site header"),
  DEX("dataset", "data-* attributes", "dataset reads data-* attributes as strings.", """
    <li id="tea" data-id="7" data-unit-price="4.5">Tea</li>
   """, """
    const tea = document.querySelector("#tea");
    console.log(tea.dataset.id, typeof tea.dataset.id);
    console.log(Number(tea.dataset.unitPrice) * 2);
    tea.dataset.selected = "yes";
    console.log(tea.getAttribute("data-selected"));
   """, ["7 string", "9", "yes"], ["Forgetting that dataset values are strings."], "Add data-stock=\"0\" and print Sold out when it is 0.", ["dataset"], "data attributes", "product list", difficulty="intermediate"),
  DEX("computed", "Inline style and computed style", "style sets inline values; getComputedStyle reads the final result.", """
    <p id="msg" class="hidden">Saved!</p>
   """, """
    const msg = document.querySelector("#msg");
    console.log(getComputedStyle(msg).display);
    msg.classList.remove("hidden");
    msg.style.color = "green";
    console.log(getComputedStyle(msg).display, msg.style.color);
   """, ["none", "block green"], ["Reading el.style.display and getting an empty string because the value comes from a stylesheet."], "Set msg.style.display = \"none\" and compare.", ["style", "getComputedStyle"], "styles", "notifications", difficulty="intermediate", css=".hidden { display: none; }"),
  DEX("aria", "Keep ARIA in sync", "The same click updates the class, aria-expanded and hidden.", """
    <button id="toggle" aria-expanded="false" aria-controls="faq">Show answer</button>
    <p id="faq" hidden>Delivery takes 2 days.</p>
   """, """
    const btn = document.querySelector("#toggle");
    const panel = document.querySelector("#faq");
    function setOpen(open) {
      btn.setAttribute("aria-expanded", String(open));
      panel.hidden = !open;
      btn.textContent = open ? "Hide answer" : "Show answer";
    }
    setOpen(true);
    console.log(btn.getAttribute("aria-expanded"), panel.hidden, btn.textContent);
   """, ["true false Hide answer"], ["Changing only the visual style so screen readers never hear the new state."], "Call setOpen(false) and log the same values.", ["ARIA", "hidden"], "accessible state", "FAQ", difficulty="advanced")
 ],
 "exercises": [
  {"type": "A", "slug": "fix-class-name", "title": "Fix the class name", "objective": "Pass class names without the dot.", "env": "dom",
   "html": """
    <li id="row">Order 1042</li>
   """,
   "starter": """
    const row = document.querySelector("#row");
    row.classList.add(".highlight");
    console.log(row.classList.contains("highlight"));
   """,
   "prediction": {"question": "What does the starter print?", "options": ["true", "false", "An error", "undefined"], "answer": 1, "explanation": "The class added is literally \".highlight\", which is not the same as \"highlight\"."},
   "instructions": ["Predict, then run.", "Add the class `highlight` so it prints `true`.", "Press **Run Tests**."],
   "sampleInput": "one row", "expectedOutput": "true",
   "hints": ["The dot belongs in CSS selectors, not class names.", "classList methods take bare names.", "row.classList.add(\"highlight\");"],
   "solution": """
    const row = document.querySelector("#row");
    row.classList.add("highlight");
    console.log(row.classList.contains("highlight"));
   """,
   "tests": [{"name": "Prints true", "kind": "output", "expect": ["true"]}, {"name": "Class is exactly highlight", "kind": "value", "expr": "document.querySelector(\"#row\").className", "expect": "highlight"}]},
  {"type": "B", "slug": "flag-expensive", "title": "Flag expensive items", "objective": "Read dataset values and set classes.", "env": "dom",
   "html": """
    <ul>
      <li data-price="4">Tea</li>
      <li data-price="18">Teapot</li>
      <li data-price="35">Tea set</li>
      <li data-price="9">Biscuits</li>
    </ul>
   """,
   "starter": """
    // TODO: add the class "expensive" to every li whose data-price is above 10
   """,
   "instructions": ["Give every `li` with a price above 10 the class `expensive`.", "Read the price from `dataset` and convert it to a number.", "Press **Run Tests**."],
   "sampleInput": "four items", "expectedOutput": "Teapot and Tea set have the class expensive",
   "hints": ["querySelectorAll(\"li[data-price]\")", "Number(li.dataset.price) > 10", "li.classList.add(\"expensive\")"],
   "solution": """
    document.querySelectorAll("li[data-price]").forEach((li) => {
      if (Number(li.dataset.price) > 10) li.classList.add("expensive");
    });
   """,
   "tests": [{"name": "Right items flagged", "kind": "value", "expr": "[...document.querySelectorAll(\".expensive\")].map((li) => li.textContent)", "expect": ["Teapot", "Tea set"]}, {"name": "Uses dataset", "kind": "check", "code": r"return /dataset\.price/.test(__jspa.source)", "expectText": "dataset.price"}]},
  {"type": "C", "slug": "tab-switcher", "title": "Tab switcher", "objective": "Keep classes, ARIA and hidden panels in sync.", "env": "dom",
   "html": """
    <div role="tablist">
      <button role="tab" class="tab active" aria-selected="true">Details</button>
      <button role="tab" class="tab" aria-selected="false">Reviews</button>
      <button role="tab" class="tab" aria-selected="false">Delivery</button>
    </div>
    <section class="panel">Details text</section>
    <section class="panel" hidden>Reviews text</section>
    <section class="panel" hidden>Delivery text</section>
   """,
   "starter": """
    // Write setTab(index)
   """,
   "instructions": ["`setTab(index)` makes tab `index` the only one with class `active` and `aria-selected=\"true\"` (the others get `\"false\"`), and shows only the panel at the same index (the others get the hidden attribute).", "Call `setTab(2)` and print the text of the visible panel.", "Press **Run Tests**."],
   "sampleInput": "three tabs", "expectedOutput": "Delivery text",
   "hints": ["Loop over the tabs with forEach((tab, i) => ...).", "classList.toggle(\"active\", i === index) sets or removes based on a condition.", "panel.hidden = i !== index"],
   "solution": """
    function setTab(index) {
      document.querySelectorAll(".tab").forEach((tab, i) => {
        tab.classList.toggle("active", i === index);
        tab.setAttribute("aria-selected", String(i === index));
      });
      document.querySelectorAll(".panel").forEach((panel, i) => {
        panel.hidden = i !== index;
      });
    }
    setTab(2);
    console.log(document.querySelector(".panel:not([hidden])").textContent);
   """,
   "tests": [{"name": "Prints the visible panel", "kind": "output", "expect": ["Delivery text"]}, {"name": "ARIA in sync", "kind": "value", "expr": "[...document.querySelectorAll(\".tab\")].map((t) => t.getAttribute(\"aria-selected\"))", "expect": ["false", "false", "true"]}, {"name": "Switch back to the first tab", "kind": "value", "expr": "(setTab(0), [document.querySelectorAll(\".tab.active\").length, document.querySelectorAll(\".panel[hidden]\").length])", "expect": [1, 2]}]}
 ],
 "prediction": {"code": "// HTML: <button id=\"b\">Save</button>\nconst b = document.querySelector(\"#b\");\nb.setAttribute(\"disabled\", \"false\");\nconsole.log(b.disabled);\n", "question": "What is printed?", "options": ["false", "true", "\"false\"", "undefined"], "answer": 1, "explanation": "disabled is a boolean attribute: any value, even \"false\", turns it on."},
 "debugging": "debug-055",
 "scenario": {"title": "Visual state from classes", "text": "A design system defines .is-selected, .is-loading and .has-error in CSS. Scripts only add and remove these classes (plus the matching ARIA attributes), so designers can restyle states without touching JavaScript.", "code": "// button.classList.add(\"is-loading\");\n// button.setAttribute(\"aria-busy\", \"true\");\nconsole.log(\"Scripts switch classes; CSS decides the look\");\n"},
 "quiz": [
  Q("q-055-1", "Predict the output", "With `<p id=\"p\" class=\"a\">`, what is printed?", ["a b", "b", "a", ".a .b"], 0, ["Correct.", "add keeps existing classes.", "b was added.", "No dots in class names."], 'const p = document.querySelector("#p");\np.classList.add("b");\nconsole.log(p.className);'),
  Q("q-055-2", "Concept", "How do you read data-user-id=\"42\"?", ["el.dataset.userId", "el.dataset[\"user-id\"]", "el.data.userId", "el.userId"], 0, ["Correct: dashes become camelCase.", "dataset uses camelCase names.", "No data property.", "Not a property."]),
  Q("q-055-3", "Identify the bug", "Why is the button still disabled?", ["setAttribute(\"disabled\", false) still sets the boolean attribute", "The button is hidden", "false must be a string", "disabled cannot be changed"], 0, ["Correct: use btn.disabled = false or removeAttribute.", "Not related.", "Any value enables the attribute.", "It can."], 'btn.setAttribute("disabled", false);'),
  Q("q-055-4", "Predict the output", "What is printed?", ["true", "false", "undefined", "An error"], 1, ["toggle twice returns to the start.", "Correct.", "contains returns a boolean.", "Valid."], 'const d = document.createElement("div");\nd.classList.toggle("x");\nd.classList.toggle("x");\nconsole.log(d.classList.contains("x"));'),
  Q("q-055-5", "Concept", "Why update aria-expanded when a panel opens?", ["It changes the colour", "Screen readers announce the new state", "It is required for clicks to work", "It makes the panel faster"], 1, ["It does not style anything.", "Correct.", "Clicks work without it.", "Not related."]),
  Q("q-055-6", "Compare two solutions", "To show an error state on a field, which is easier to maintain?", ["el.style.border = \"2px solid red\"; el.style.background = \"#fee\";", "el.classList.add(\"has-error\") with the styles in CSS", "el.setAttribute(\"style\", \"...\") with every property", "Replace the element with a new red one"], 1, ["Styles are scattered in JavaScript.", "Correct.", "Overwrites other inline styles.", "Loses state and listeners."])
 ],
 "summary": ["classList manages classes; CSS decides the look.", "getAttribute/setAttribute work with any attribute; dataset reads data-*.", "Boolean attributes are on whenever present.", "Keep ARIA state in sync with visual state."],
 "relatedProject": "project-09", "next": "lesson-056",
 "prompts": PR("classes, attributes and styles", "Explain classList, attributes, dataset and inline styles, and when to use each.", "Give me six snippets that change classes and attributes and ask what each prints.", "My button stays disabled even though I set disabled to false.", "Create three exercises that switch visual state with classes and ARIA.", "Review my DOM code for inline styles that should be classes and missing ARIA updates.")
}
D55 = {"id": "debug-055", "slug": "button-stays-disabled", "lesson": "lesson-055", "level": 3, "category": "Boolean attributes", "title": "The Save button never re-enables", "env": "dom",
 "html": """
  <button id="save" disabled>Save</button>
 """,
 "problem": "After the form becomes valid, the Save button should be enabled, but it stays greyed out.",
 "reproduce": ["Press **Run Code**.", "Log `save.disabled` and `save.getAttribute(\"disabled\")`.", "Read how boolean attributes work."],
 "expected": "Disabled: false", "actual": "Disabled: true",
 "broken": """
  const save = document.querySelector("#save");
  function setValid(valid) {
    save.setAttribute("disabled", !valid);
  }
  setValid(true);
  console.log("Disabled: " + save.disabled);
 """,
 "fixed": """
  const save = document.querySelector("#save");
  function setValid(valid) {
    save.disabled = !valid;
  }
  setValid(true);
  console.log("Disabled: " + save.disabled);
 """,
 "hints": ["What does getAttribute(\"disabled\") return after the call?", "disabled is a boolean attribute: present means on, whatever its value.", "Set the disabled property, or remove the attribute."],
 "tests": [{"name": "Prints Disabled: false", "kind": "output", "expect": ["Disabled: false"]}, {"name": "Can disable again", "kind": "value", "expr": "(setValid(false), save.disabled)", "expect": True}],
 "rootCause": "setAttribute(\"disabled\", false) stores the string \"false\", and any value of a boolean attribute keeps it on.",
 "prevention": ["Use the disabled, hidden and checked properties with true/false.", "Or call removeAttribute to turn a boolean attribute off.", "Test both directions: enable and disable."]}

if __name__ == "__main__":
    for L in (L51, L52, L53, L54, L55): write_lesson(L)
    for D in (D51, D52, D53, D54, D55): write_debug(D)
    print("module 11 written")
