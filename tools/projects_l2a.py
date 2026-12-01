"""Level 2 projects 11–15. Learners write the data-processing logic (arrays, objects, array methods,
modern syntax); the page wiring (app.js) and fictional data are provided. Built with project_kit."""
from project_kit import sec, prompts

SCOPE = "Level 2 covers arrays, objects, array methods, modern syntax and scope, so you write the logic file. The data file is fictional sample data and the page code (app.js) is provided; you will write page code yourself in Level 3."
WIRING = "connects the page to the logic file. Provided complete: you will write code like this in Level 3."

# ---------------------------------------------------------------- Project 11
P11 = dict(
 number=11, level=2, appTitle="Contact Management System", logicFile="contacts.js", dataFile="data.js",
 data='''
// data.js · fictional contacts for practice. Provided.
const CONTACTS = [
  { id: 1, name: "Amara Okafor", email: "amara@northwind.example", phone: "555-0101", company: "Northwind" },
  { id: 2, name: "Ben Liu", email: "ben.liu@contoso.example", phone: "555-0102", company: "Contoso" },
  { id: 3, name: "Carla Diaz", email: "carla@northwind.example", phone: "", company: "Northwind" },
  { id: 4, name: "Dev Patel", email: "dev@fabrikam.example", phone: "555-0104", company: "Fabrikam" },
  { id: 5, name: "Elena Rossi", email: "elena@contoso.example", phone: "555-0105", company: "Contoso" },
];
''',
 logicIntro="contact logic. Pure functions that never change their inputs, so they can be tested.", appIntro=WIRING,
 summary="Add, search, sort, group and validate contacts with array methods, without ever changing the original data.",
 problem="A small team keeps its contacts in a spreadsheet and loses track of duplicates and typos. They want a contact list they can search, sort by any column, group by company and add to, with checks that stop a contact without a valid email or with an email that is already used.",
 scope=SCOPE,
 requirements=["Add a contact with the next id, returning a new array.", "Find a contact by email (ignoring capitals) and remove one by id.", "Search name, email and company, ignoring capitals.", "Sort by name or company without changing the original array.", "Count contacts per company.", "Validate name and email, reject duplicate emails, and tidy the input (trim, lower-case email)."],
 userStories=["As a team member, I want to type 'north' and see everyone at Northwind.", "As a team member, I want to be told when an email is already in the list.", "As a developer, I want functions that never mutate their inputs so the page cannot get out of sync."],
 acceptance=["Searching 'contoso' shows Ben Liu and Elena Rossi.", "Adding 'Fay Ito, fay@tailspin.example' shows 6 contacts.", "Adding a contact with amara@northwind.example shows 'That email is already in your contacts.'"],
 layers=[{"name": "Data", "file": "data.js", "role": "Fictional contacts. Provided."}, {"name": "Logic", "file": "contacts.js", "role": "Add, find, remove, search, sort, group, validate. Your work."}, {"name": "Wiring", "file": "app.js", "role": "Keeps the current list, renders it and handles the form. Provided."}],
 flow="Form → normalizeContact → validateContact(list) → errors? show : addContact → searchContacts → sortContacts → render; counts → companyCounts",
 html='''
<main class="app">
  <h1>Contact Management System</h1>
  <div class="row">
    <div class="field"><label for="search">Search</label><input id="search" type="search" placeholder="name, email or company"></div>
    <div class="field"><label for="sort">Sort by</label><select id="sort"><option value="name">Name</option><option value="company">Company</option></select></div>
  </div>
  <p id="count" role="status"></p>
  <ul id="list" class="list"></ul>
  <p id="companies" class="small muted"></p>
  <h2>Add a contact</h2>
  <form id="add-form" novalidate>
    <div class="row">
      <div class="field"><label for="name">Name</label><input id="name" autocomplete="off"></div>
      <div class="field"><label for="email">Email</label><input id="email" autocomplete="off"></div>
      <div class="field"><label for="phone">Phone</label><input id="phone" autocomplete="off"></div>
      <div class="field"><label for="company">Company</label><input id="company" autocomplete="off"></div>
    </div>
    <p id="form-error" class="error" aria-live="polite"></p>
    <button type="submit">Add contact</button>
  </form>
</main>
''',
 logic=[
  sec(1, "return a NEW array with the contact added and id = highest id + 1 (1 for an empty list)", '''
// Adds a contact with the next id. Returns a new array; the original is unchanged.
function addContact(list, contact) {
  const nextId = list.reduce((max, c) => Math.max(max, c.id), 0) + 1;
  return [...list, { ...contact, id: nextId }];
}
''', ret="list"),
  sec(1, "use find; compare emails in lower case; return undefined when there is no match", '''
// The contact with an email (ignoring capitals), or undefined.
function findByEmail(list, email) {
  const wanted = email.toLowerCase();
  return list.find((c) => c.email.toLowerCase() === wanted);
}
'''),
  sec(1, "use filter to keep every contact whose id is different", '''
// A new array without the contact that has this id.
function removeById(list, id) {
  return list.filter((c) => c.id !== id);
}
''', ret="list"),
  sec(2, "lower-case the query; keep contacts whose name, email or company includes it; an empty query keeps all", '''
// Contacts whose name, email or company contains the query (ignoring capitals).
function searchContacts(list, query) {
  const q = query.trim().toLowerCase();
  if (q === "") return list;
  return list.filter((c) => [c.name, c.email, c.company].some((v) => v.toLowerCase().includes(q)));
}
''', ret="list"),
  sec(2, "copy with spread, then sort with localeCompare on the key; ties keep name order", '''
// A sorted copy, by "name" or "company" (then name).
function sortContacts(list, key) {
  return [...list].sort((a, b) => a[key].localeCompare(b[key]) || a.name.localeCompare(b.name));
}
''', ret="list"),
  sec(2, "reduce into an object: { Northwind: 2, Contoso: 2, ... }", '''
// How many contacts work at each company.
function companyCounts(list) {
  return list.reduce((counts, c) => {
    counts[c.company] = (counts[c.company] ?? 0) + 1;
    return counts;
  }, {});
}
''', ret="{}"),
  sec(3, "trim every field, lower-case the email, and use ?? so missing phone or company become \"\"", '''
// A tidy copy of the form input.
function normalizeContact({ name, email, phone, company }) {
  return { name: (name ?? "").trim(), email: (email ?? "").trim().toLowerCase(), phone: (phone ?? "").trim(), company: (company ?? "").trim() };
}
''', ret="arguments[0]"),
  sec(3, "return an object of messages: name required; email must contain @ and a dot after it; email must not already be in list", '''
// Problems with a (normalized) contact. An empty object means it is valid.
function validateContact(contact, list) {
  const errors = {};
  if (contact.name === "") errors.name = "Enter a name.";
  const at = contact.email.indexOf("@");
  if (at < 1 || contact.email.indexOf(".", at) === -1) errors.email = "Enter a valid email address.";
  else if (findByEmail(list, contact.email)) errors.email = "That email is already in your contacts.";
  return errors;
}
''', ret="{}"),
 ],
 app=[sec(0, "", '''
let contacts = CONTACTS;
const $ = (id) => document.querySelector("#" + id);

function render() {
  const shown = sortContacts(searchContacts(contacts, $("search").value), $("sort").value);
  $("list").innerHTML = "";
  for (const c of shown) {
    const li = document.createElement("li");
    li.innerHTML = "<span><strong></strong><br><span class=\\"small muted\\"></span></span><button type=\\"button\\" class=\\"secondary\\">Delete</button>";
    li.querySelector("strong").textContent = c.name;
    li.querySelector(".muted").textContent = [c.email, c.phone, c.company].filter(Boolean).join(" · ");
    li.querySelector("button").dataset.id = c.id;
    li.querySelector("button").setAttribute("aria-label", "Delete " + c.name);
    $("list").append(li);
  }
  $("count").textContent = shown.length + " of " + contacts.length + " contacts";
  $("companies").textContent = Object.entries(companyCounts(contacts)).map(([k, n]) => (k || "No company") + ": " + n).join(" · ");
}

$("search").addEventListener("input", render);
$("sort").addEventListener("change", render);
$("list").addEventListener("click", (event) => {
  const b = event.target.closest("button[data-id]");
  if (b) { contacts = removeById(contacts, Number(b.dataset.id)); render(); }
});
$("add-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const c = normalizeContact({ name: $("name").value, email: $("email").value, phone: $("phone").value, company: $("company").value });
  const errors = validateContact(c, contacts);
  $("form-error").textContent = Object.values(errors).join(" ");
  if (Object.keys(errors).length) return;
  contacts = addContact(contacts, c);
  event.target.reset();
  render();
});
render();
''')],
 tests=[
  dict(stage=1, name="Adding gives the next id and a new array", kind="value", expr="(() => { const a = [{ id: 1, name: 'A' }, { id: 4, name: 'B' }]; const b = addContact(a, { name: 'C' }); return [b.length, b[2].id, a.length, a === b]; })()", expect=[3, 5, 2, False]),
  dict(stage=1, name="The first contact gets id 1", kind="value", expr="addContact([], { name: 'A' })[0].id", expect=1),
  dict(stage=1, name="Find by email ignores capitals", kind="value", expr="findByEmail(CONTACTS, 'BEN.LIU@contoso.example').name", expect="Ben Liu"),
  dict(stage=1, name="No match is undefined", kind="value", expr="findByEmail(CONTACTS, 'nobody@example.com') === undefined", expect=True),
  dict(stage=1, name="Remove by id does not change the original", kind="value", expr="[removeById(CONTACTS, 2).map((c) => c.id), CONTACTS.length]", expect=[[1, 3, 4, 5], 5]),
  dict(stage=2, name="Search by company, ignoring capitals", kind="value", expr="searchContacts(CONTACTS, 'CONTOSO').map((c) => c.name)", expect=["Ben Liu", "Elena Rossi"]),
  dict(stage=2, name="Search by part of a name or email; empty keeps all", kind="value", expr="[searchContacts(CONTACTS, 'pat').length, searchContacts(CONTACTS, '@northwind').length, searchContacts(CONTACTS, '  ').length]", expect=[1, 2, 5]),
  dict(stage=2, name="Sort by company then name, without mutating", kind="value", expr="[sortContacts(CONTACTS, 'company').map((c) => c.id), CONTACTS[0].id]", expect=[[2, 5, 4, 1, 3], 1]),
  dict(stage=2, name="Company counts", kind="value", expr="companyCounts(CONTACTS)", expect={"Northwind": 2, "Contoso": 2, "Fabrikam": 1}),
  dict(stage=3, name="Normalizing trims and lower-cases", kind="value", expr="normalizeContact({ name: ' Fay Ito ', email: ' Fay@Tailspin.example ' })", expect={"name": "Fay Ito", "email": "fay@tailspin.example", "phone": "", "company": ""}),
  dict(stage=3, name="A valid contact has no errors", kind="value", expr="validateContact({ name: 'Fay', email: 'fay@tailspin.example' }, CONTACTS)", expect={}),
  dict(stage=3, name="Missing name and bad email", kind="value", expr="validateContact({ name: '', email: 'fay.example' }, CONTACTS)", expect={"name": "Enter a name.", "email": "Enter a valid email address."}),
  dict(stage=3, name="Duplicate email", kind="value", expr="validateContact({ name: 'A', email: 'amara@northwind.example' }, CONTACTS).email", expect="That email is already in your contacts."),
  dict(stage=3, name="An @ with no dot after it is invalid", kind="value", expr="validateContact({ name: 'A', email: 'a.b@localhost' }, []).email", expect="Enter a valid email address.", hidden=True),
 ],
 ui=[
  dict(stage=3, name="Acceptance: searching filters the list", kind="check", code="const s = document.querySelector('#search'); s.value = 'contoso'; s.dispatchEvent(new Event('input')); const names = [...document.querySelectorAll('#list strong')].map((e) => e.textContent); s.value = ''; s.dispatchEvent(new Event('input')); return names.join() === 'Ben Liu,Elena Rossi'", expectText="Ben Liu, Elena Rossi"),
  dict(stage=3, name="Acceptance: adding a contact", kind="check", code="const v = (id, x) => { document.querySelector('#' + id).value = x; }; v('name', 'Fay Ito'); v('email', 'fay@tailspin.example'); document.querySelector('#add-form').requestSubmit(); return document.querySelector('#count').textContent === '6 of 6 contacts'", expectText="'6 of 6 contacts'"),
  dict(stage=3, name="Acceptance: a duplicate email is refused", kind="check", code="const v = (id, x) => { document.querySelector('#' + id).value = x; }; v('name', 'Copy'); v('email', 'AMARA@northwind.example'); document.querySelector('#add-form').requestSubmit(); return document.querySelector('#form-error').textContent === 'That email is already in your contacts.' && document.querySelector('#count').textContent === '6 of 6 contacts'", expectText="duplicate message, still 6"),
  dict(stage=3, name="Acceptance: deleting a contact", kind="check", code="document.querySelector('[aria-label=\"Delete Ben Liu\"]').click(); return document.querySelector('#count').textContent === '5 of 5 contacts'", expectText="'5 of 5 contacts'"),
 ],
 stages=[
  dict(n=1, slug="add-find-remove", title="Add, find and remove", lessons=["lesson-026", "lesson-027", "lesson-028"], goal="Change the list immutably and find contacts.", concepts=["arrays of objects", "spread", "find", "filter", "reduce for a maximum"],
       steps=["Discover the problem: a contact list that stays in sync.", "Look at data.js: an array of contact objects.", "Implement addContact (new array, next id), findByEmail and removeById.", "Run the tests; one checks the original array is unchanged."]),
  dict(n=2, slug="search-sort-group", title="Search, sort and group", lessons=["lesson-033", "lesson-034", "lesson-035"], goal="Search, sort and count contacts with array methods.", concepts=["filter and some", "sort with localeCompare", "reduce into an object"],
       steps=["Implement searchContacts over three fields.", "Implement sortContacts on a copy.", "Implement companyCounts with reduce.", "Press Run App, search and change the sort."]),
  dict(n=3, slug="validate-and-tidy", title="Validate and tidy", lessons=["lesson-041", "lesson-044", "lesson-040"], goal="Tidy form input and refuse invalid or duplicate contacts.", concepts=["destructuring parameters", "nullish coalescing", "error objects", "acceptance tests"],
       steps=["Implement normalizeContact with destructuring and ??.", "Implement validateContact using findByEmail.", "Run the logic and acceptance tests.", "Try an extension challenge."]),
 ],
 troubleshooting=[("Deleting a contact also removes it from data.js's CONTACTS.", "That would only happen with splice. Use filter, which returns a new array."), ("Sorting changes the order everywhere.", "sort mutates; sort a copy made with [...list]."), ("A duplicate with capitals gets through.", "Normalize the email to lower case before validating, and compare in lower case in findByEmail.")],
 extensions=["Edit a contact in place (a new array with one contact replaced).", "Mark favourites and show them first.", "Export the list as CSV text."],
 prompts=prompts("Contact Management System", "explain why returning new arrays instead of changing the old one keeps the page in sync.", "check my validation and duplicate rules.", "edit a contact immutably."),
 sampleData={"contacts.json": [{"id": 1, "name": "Amara Okafor", "email": "amara@northwind.example", "company": "Northwind"}]},
 demo="const s = document.querySelector('#search'); s.value = 'north'; s.dispatchEvent(new Event('input'));",
)

# ---------------------------------------------------------------- Project 12
P12 = dict(
 number=12, level=2, appTitle="Product Catalogue Explorer", logicFile="catalogue.js", dataFile="data.js",
 data='''
// data.js · fictional product catalogue for practice. Provided.
const PRODUCTS = [
  { id: "p1", name: "Trail Backpack", category: "outdoor", price: 89, rating: 4.6, stock: 12 },
  { id: "p2", name: "Camping Stove", category: "outdoor", price: 45, rating: 4.1, stock: 0 },
  { id: "p3", name: "Desk Lamp", category: "home", price: 32, rating: 4.4, stock: 25 },
  { id: "p4", name: "Wool Blanket", category: "home", price: 59, rating: 4.8, stock: 7 },
  { id: "p5", name: "Water Bottle", category: "outdoor", price: 18, rating: 4.3, stock: 40 },
  { id: "p6", name: "Notebook Set", category: "office", price: 12, rating: 3.9, stock: 60 },
  { id: "p7", name: "Ergonomic Chair", category: "office", price: 249, rating: 4.5, stock: 3 },
  { id: "p8", name: "Plant Pot", category: "home", price: 15, rating: 4.0, stock: 0 },
];
''',
 logicIntro="catalogue logic. Pure functions that never change their inputs.", appIntro=WIRING,
 summary="Filter, search, sort and summarise a product catalogue with a pipeline of array methods driven by one filter object.",
 problem="An online shop's catalogue is hard to browse: visitors want to pick a category, set a maximum price, hide out-of-stock items, search by name and sort, all at once. The shop also wants quick statistics for the current selection.",
 scope=SCOPE,
 requirements=["Filter by category ('all' keeps everything), maximum price and stock.", "Search names, ignoring capitals.", "Sort by price (both ways), name or rating without changing the data.", "Combine every option in one applyFilters pipeline with defaults for missing options.", "Count products per category and calculate min, max and average price."],
 userStories=["As a shopper, I want outdoor items under $50 that are in stock.", "As a shopper, I want the best-rated items first.", "As the shop owner, I want the average price of what is shown."],
 acceptance=["Outdoor, max $50, in stock only shows Water Bottle.", "Sorting by rating puts Wool Blanket first.", "The summary for all products shows 8 products from $12 to $249, average $64.88."],
 layers=[{"name": "Data", "file": "data.js", "role": "Fictional products. Provided."}, {"name": "Logic", "file": "catalogue.js", "role": "Filters, search, sort, pipeline and statistics. Your work."}, {"name": "Wiring", "file": "app.js", "role": "Builds the filter object from the controls and renders the cards. Provided."}],
 flow="Controls → { category, maxPrice, inStock, query, sort } → applyFilters(PRODUCTS, options) → render cards + priceStats + categoryCounts",
 html='''
<main class="app">
  <h1>Product Catalogue Explorer</h1>
  <form id="filters" class="row" novalidate>
    <div class="field"><label for="category">Category</label><select id="category"><option value="all">All</option><option value="outdoor">Outdoor</option><option value="home">Home</option><option value="office">Office</option></select></div>
    <div class="field"><label for="max">Max price</label><input id="max" type="number" min="0" placeholder="any" style="width:90px"></div>
    <div class="field"><label for="query">Search</label><input id="query" type="search"></div>
    <div class="field"><label for="sort">Sort</label><select id="sort"><option value="name">Name</option><option value="price-asc">Price: low to high</option><option value="price-desc">Price: high to low</option><option value="rating">Rating</option></select></div>
    <label><input id="in-stock" type="checkbox"> In stock only</label>
  </form>
  <p id="summary" role="status"></p>
  <ul id="grid" class="cards"></ul>
  <p id="counts" class="small muted"></p>
</main>
''',
 css=".cards { list-style: none; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 8px; }\n.cards li { border: 1px solid #dde2ea; border-radius: 10px; padding: 8px; }\n.cards .price { font-weight: 700; }",
 logic=[
  sec(1, 'keep products of the category; "all" keeps everything', '''
// Products in a category ("all" keeps every product).
function byCategory(products, category) {
  if (category === "all") return products;
  return products.filter((p) => p.category === category);
}
''', ret="products"),
  sec(1, "keep products whose price is at most maxPrice; null or undefined means no limit", '''
// Products costing at most maxPrice (no limit when maxPrice is null or undefined).
function upToPrice(products, maxPrice) {
  if (maxPrice == null) return products;
  return products.filter((p) => p.price <= maxPrice);
}
''', ret="products"),
  sec(1, "keep products with stock above 0", '''
// Products that are in stock.
function inStock(products) {
  return products.filter((p) => p.stock > 0);
}
''', ret="products"),
  sec(2, "keep products whose name includes the query, ignoring capitals; an empty query keeps all", '''
// Products whose name contains the query.
function searchByName(products, query) {
  const q = query.trim().toLowerCase();
  return q === "" ? products : products.filter((p) => p.name.toLowerCase().includes(q));
}
''', ret="products"),
  sec(2, 'sort a copy: "price-asc", "price-desc", "rating" (best first) or "name"', '''
// A sorted copy of the products.
function sortProducts(products, by) {
  const copy = [...products];
  if (by === "price-asc") return copy.sort((a, b) => a.price - b.price);
  if (by === "price-desc") return copy.sort((a, b) => b.price - a.price);
  if (by === "rating") return copy.sort((a, b) => b.rating - a.rating);
  return copy.sort((a, b) => a.name.localeCompare(b.name));
}
''', ret="products"),
  sec(3, "destructure the options with defaults, then chain the filters and the sort", '''
// The whole pipeline from one options object. Missing options use defaults.
function applyFilters(products, { category = "all", maxPrice = null, inStockOnly = false, query = "", sort = "name" } = {}) {
  let result = byCategory(products, category);
  result = upToPrice(result, maxPrice);
  if (inStockOnly) result = inStock(result);
  result = searchByName(result, query);
  return sortProducts(result, sort);
}
''', ret="products"),
  sec(3, "reduce into { outdoor: 3, ... }", '''
// Number of products per category.
function categoryCounts(products) {
  return products.reduce((acc, p) => ({ ...acc, [p.category]: (acc[p.category] ?? 0) + 1 }), {});
}
''', ret="{}"),
  sec(3, "return { count, min, max, average } with the average rounded to cents; all 0 for an empty list", '''
// Price statistics for a list of products.
function priceStats(products) {
  if (products.length === 0) return { count: 0, min: 0, max: 0, average: 0 };
  const prices = products.map((p) => p.price);
  const sum = prices.reduce((a, b) => a + b, 0);
  return { count: prices.length, min: Math.min(...prices), max: Math.max(...prices), average: Math.round(sum / prices.length * 100) / 100 };
}
''', ret="{ count: products.length, min: 0, max: 0, average: 0 }"),
 ],
 app=[sec(0, "", '''
const $ = (id) => document.querySelector("#" + id);

function options() {
  const max = $("max").value.trim();
  return { category: $("category").value, maxPrice: max === "" ? null : Number(max), inStockOnly: $("in-stock").checked, query: $("query").value, sort: $("sort").value };
}

function render() {
  const shown = applyFilters(PRODUCTS, options());
  $("grid").innerHTML = "";
  for (const p of shown) {
    const li = document.createElement("li");
    li.innerHTML = "<strong></strong><div class=\\"price\\"></div><div class=\\"small muted\\"></div>";
    li.querySelector("strong").textContent = p.name;
    li.querySelector(".price").textContent = "$" + p.price;
    li.querySelector(".muted").textContent = "★ " + p.rating + " · " + (p.stock > 0 ? p.stock + " in stock" : "out of stock");
    $("grid").append(li);
  }
  const s = priceStats(shown);
  $("summary").textContent = s.count === 0 ? "No products match." : s.count + " products from $" + s.min + " to $" + s.max + ", average $" + s.average.toFixed(2);
  $("counts").textContent = Object.entries(categoryCounts(shown)).map(([k, n]) => k + ": " + n).join(" · ");
}

$("filters").addEventListener("input", render);
$("filters").addEventListener("change", render);
$("filters").addEventListener("submit", (e) => e.preventDefault());
render();
''')],
 tests=[
  dict(stage=1, name="By category; all keeps everything", kind="value", expr="[byCategory(PRODUCTS, 'office').map((p) => p.id), byCategory(PRODUCTS, 'all').length]", expect=[["p6", "p7"], 8]),
  dict(stage=1, name="Up to a price, including the limit", kind="value", expr="upToPrice(PRODUCTS, 18).map((p) => p.id)", expect=["p5", "p6", "p8"]),
  dict(stage=1, name="No price limit", kind="value", expr="[upToPrice(PRODUCTS, null).length, upToPrice(PRODUCTS, undefined).length, upToPrice(PRODUCTS, 0).length]", expect=[8, 8, 0]),
  dict(stage=1, name="In stock", kind="value", expr="inStock(PRODUCTS).map((p) => p.id)", expect=["p1", "p3", "p4", "p5", "p6", "p7"]),
  dict(stage=2, name="Search by name", kind="value", expr="[searchByName(PRODUCTS, 'LAMP').map((p) => p.id), searchByName(PRODUCTS, '').length]", expect=[["p3"], 8]),
  dict(stage=2, name="Sort by price both ways", kind="value", expr="[sortProducts(PRODUCTS, 'price-asc')[0].id, sortProducts(PRODUCTS, 'price-desc')[0].id]", expect=["p6", "p7"]),
  dict(stage=2, name="Sort by rating and name", kind="value", expr="[sortProducts(PRODUCTS, 'rating')[0].name, sortProducts(PRODUCTS, 'name')[0].name]", expect=["Wool Blanket", "Camping Stove"]),
  dict(stage=2, name="Sorting does not change the data", kind="value", expr="(sortProducts(PRODUCTS, 'price-desc'), PRODUCTS[0].id)", expect="p1"),
  dict(stage=3, name="The full pipeline", kind="value", expr="applyFilters(PRODUCTS, { category: 'outdoor', maxPrice: 50, inStockOnly: true }).map((p) => p.name)", expect=["Water Bottle"]),
  dict(stage=3, name="Defaults when options are missing", kind="value", expr="[applyFilters(PRODUCTS).length, applyFilters(PRODUCTS, { query: 'e', sort: 'price-asc' }).map((p) => p.id)]", expect=[8, ["p6", "p5", "p3", "p2", "p4", "p7"]]),
  dict(stage=3, name="Category counts", kind="value", expr="categoryCounts(PRODUCTS)", expect={"outdoor": 3, "home": 3, "office": 2}),
  dict(stage=3, name="Price statistics", kind="value", expr="priceStats(PRODUCTS)", expect={"count": 8, "min": 12, "max": 249, "average": 64.88}),
  dict(stage=3, name="Statistics for nothing", kind="value", expr="priceStats([])", expect={"count": 0, "min": 0, "max": 0, "average": 0}, hidden=True),
 ],
 ui=[
  dict(stage=3, name="Acceptance: the summary for all products", kind="check", code="return document.querySelector('#summary').textContent === '8 products from $12 to $249, average $64.88'", expectText="'8 products from $12 to $249, average $64.88'"),
  dict(stage=3, name="Acceptance: outdoor, up to $50, in stock", kind="check", code="document.querySelector('#category').value = 'outdoor'; document.querySelector('#max').value = '50'; document.querySelector('#in-stock').checked = true; document.querySelector('#filters').dispatchEvent(new Event('change')); return [...document.querySelectorAll('#grid strong')].map((e) => e.textContent).join() === 'Water Bottle'", expectText="only Water Bottle"),
  dict(stage=3, name="Acceptance: sort by rating", kind="check", code="document.querySelector('#category').value = 'all'; document.querySelector('#max').value = ''; document.querySelector('#in-stock').checked = false; document.querySelector('#sort').value = 'rating'; document.querySelector('#filters').dispatchEvent(new Event('change')); return document.querySelector('#grid strong').textContent === 'Wool Blanket'", expectText="Wool Blanket first"),
 ],
 stages=[
  dict(n=1, slug="filters", title="Filters", lessons=["lesson-033", "lesson-026", "lesson-044"], goal="Write the three filters.", concepts=["filter", "null checks", "objects in arrays"],
       steps=["Discover the problem: too many products to browse.", "Implement byCategory, upToPrice and inStock.", "Run the tests: no price limit is different from a limit of 0."]),
  dict(n=2, slug="search-and-sort", title="Search and sort", lessons=["lesson-028", "lesson-032", "lesson-039"], goal="Search names and sort a copy.", concepts=["includes", "sort comparators", "copies vs references"],
       steps=["Implement searchByName.", "Implement sortProducts on a copy for the four orders.", "Press Run App and try the controls."]),
  dict(n=3, slug="pipeline-and-stats", title="Pipeline and statistics", lessons=["lesson-035", "lesson-041", "lesson-034"], goal="Combine everything in one pipeline and summarise the result.", concepts=["destructuring defaults", "pipelines", "reduce", "spread with Math.min"],
       steps=["Implement applyFilters with a destructured options object and defaults.", "Implement categoryCounts and priceStats.", "Run the logic and acceptance tests.", "Try an extension challenge."]),
 ],
 troubleshooting=[("A maximum price of 0 shows everything.", "Check maxPrice == null, not !maxPrice, because 0 is falsy."), ("The original order changes after sorting.", "sort mutates: copy with [...products] first."), ("The average shows many decimals.", "Round to cents in priceStats.")],
 extensions=["Add a minimum rating filter.", "Paginate the results six at a time.", "Remember the chosen filters in the URL query string."],
 prompts=prompts("Product Catalogue Explorer", "explain how a destructured options object with defaults keeps applyFilters easy to call.", "check my filters for falsy-value bugs such as a price limit of 0.", "add a minimum rating filter."),
 sampleData={"filters.json": [{"options": {"category": "outdoor", "maxPrice": 50, "inStockOnly": True}, "result": ["Water Bottle"]}]},
 demo="document.querySelector('#sort').value = 'rating'; document.querySelector('#filters').dispatchEvent(new Event('change'));",
)

# ---------------------------------------------------------------- Project 13
P13 = dict(
 number=13, level=2, appTitle="Student Performance Analyzer", logicFile="analyzer.js", dataFile="data.js",
 data='''
// data.js · fictional class results for practice. Provided.
const STUDENTS = [
  { name: "Ana", scores: { math: 92, science: 88, english: 79 } },
  { name: "Bilal", scores: { math: 67, science: 72, english: 81 } },
  { name: "Chen", scores: { math: 85, science: 95, english: 90 } },
  { name: "Dara", scores: { math: 54, science: 61, english: 58 } },
  { name: "Eli", scores: { math: 78, science: 70, english: 88 } },
  { name: "Femi", scores: { math: 98, science: 91, english: 94 } },
];
''',
 logicIntro="analysis logic. Pure functions over nested data.", appIntro=WIRING,
 summary="Analyse a class's results: averages per student and per subject, rankings, a grade distribution and students who need support.",
 problem="A teacher has every student's scores in three subjects and wants answers quickly: each student's average and letter, a ranking, the average for each subject, how many As, Bs and Cs there are, and which students are below a support threshold.",
 scope=SCOPE,
 requirements=["Average a list of numbers (rounded to one decimal; 0 for none).", "Give each student an average and a letter (A 90+, B 80+, C 70+, D 60+, F).", "Rank students by average and take the top N.", "Average each subject across the class.", "Count students per letter.", "List students below a threshold, with their weakest subject."],
 userStories=["As a teacher, I want the class ranking.", "As a teacher, I want to know which subject is weakest overall.", "As a teacher, I want a support list with each student's weakest subject."],
 acceptance=["Femi is ranked first with 94.3 (A).", "Subject averages are math 79, science 79.5, english 81.7.", "With a threshold of 70, the support list is Dara (weakest: math)."],
 layers=[{"name": "Data", "file": "data.js", "role": "Fictional students with nested scores. Provided."}, {"name": "Logic", "file": "analyzer.js", "role": "Averages, letters, ranking, subject averages, distribution and support list. Your work."}, {"name": "Wiring", "file": "app.js", "role": "Renders the tables and the threshold control. Provided."}],
 flow="STUDENTS → studentSummaries → rankStudents / gradeDistribution; STUDENTS → subjectAverages; needsSupport(threshold) → render",
 html='''
<main class="app">
  <h1>Student Performance Analyzer</h1>
  <h2>Ranking</h2>
  <table><thead><tr><th>#</th><th>Student</th><th class="num">Average</th><th>Letter</th></tr></thead><tbody id="ranking"></tbody></table>
  <h2>Subjects</h2>
  <p id="subjects"></p>
  <h2>Grade distribution</h2>
  <p id="distribution"></p>
  <h2>Support</h2>
  <div class="row"><div class="field"><label for="threshold">Support threshold</label><input id="threshold" type="number" value="70" min="0" max="100" style="width:80px"></div></div>
  <ul id="support" class="list" aria-live="polite"></ul>
</main>
''',
 logic=[
  sec(1, "sum with reduce, divide by the length, round to one decimal; 0 for an empty list", '''
// Average of numbers, to one decimal place (0 for an empty list).
function average(numbers) {
  if (numbers.length === 0) return 0;
  const sum = numbers.reduce((a, b) => a + b, 0);
  return Math.round(sum / numbers.length * 10) / 10;
}
''', ret="0"),
  sec(1, "A 90+, B 80+, C 70+, D 60+, otherwise F", '''
// Letter for an average.
function letterFor(avg) {
  if (avg >= 90) return "A";
  if (avg >= 80) return "B";
  if (avg >= 70) return "C";
  if (avg >= 60) return "D";
  return "F";
}
''', ret='""'),
  sec(1, "map each student to { name, average, letter } using Object.values on the scores", '''
// One summary per student: { name, average, letter }.
function studentSummaries(students) {
  return students.map(({ name, scores }) => {
    const avg = average(Object.values(scores));
    return { name, average: avg, letter: letterFor(avg) };
  });
}
''', ret="[]"),
  sec(2, "sort a copy of the summaries by average, highest first; then take the first n with slice", '''
// The top n summaries by average.
function rankStudents(summaries, n = summaries.length) {
  return [...summaries].sort((a, b) => b.average - a.average).slice(0, n);
}
''', ret="summaries"),
  sec(2, "reduce into { A: 0, B: 0, C: 0, D: 0, F: 0 } counting each letter", '''
// How many students have each letter.
function gradeDistribution(summaries) {
  return summaries.reduce((counts, s) => {
    counts[s.letter]++;
    return counts;
  }, { A: 0, B: 0, C: 0, D: 0, F: 0 });
}
''', ret="{ A: 0, B: 0, C: 0, D: 0, F: 0 }"),
  sec(3, "for each subject name in the first student's scores, average that subject across all students", '''
// Average per subject: { math: 79, ... }.
function subjectAverages(students) {
  if (students.length === 0) return {};
  const subjects = Object.keys(students[0].scores);
  const result = {};
  for (const subject of subjects) result[subject] = average(students.map((s) => s.scores[subject]));
  return result;
}
''', ret="{}"),
  sec(3, "the subject with the lowest score, using Object.entries and reduce", '''
// A student's weakest subject.
function weakestSubject(scores) {
  return Object.entries(scores).reduce((low, entry) => (entry[1] < low[1] ? entry : low))[0];
}
''', ret='""'),
  sec(3, "students whose average is below threshold, as { name, average, weakest }", '''
// Students below a threshold, with their weakest subject.
function needsSupport(students, threshold) {
  return students
    .map((s) => ({ name: s.name, average: average(Object.values(s.scores)), weakest: weakestSubject(s.scores) }))
    .filter((s) => s.average < threshold);
}
''', ret="[]"),
 ],
 app=[sec(0, "", '''
const $ = (id) => document.querySelector("#" + id);

function render() {
  const summaries = studentSummaries(STUDENTS);
  $("ranking").innerHTML = "";
  rankStudents(summaries).forEach((s, i) => {
    const tr = document.createElement("tr");
    for (const v of [i + 1, s.name, s.average, s.letter]) { const td = document.createElement("td"); td.textContent = v; tr.append(td); }
    tr.children[2].className = "num";
    $("ranking").append(tr);
  });
  $("subjects").textContent = Object.entries(subjectAverages(STUDENTS)).map(([k, v]) => k + " " + v).join(" · ");
  $("distribution").textContent = Object.entries(gradeDistribution(summaries)).map(([k, v]) => k + ": " + v).join(" · ");
  renderSupport();
}

function renderSupport() {
  const list = needsSupport(STUDENTS, Number($("threshold").value));
  $("support").innerHTML = "";
  if (list.length === 0) { $("support").innerHTML = "<li>Nobody is below the threshold.</li>"; return; }
  for (const s of list) { const li = document.createElement("li"); li.textContent = s.name + " · " + s.average + " (weakest: " + s.weakest + ")"; $("support").append(li); }
}

$("threshold").addEventListener("input", renderSupport);
render();
''')],
 tests=[
  dict(stage=1, name="Averages to one decimal", kind="value", expr="[average([90, 80, 75]), average([1, 2]), average([])]", expect=[81.7, 1.5, 0]),
  dict(stage=1, name="Letters", kind="value", expr="[95, 90, 89.9, 70, 60, 59].map(letterFor)", expect=["A", "A", "B", "C", "D", "F"]),
  dict(stage=1, name="Student summaries", kind="value", expr="studentSummaries(STUDENTS).slice(0, 2)", expect=[{"name": "Ana", "average": 86.3, "letter": "B"}, {"name": "Bilal", "average": 73.3, "letter": "C"}]),
  dict(stage=2, name="Ranking", kind="value", expr="rankStudents(studentSummaries(STUDENTS)).map((s) => s.name)", expect=["Femi", "Chen", "Ana", "Eli", "Bilal", "Dara"]),
  dict(stage=2, name="Top two", kind="value", expr="rankStudents(studentSummaries(STUDENTS), 2)", expect=[{"name": "Femi", "average": 94.3, "letter": "A"}, {"name": "Chen", "average": 90, "letter": "A"}]),
  dict(stage=2, name="Distribution", kind="value", expr="gradeDistribution(studentSummaries(STUDENTS))", expect={"A": 2, "B": 1, "C": 2, "D": 0, "F": 1}),
  dict(stage=2, name="Ranking does not reorder the original", kind="value", expr="(() => { const s = studentSummaries(STUDENTS); rankStudents(s); return s[0].name; })()", expect="Ana", hidden=True),
  dict(stage=3, name="Subject averages", kind="value", expr="subjectAverages(STUDENTS)", expect={"math": 79, "science": 79.5, "english": 81.7}),
  dict(stage=3, name="Weakest subject", kind="value", expr="[weakestSubject({ math: 54, science: 61, english: 58 }), weakestSubject({ a: 5 })]", expect=["math", "a"]),
  dict(stage=3, name="Support list", kind="value", expr="needsSupport(STUDENTS, 70)", expect=[{"name": "Dara", "average": 57.7, "weakest": "math"}]),
  dict(stage=3, name="A higher threshold adds students", kind="value", expr="needsSupport(STUDENTS, 80).map((s) => s.name)", expect=["Bilal", "Dara", "Eli"]),
  dict(stage=3, name="No students", kind="value", expr="[subjectAverages([]), needsSupport([], 50)]", expect=[{}, []], hidden=True),
 ],
 ui=[
  dict(stage=3, name="Acceptance: Femi is ranked first", kind="check", code="const r = document.querySelector('#ranking tr').textContent; return r === '1Femi94.3A'", expectText="first row 1 · Femi · 94.3 · A"),
  dict(stage=3, name="Acceptance: subject averages and distribution", kind="check", code="return document.querySelector('#subjects').textContent === 'math 79 · science 79.5 · english 81.7' && document.querySelector('#distribution').textContent === 'A: 2 · B: 1 · C: 2 · D: 0 · F: 1'", expectText="subject averages and A: 2 · B: 1 · C: 2 · D: 0 · F: 1"),
  dict(stage=3, name="Acceptance: changing the threshold updates the support list", kind="check", code="const a = document.querySelector('#support').textContent; const t = document.querySelector('#threshold'); t.value = '80'; t.dispatchEvent(new Event('input')); return a === 'Dara · 57.7 (weakest: math)' && document.querySelectorAll('#support li').length === 3", expectText="Dara at 70, three students at 80"),
 ],
 stages=[
  dict(n=1, slug="averages", title="Averages and letters", lessons=["lesson-034", "lesson-032", "lesson-038"], goal="Average each student's scores and give a letter.", concepts=["reduce", "map", "Object.values", "destructuring"],
       steps=["Discover the problem: answers for a teacher.", "Look at data.js: each student has a nested scores object.", "Implement average, letterFor and studentSummaries.", "Run the tests."]),
  dict(n=2, slug="ranking-and-distribution", title="Ranking and distribution", lessons=["lesson-028", "lesson-034", "lesson-039"], goal="Rank students and count letters.", concepts=["sorting copies", "slice", "reduce into counts", "default parameters"],
       steps=["Implement rankStudents with a default n.", "Implement gradeDistribution starting from all five letters at 0.", "Press Run App and check the ranking table."]),
  dict(n=3, slug="subjects-and-support", title="Subjects and support", lessons=["lesson-038", "lesson-035", "lesson-037"], goal="Average each subject and find students who need support.", concepts=["Object.keys and entries", "nested data", "pipelines", "acceptance tests"],
       steps=["Implement subjectAverages.", "Implement weakestSubject with Object.entries and reduce.", "Implement needsSupport as a map-then-filter pipeline.", "Run the logic and acceptance tests, then try an extension."]),
 ],
 troubleshooting=[("Every letter count is NaN.", "Start reduce with { A: 0, B: 0, C: 0, D: 0, F: 0 }."), ("The ranking changes the order of other tables.", "Sort a copy of the summaries."), ("weakestSubject returns an array.", "reduce returns the [subject, score] entry; take [0].")],
 extensions=["Add a fourth subject to data.js and check nothing else needs to change.", "Show each student's strongest subject too.", "Highlight students whose score dropped below the class average in any subject."],
 prompts=prompts("Student Performance Analyzer", "explain how Object.values and Object.entries help me work with the nested scores object.", "check my averages and rounding for edge cases.", "add a fourth subject."),
 sampleData={"summaries.json": [{"name": "Femi", "average": 94.3, "letter": "A"}, {"name": "Dara", "average": 57.7, "letter": "F"}]},
)

# ---------------------------------------------------------------- Project 14
P14 = dict(
 number=14, level=2, appTitle="Expense Categorization Engine", logicFile="engine.js", dataFile="data.js",
 data='''
// data.js · fictional bank transactions and starting rules for practice. Provided.
const TRANSACTIONS = [
  { id: 1, date: "2026-09-02", description: "FRESHMART GROCERY 112", amount: 64.2 },
  { id: 2, date: "2026-09-03", description: "Metro Transit Pass", amount: 98 },
  { id: 3, date: "2026-09-05", description: "Cafe Lumen", amount: 6.75 },
  { id: 4, date: "2026-09-12", description: "Freshmart Grocery 087", amount: 41.3 },
  { id: 5, date: "2026-09-20", description: "Streamly Subscription", amount: 12.99 },
  { id: 6, date: "2026-10-01", description: "City Power Utility", amount: 71.45 },
  { id: 7, date: "2026-10-04", description: "Cafe Lumen", amount: 4.5 },
  { id: 8, date: "2026-10-09", description: "Bookshop on Elm", amount: 23 },
];
const RULES = [
  { keyword: "grocery", category: "Groceries" },
  { keyword: "transit", category: "Transport" },
  { keyword: "cafe", category: "Eating out" },
  { keyword: "utility", category: "Bills" },
];
''',
 logicIntro="categorisation logic. Pure functions that never change their inputs.", appIntro=WIRING,
 summary="Turn raw bank transactions into categories with keyword rules, then total them by category and month and find what is still uncategorised.",
 problem="Exported bank statements only have a description and an amount. A user wants every transaction tagged with a category using simple keyword rules they can add to, totals per category and per month, and a list of transactions no rule matched yet.",
 scope=SCOPE,
 requirements=["Categorise a description with the first rule whose keyword it contains (ignoring capitals), or 'Uncategorised'.", "Tag every transaction with a category without changing the originals.", "Total amounts per category and per month (YYYY-MM), rounded to cents.", "Sort categories by total and take the top N.", "List uncategorised transactions.", "Add a rule, refusing empty or duplicate keywords."],
 userStories=["As a user, I want to see how much I spent on groceries.", "As a user, I want to add a rule for 'streamly' and see it categorised straight away.", "As a developer, I want the rules to be data, not if statements."],
 acceptance=["Groceries total $105.50.", "September totals $223.24 and October $98.95.", "Adding the rule 'streamly' → 'Subscriptions' leaves only 'Bookshop on Elm' uncategorised."],
 layers=[{"name": "Data", "file": "data.js", "role": "Fictional transactions and the starting rules. Provided."}, {"name": "Logic", "file": "engine.js", "role": "Categorise, totals, ranking, uncategorised and rules. Your work."}, {"name": "Wiring", "file": "app.js", "role": "Keeps the rules, renders the tables and the rule form. Provided."}],
 flow="TRANSACTIONS + rules → categorizeAll → totalsByCategory → topCategories; monthlyTotals; uncategorized; rule form → addRule → re-render",
 html='''
<main class="app">
  <h1>Expense Categorization Engine</h1>
  <table><thead><tr><th>Date</th><th>Description</th><th>Category</th><th class="num">Amount</th></tr></thead><tbody id="rows"></tbody></table>
  <h2>Totals</h2>
  <ul id="totals" class="list"></ul>
  <p id="months" class="small"></p>
  <h2>Uncategorised</h2>
  <p id="uncat" role="status"></p>
  <form id="rule-form" class="row" novalidate>
    <div class="field"><label for="keyword">Keyword</label><input id="keyword"></div>
    <div class="field"><label for="category">Category</label><input id="category"></div>
    <button type="submit">Add rule</button>
  </form>
  <p id="rule-error" class="error" aria-live="polite"></p>
</main>
''',
 logic=[
  sec(1, 'find the first rule whose keyword is in the description (lower case both); return its category or "Uncategorised"', '''
// The category for a description.
function categorize(description, rules) {
  const text = description.toLowerCase();
  const rule = rules.find((r) => text.includes(r.keyword.toLowerCase()));
  return rule ? rule.category : "Uncategorised";
}
''', ret='"Uncategorised"'),
  sec(1, "map each transaction to a copy with a category property (use spread)", '''
// Copies of the transactions, each with a category.
function categorizeAll(transactions, rules) {
  return transactions.map((t) => ({ ...t, category: categorize(t.description, rules) }));
}
''', ret="transactions.map((t) => ({ ...t, category: \"Uncategorised\" }))"),
  sec(2, "reduce into { Groceries: 105.5, ... }, rounding each total to cents", '''
// Total amount per category.
function totalsByCategory(categorized) {
  const totals = categorized.reduce((acc, t) => {
    acc[t.category] = (acc[t.category] ?? 0) + t.amount;
    return acc;
  }, {});
  for (const k of Object.keys(totals)) totals[k] = Math.round(totals[k] * 100) / 100;
  return totals;
}
''', ret="{}"),
  sec(2, "group by the first 7 characters of the date (YYYY-MM) and total, rounded to cents", '''
// Total amount per month: { "2026-09": 223.24, ... }.
function monthlyTotals(transactions) {
  const totals = {};
  for (const { date, amount } of transactions) {
    const month = date.slice(0, 7);
    totals[month] = Math.round(((totals[month] ?? 0) + amount) * 100) / 100;
  }
  return totals;
}
''', ret="{}"),
  sec(2, "Object.entries, sort by amount descending, take n, return [{ category, total }]", '''
// The n biggest categories as [{ category, total }].
function topCategories(totals, n) {
  return Object.entries(totals)
    .sort((a, b) => b[1] - a[1])
    .slice(0, n)
    .map(([category, total]) => ({ category, total }));
}
''', ret="[]"),
  sec(3, "keep categorised transactions whose category is Uncategorised", '''
// Transactions no rule matched.
function uncategorized(categorized) {
  return categorized.filter((t) => t.category === "Uncategorised");
}
''', ret="[]"),
  sec(3, "trim both; return { ok: false, error } for empty values or a keyword already used (ignoring capitals); otherwise { ok: true, rules: new array }", '''
// Adds a rule. Returns { ok: true, rules } with a new array, or { ok: false, error }.
function addRule(rules, keyword, category) {
  const k = keyword.trim().toLowerCase(), c = category.trim();
  if (k === "" || c === "") return { ok: false, error: "Enter a keyword and a category." };
  const used = new Set(rules.map((r) => r.keyword.toLowerCase()));
  if (used.has(k)) return { ok: false, error: "There is already a rule for " + k + "." };
  return { ok: true, rules: [...rules, { keyword: k, category: c }] };
}
''', ret='{ ok: false, error: "Not written yet." }'),
 ],
 app=[sec(0, "", '''
let rules = RULES;
const $ = (id) => document.querySelector("#" + id);
const money = (n) => "$" + n.toFixed(2);

function render() {
  const tagged = categorizeAll(TRANSACTIONS, rules);
  $("rows").innerHTML = "";
  for (const t of tagged) {
    const tr = document.createElement("tr");
    for (const v of [t.date, t.description, t.category, money(t.amount)]) { const td = document.createElement("td"); td.textContent = v; tr.append(td); }
    tr.lastChild.className = "num";
    $("rows").append(tr);
  }
  $("totals").innerHTML = "";
  for (const { category, total } of topCategories(totalsByCategory(tagged), 10)) {
    const li = document.createElement("li"); li.textContent = category + ": " + money(total); $("totals").append(li);
  }
  $("months").textContent = Object.entries(monthlyTotals(TRANSACTIONS)).map(([m, v]) => m + ": " + money(v)).join(" · ");
  const left = uncategorized(tagged);
  $("uncat").textContent = left.length ? left.map((t) => t.description).join(", ") : "Everything is categorised.";
}

$("rule-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const r = addRule(rules, $("keyword").value, $("category").value);
  $("rule-error").textContent = r.ok ? "" : r.error;
  if (!r.ok) return;
  rules = r.rules; event.target.reset(); render();
});
render();
''')],
 tests=[
  dict(stage=1, name="Keyword rules ignore capitals", kind="value", expr="[categorize('FRESHMART GROCERY 112', RULES), categorize('Cafe Lumen', RULES), categorize('Bookshop on Elm', RULES)]", expect=["Groceries", "Eating out", "Uncategorised"]),
  dict(stage=1, name="The first matching rule wins", kind="value", expr="categorize('grocery cafe', [{ keyword: 'cafe', category: 'A' }, { keyword: 'grocery', category: 'B' }])", expect="A"),
  dict(stage=1, name="categorizeAll adds categories without changing the originals", kind="value", expr="[categorizeAll(TRANSACTIONS, RULES).map((t) => t.category).slice(0, 3), 'category' in TRANSACTIONS[0]]", expect=[["Groceries", "Transport", "Eating out"], False]),
  dict(stage=2, name="Totals by category", kind="value", expr="totalsByCategory(categorizeAll(TRANSACTIONS, RULES))", expect={"Groceries": 105.5, "Transport": 98, "Eating out": 11.25, "Uncategorised": 35.99, "Bills": 71.45}),
  dict(stage=2, name="Monthly totals", kind="value", expr="monthlyTotals(TRANSACTIONS)", expect={"2026-09": 223.24, "2026-10": 98.95}),
  dict(stage=2, name="Top categories", kind="value", expr="topCategories({ a: 5, b: 20, c: 12 }, 2)", expect=[{"category": "b", "total": 20}, {"category": "c", "total": 12}]),
  dict(stage=3, name="Uncategorised transactions", kind="value", expr="uncategorized(categorizeAll(TRANSACTIONS, RULES)).map((t) => t.id)", expect=[5, 8]),
  dict(stage=3, name="Adding a rule returns a new array", kind="value", expr="(() => { const r = addRule(RULES, ' Streamly ', 'Subscriptions'); return [r.ok, r.rules.length, r.rules[4], RULES.length]; })()", expect=[True, 5, {"keyword": "streamly", "category": "Subscriptions"}, 4]),
  dict(stage=3, name="Empty and duplicate rules are refused", kind="value", expr="[addRule(RULES, '', 'X').error, addRule(RULES, 'CAFE', 'Coffee').error]", expect=["Enter a keyword and a category.", "There is already a rule for cafe."]),
 ],
 ui=[
  dict(stage=3, name="Acceptance: the biggest category is Groceries", kind="check", code="return document.querySelector('#totals li').textContent === 'Groceries: $105.50' && document.querySelector('#months').textContent === '2026-09: $223.24 · 2026-10: $98.95'", expectText="Groceries first, month totals"),
  dict(stage=3, name="Acceptance: adding a rule categorises more", kind="check", code="document.querySelector('#keyword').value = 'streamly'; document.querySelector('#category').value = 'Subscriptions'; document.querySelector('#rule-form').requestSubmit(); return document.querySelector('#uncat').textContent === 'Bookshop on Elm'", expectText="only Bookshop on Elm left"),
  dict(stage=3, name="Acceptance: a duplicate rule is refused", kind="check", code="document.querySelector('#keyword').value = 'Cafe'; document.querySelector('#category').value = 'Coffee'; document.querySelector('#rule-form').requestSubmit(); return document.querySelector('#rule-error').textContent === 'There is already a rule for cafe.'", expectText="duplicate message"),
 ],
 stages=[
  dict(n=1, slug="categorize", title="Categorise", lessons=["lesson-028", "lesson-032", "lesson-042"], goal="Tag transactions with keyword rules.", concepts=["find", "includes", "map with spread"],
       steps=["Discover the problem: raw statements have no categories.", "Look at RULES in data.js: rules are data.", "Implement categorize and categorizeAll.", "Run the tests."]),
  dict(n=2, slug="totals", title="Totals", lessons=["lesson-034", "lesson-037", "lesson-041"], goal="Total by category and by month, and rank categories.", concepts=["reduce into objects", "dynamic keys", "Object.entries", "destructuring in loops"],
       steps=["Implement totalsByCategory and round each total.", "Implement monthlyTotals with date.slice(0, 7).", "Implement topCategories.", "Press Run App."]),
  dict(n=3, slug="rules", title="Uncategorised and new rules", lessons=["lesson-033", "lesson-045", "lesson-039"], goal="Find what is left and add rules safely.", concepts=["filter", "Set for duplicates", "returning new arrays", "acceptance tests"],
       steps=["Implement uncategorized.", "Implement addRule with a Set of existing keywords.", "Run the logic and acceptance tests.", "Try an extension challenge."]),
 ],
 troubleshooting=[("Totals show 105.49999999999999.", "Round each total to cents after adding."), ("Adding a rule changes RULES in data.js.", "Return [...rules, newRule]; never push onto the original."), ("'Cafe' and 'cafe' both become rules.", "Compare keywords in lower case.")],
 extensions=["Let a rule match an amount range as well as a keyword.", "Show a percentage of the total next to each category.", "Import transactions pasted as CSV text."],
 prompts=prompts("Expense Categorization Engine", "explain why keeping rules as data is better than a long if/else chain.", "check my totals and rule handling for duplicates and rounding.", "rules that also match an amount range."),
 sampleData={"rules.json": [{"keyword": "grocery", "category": "Groceries"}, {"keyword": "streamly", "category": "Subscriptions"}]},
 demo="document.querySelector('#keyword').value = 'streamly'; document.querySelector('#category').value = 'Subscriptions'; document.querySelector('#rule-form').requestSubmit();",
)

# ---------------------------------------------------------------- Project 15
P15 = dict(
 number=15, level=2, appTitle="Inventory Management System", logicFile="inventory.js", dataFile="data.js",
 data='''
// data.js · a fictional shop's stock for practice. Provided.
const ITEMS = [
  { sku: "TEA-01", name: "Green tea (100 g)", qty: 24, reorderLevel: 10, reorderQty: 30, cost: 4.5 },
  { sku: "TEA-02", name: "Black tea (100 g)", qty: 8, reorderLevel: 10, reorderQty: 30, cost: 3.75 },
  { sku: "MUG-01", name: "Ceramic mug", qty: 15, reorderLevel: 5, reorderQty: 12, cost: 6 },
  { sku: "POT-01", name: "Glass teapot", qty: 2, reorderLevel: 3, reorderQty: 6, cost: 18 },
  { sku: "INF-01", name: "Steel infuser", qty: 40, reorderLevel: 15, reorderQty: 50, cost: 2.2 },
];
''',
 logicIntro="inventory logic. Pure functions that return new data instead of changing the old.", appIntro=WIRING,
 summary="Track stock levels: adjust quantities safely, value the inventory, flag low stock, build a reorder list and receive shipments.",
 problem="A small tea shop counts stock by hand. The owner wants to record sales and deliveries, never go below zero, see which items need reordering and what the stock is worth. Every change must produce a new snapshot so history can be kept.",
 scope=SCOPE,
 requirements=["Find an item by SKU.", "Adjust an item's quantity, refusing changes that would go below zero or name an unknown SKU.", "Value the stock (quantity × cost), rounded to cents.", "List items at or below their reorder level and build a reorder list.", "Receive a shipment of several SKUs at once.", "Never change the existing array or item objects."],
 userStories=["As the owner, I want to record selling 3 mugs.", "As the owner, I want a list of what to reorder and how many.", "As a developer, I want every change to return a new snapshot."],
 acceptance=["Stock value is $352.00.", "Black tea and the glass teapot are low and appear on the reorder list.", "Selling 5 teapots is refused with 'Only 2 in stock.'", "Receiving 30 black tea and 6 teapots clears the reorder list."],
 layers=[{"name": "Data", "file": "data.js", "role": "Fictional stock. Provided."}, {"name": "Logic", "file": "inventory.js", "role": "Find, adjust, value, low stock, reorder list, shipments. Your work."}, {"name": "Wiring", "file": "app.js", "role": "Keeps the current snapshot and renders it. Provided."}],
 flow="Adjust form → adjustStock(items, sku, delta) → ok? new snapshot : error → render; Receive → receiveShipment → render; lowStock → reorderList",
 html='''
<main class="app">
  <h1>Inventory Management System</h1>
  <table><thead><tr><th>SKU</th><th>Item</th><th class="num">Qty</th><th>Status</th></tr></thead><tbody id="rows"></tbody></table>
  <p>Stock value: <strong id="value">–</strong></p>
  <h2>Record a sale or count</h2>
  <form id="adjust-form" class="row" novalidate>
    <div class="field"><label for="sku">SKU</label><input id="sku" value="MUG-01" size="8"></div>
    <div class="field"><label for="delta">Change (negative for a sale)</label><input id="delta" value="-3" size="6"></div>
    <button type="submit">Apply</button>
  </form>
  <p id="adjust-msg" role="status"></p>
  <h2>Reorder list</h2>
  <ul id="reorder" class="list"></ul>
  <button type="button" id="receive">Receive the reorder shipment</button>
</main>
''',
 css=".low { color: #a05a00; font-weight: 700; }",
 logic=[
  sec(1, "use find on sku (ignoring capitals); undefined when missing", '''
// The item with a SKU (ignoring capitals), or undefined.
function findItem(items, sku) {
  return items.find((i) => i.sku === sku.trim().toUpperCase());
}
'''),
  sec(1, "unknown SKU → { ok: false, error: \"Unknown SKU.\" }; below zero → { ok: false, error: \"Only N in stock.\" }; otherwise { ok: true, items } with a new array and a new object for the changed item", '''
// Changes one item's quantity by delta. Returns { ok: true, items } (new array) or { ok: false, error }.
function adjustStock(items, sku, delta) {
  const item = findItem(items, sku);
  if (!item) return { ok: false, error: "Unknown SKU." };
  if (item.qty + delta < 0) return { ok: false, error: "Only " + item.qty + " in stock." };
  return { ok: true, items: items.map((i) => (i === item ? { ...i, qty: i.qty + delta } : i)) };
}
''', ret='{ ok: false, error: "Not written yet." }'),
  sec(2, "sum qty × cost with reduce, rounded to cents", '''
// Total value of the stock at cost.
function stockValue(items) {
  return Math.round(items.reduce((sum, i) => sum + i.qty * i.cost, 0) * 100) / 100;
}
''', ret="0"),
  sec(2, "items whose qty is at or below their reorderLevel", '''
// Items that need reordering.
function lowStock(items) {
  return items.filter((i) => i.qty <= i.reorderLevel);
}
''', ret="[]"),
  sec(2, "for each low item: { sku, name, order: reorderQty }", '''
// What to order: [{ sku, name, order }].
function reorderList(items) {
  return lowStock(items).map(({ sku, name, reorderQty }) => ({ sku, name, order: reorderQty }));
}
''', ret="[]"),
  sec(3, "apply each { sku, qty } line with adjustStock; stop and return the first error; otherwise { ok: true, items }", '''
// Receives several lines [{ sku, qty }] at once. All or nothing.
function receiveShipment(items, lines) {
  let current = items;
  for (const { sku, qty } of lines) {
    if (!(qty > 0)) return { ok: false, error: "Quantities must be greater than 0." };
    const r = adjustStock(current, sku, qty);
    if (!r.ok) return { ok: false, error: sku + ": " + r.error };
    current = r.items;
  }
  return { ok: true, items: current };
}
''', ret='{ ok: false, error: "Not written yet." }'),
  sec(3, "the text must be a whole number other than 0", '''
// Checks the change typed in the form. Returns { ok: true, value } or { ok: false, error }.
function parseDelta(text) {
  const value = Number(text);
  if (text.trim() === "" || !Number.isInteger(value) || value === 0) return { ok: false, error: "Enter a whole number other than 0." };
  return { ok: true, value };
}
''', ret="{ ok: true, value: Number(text) }"),
 ],
 app=[sec(0, "", '''
let items = ITEMS;
const $ = (id) => document.querySelector("#" + id);

function render() {
  const low = new Set(lowStock(items).map((i) => i.sku));
  $("rows").innerHTML = "";
  for (const i of items) {
    const tr = document.createElement("tr");
    for (const v of [i.sku, i.name, i.qty, low.has(i.sku) ? "Reorder" : "OK"]) { const td = document.createElement("td"); td.textContent = v; tr.append(td); }
    tr.children[2].className = "num";
    if (low.has(i.sku)) tr.lastChild.className = "low";
    $("rows").append(tr);
  }
  $("value").textContent = "$" + stockValue(items).toFixed(2);
  $("reorder").innerHTML = "";
  const list = reorderList(items);
  if (list.length === 0) $("reorder").innerHTML = "<li>Nothing to reorder.</li>";
  for (const r of list) { const li = document.createElement("li"); li.textContent = r.order + " × " + r.name + " (" + r.sku + ")"; $("reorder").append(li); }
  $("receive").disabled = list.length === 0;
}

$("adjust-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const d = parseDelta($("delta").value);
  if (!d.ok) { $("adjust-msg").textContent = d.error; return; }
  const r = adjustStock(items, $("sku").value, d.value);
  $("adjust-msg").textContent = r.ok ? "Updated " + $("sku").value.trim().toUpperCase() + "." : r.error;
  if (r.ok) { items = r.items; render(); }
});

$("receive").addEventListener("click", () => {
  const r = receiveShipment(items, reorderList(items).map(({ sku, order }) => ({ sku, qty: order })));
  $("adjust-msg").textContent = r.ok ? "Shipment received." : r.error;
  if (r.ok) { items = r.items; render(); }
});
render();
''')],
 tests=[
  dict(stage=1, name="Find by SKU, ignoring capitals", kind="value", expr="[findItem(ITEMS, 'mug-01').name, findItem(ITEMS, 'XYZ') === undefined]", expect=["Ceramic mug", True]),
  dict(stage=1, name="A sale reduces stock in a new snapshot", kind="value", expr="(() => { const r = adjustStock(ITEMS, 'MUG-01', -3); return [r.ok, findItem(r.items, 'MUG-01').qty, ITEMS[2].qty, r.items === ITEMS]; })()", expect=[True, 12, 15, False]),
  dict(stage=1, name="Unchanged items are reused, the changed one is new", kind="value", expr="(() => { const r = adjustStock(ITEMS, 'MUG-01', -3); return [r.items[0] === ITEMS[0], r.items[2] === ITEMS[2]]; })()", expect=[True, False], hidden=True),
  dict(stage=1, name="Refusals", kind="value", expr="[adjustStock(ITEMS, 'POT-01', -5).error, adjustStock(ITEMS, 'NOPE', 1).error, adjustStock(ITEMS, 'POT-01', -2).ok]", expect=["Only 2 in stock.", "Unknown SKU.", True]),
  dict(stage=2, name="Stock value", kind="value", expr="stockValue(ITEMS)", expect=352),
  dict(stage=2, name="Low stock includes the reorder level itself", kind="value", expr="[lowStock(ITEMS).map((i) => i.sku), lowStock([{ qty: 5, reorderLevel: 5 }]).length]", expect=[["TEA-02", "POT-01"], 1]),
  dict(stage=2, name="Reorder list", kind="value", expr="reorderList(ITEMS)", expect=[{"sku": "TEA-02", "name": "Black tea (100 g)", "order": 30}, {"sku": "POT-01", "name": "Glass teapot", "order": 6}]),
  dict(stage=3, name="Receiving a shipment", kind="value", expr="(() => { const r = receiveShipment(ITEMS, [{ sku: 'TEA-02', qty: 30 }, { sku: 'POT-01', qty: 6 }]); return [r.ok, reorderList(r.items).length, findItem(r.items, 'TEA-02').qty]; })()", expect=[True, 0, 38]),
  dict(stage=3, name="A bad line cancels the whole shipment", kind="value", expr="[receiveShipment(ITEMS, [{ sku: 'TEA-02', qty: 30 }, { sku: 'BAD', qty: 1 }]).error, receiveShipment(ITEMS, [{ sku: 'TEA-02', qty: 0 }]).error]", expect=["BAD: Unknown SKU.", "Quantities must be greater than 0."]),
  dict(stage=3, name="Parsing the change", kind="value", expr="[parseDelta('-3'), parseDelta('0').ok, parseDelta('1.5').ok, parseDelta('').ok]", expect=[{"ok": True, "value": -3}, False, False, False]),
 ],
 ui=[
  dict(stage=3, name="Acceptance: value and reorder list", kind="check", code="return document.querySelector('#value').textContent === '$352.00' && document.querySelectorAll('#reorder li').length === 2", expectText="$352.00 and two reorder lines"),
  dict(stage=3, name="Acceptance: selling 3 mugs", kind="check", code="document.querySelector('#adjust-form').requestSubmit(); return document.querySelector('#adjust-msg').textContent === 'Updated MUG-01.' && document.querySelector('#rows tr:nth-child(3) td:nth-child(3)').textContent === '12'", expectText="mugs 15 → 12"),
  dict(stage=3, name="Acceptance: selling too many teapots is refused", kind="check", code="document.querySelector('#sku').value = 'pot-01'; document.querySelector('#delta').value = '-5'; document.querySelector('#adjust-form').requestSubmit(); return document.querySelector('#adjust-msg').textContent === 'Only 2 in stock.'", expectText="'Only 2 in stock.'"),
  dict(stage=3, name="Acceptance: receiving the shipment clears the reorder list", kind="check", code="document.querySelector('#receive').click(); return document.querySelector('#reorder').textContent === 'Nothing to reorder.' && document.querySelector('#receive').disabled", expectText="'Nothing to reorder.'"),
 ],
 stages=[
  dict(n=1, slug="find-and-adjust", title="Find and adjust", lessons=["lesson-028", "lesson-039", "lesson-042"], goal="Change stock without mutating anything.", concepts=["find", "map with a replaced item", "spread copies", "result objects"],
       steps=["Discover the problem: stock changes must be safe and traceable.", "Implement findItem.", "Implement adjustStock returning { ok, items } or { ok, error }.", "Run the tests, including the hidden one about reusing unchanged items."]),
  dict(n=2, slug="value-and-reorder", title="Value and reorder", lessons=["lesson-034", "lesson-033", "lesson-041"], goal="Value the stock and build the reorder list.", concepts=["reduce", "filter", "destructuring in map"],
       steps=["Implement stockValue.", "Implement lowStock and reorderList.", "Press Run App and check the table."]),
  dict(n=3, slug="shipments", title="Shipments and validation", lessons=["lesson-029", "lesson-040", "lesson-046"], goal="Receive several lines at once, all or nothing.", concepts=["loops over objects", "early return", "validation", "acceptance tests"],
       steps=["Implement receiveShipment by reusing adjustStock.", "Implement parseDelta.", "Run the logic and acceptance tests.", "Try an extension challenge."]),
 ],
 troubleshooting=[("Undo is impossible because the old snapshot changed too.", "adjustStock must copy the item ({ ...i, qty }) instead of setting i.qty."), ("A shipment with a bad SKU half-applies.", "Work on a local current variable and only return it if every line succeeds."), ("The stock value has many decimals.", "Round to cents.")],
 extensions=["Keep a history array of snapshots and add an Undo button.", "Add a supplier to each item and group the reorder list by supplier.", "Show the value of each item as a percentage of the total."],
 prompts=prompts("Inventory Management System", "explain why returning a new snapshot makes undo possible.", "check adjustStock and receiveShipment for partial updates or mutation.", "add undo with a history of snapshots."),
 sampleData={"shipment.json": [{"sku": "TEA-02", "qty": 30}, {"sku": "POT-01", "qty": 6}]},
)
