"""Level 5 projects 46–50 (50 is the Level 5 capstone): a repository over a JSON database, a tested cart
service, secure forms, performance diagnostics and a complete API with its client. Built with project_kit."""
import json as _json
from project_kit import sec, prompts
from projects_l5a import SCOPE5, MEMORY_FS, TERM_CSS, term_html, term_app, run_ui, cli_js, LAST, SCREEN, console_html, CONSOLE_CSS, console_app, send_ui, SERVER_JS, STATUS_TEXT_JS

# ---------------------------------------------------------------- Project 46
P46 = dict(
 number=46, level=5, appTitle="Database-Backed Contact Manager", logicFile="contacts.js", dataFile="memory-fs.js", data=MEMORY_FS, dataGlobal=True,
 logicIntro="contacts in layers: validation, a small JSON-file database, a repository that knows the queries and a service that holds the rules.",
 appIntro="the browser terminal (provided).",
 summary="A contact manager built the way back-end services are: validation, a JSON-file database with read-modify-write updates, a repository for the queries and a service for the business rules (no duplicate emails), driven from the command line.",
 problem="When storage code, rules and command handling are mixed together, changing the database means rewriting everything. Layering fixes that: the database layer only reads and writes, the repository knows how to find contacts, and the service decides what is allowed. Each layer is passed the one below it, so tests can swap any of them.",
 scope=SCOPE5,
 requirements=["A contact has a name (2–60 characters), an email (stored in lower case) and an optional phone of 7–15 digits.", "contacts.json holds { contacts, nextId }; a missing file is an empty database.", "The repository lists contacts by name, finds by email, searches name and email, inserts with the next id and removes by id.", "The service refuses a second contact with the same email (ignoring case).", "Commands: add \"Name\" email [phone], list, find <text>, remove <id>, help; failures exit with code 1."],
 userStories=["As a user, I want to keep contacts in a file I can back up.", "As a user, I want to be stopped from adding the same person twice.", "As a developer, I want to replace the JSON file with a real database without touching the rules."],
 acceptance=["add \"Dana Lee\" DANA@example.com prints 'Added #3 Dana Lee <dana@example.com>'.", "Adding ada@example.com again prints 'A contact with that email already exists.'", "find example prints every contact; find ben prints one."],
 layers=[{"name": "Entry point", "file": "cli.js", "role": "Passes node:fs/promises. Provided."}, {"name": "Validation", "file": "contacts.js", "role": "validateContact. Your work."}, {"name": "Database", "file": "contacts.js", "role": "createJsonDb(fs, file): read, write, update. Your work."}, {"name": "Repository", "file": "contacts.js", "role": "createContactRepo(db): queries. Your work."}, {"name": "Service", "file": "contacts.js", "role": "createContactService(repo): rules. Your work."}, {"name": "Browser terminal", "file": "index.html + app.js", "role": "Provided."}],
 flow="add → service.add(input) → validateContact → repo.findByEmail → repo.insert → db.update(read → change → write contacts.json)",
 html=term_html("Contacts", "Add, list, find and remove contacts stored in contacts.json.", ['add "Dana Lee" DANA@example.com "+1 555 0142"', "list", "find ben", "add \"Ada Again\" ada@example.com", "remove 2", "help"]),
 css=TERM_CSS,
 logic=[
  sec(1, "trim the name (2–60), lower-case the email and check /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/, phone optional with 7–15 digits once spaces, +, -, ( and ) are removed; return { ok, value } or { ok: false, errors: [messages] }", r'''
// Checks and cleans contact data.
function validateContact({ name = "", email = "", phone = "" }) {
  const errors = [];
  const n = String(name).trim();
  const e = String(email).trim().toLowerCase();
  const p = String(phone).trim();
  if (n.length < 2 || n.length > 60) errors.push("Name must be 2–60 characters.");
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e)) errors.push("Email must look like name@example.com.");
  const digits = p.replace(/[\s+()-]/g, "");
  if (p && !/^\d{7,15}$/.test(digits)) errors.push("Phone must have 7–15 digits.");
  return errors.length ? { ok: false, errors } : { ok: true, value: { name: n, email: e, phone: p } };
}
''', ret='{ ok: false, errors: ["Not written yet."] }'),
  sec(2, "read(): JSON.parse the file, or { contacts: [], nextId: 1 } on ENOENT; write(data): pretty JSON + newline; update(change): read, let change() return the new data and a result, write, return the result", r'''
// A tiny database stored in one JSON file.
function createJsonDb(fs, file) {
  const read = async () => {
    try {
      return JSON.parse(await fs.readFile(file, "utf8"));
    } catch (e) {
      if (e.code === "ENOENT") return { contacts: [], nextId: 1 };
      throw new Error(file + " is not valid JSON.");
    }
  };
  const write = (data) => fs.writeFile(file, JSON.stringify(data, null, 2) + "\n");
  return {
    read,
    write,
    async update(change) {
      const { data, result } = change(await read());
      await write(data);
      return result;
    },
  };
}
''', ret="{ read: async () => ({ contacts: [], nextId: 1 }), write: async () => {}, update: async () => null }"),
  sec(2, "all() sorted by name; findByEmail(email); search(text) on name or email ignoring case; insert(contact) gives it nextId; remove(id) returns the removed contact or null", r'''
// The queries the rest of the app needs, in one place.
function createContactRepo(db) {
  return {
    async all() {
      const { contacts } = await db.read();
      return [...contacts].sort((a, b) => a.name.localeCompare(b.name));
    },
    async findByEmail(email) {
      const { contacts } = await db.read();
      return contacts.find((c) => c.email === email.toLowerCase()) || null;
    },
    async search(text) {
      const t = text.toLowerCase();
      return (await this.all()).filter((c) => c.name.toLowerCase().includes(t) || c.email.includes(t));
    },
    insert(contact) {
      return db.update((data) => {
        const saved = { id: data.nextId, ...contact };
        return { data: { contacts: [...data.contacts, saved], nextId: data.nextId + 1 }, result: saved };
      });
    },
    remove(id) {
      return db.update((data) => {
        const found = data.contacts.find((c) => c.id === id) || null;
        return { data: { ...data, contacts: data.contacts.filter((c) => c.id !== id) }, result: found };
      });
    },
  };
}
''', ret="null"),
  sec(3, "add(input): validate, refuse an existing email ('A contact with that email already exists.'), insert; returns { ok, contact } or { ok: false, errors }", r'''
// The business rules.
function createContactService(repo) {
  return {
    async add(input) {
      const v = validateContact(input);
      if (!v.ok) return v;
      if (await repo.findByEmail(v.value.email)) return { ok: false, errors: ["A contact with that email already exists."] };
      return { ok: true, contact: await repo.insert(v.value) };
    },
  };
}
''', ret='{ add: async () => ({ ok: false, errors: ["Not written yet."] }) }'),
  sec(3, "build db → repo → service; commands add \"Name\" email [phone], list, find <text>, remove <id>, help; lines look like '#1 Ada Park <ada@example.com> +1 555 0100'", r'''
// Runs one command against contacts.json.
async function runCli(args, { fs, file = "contacts.json" }) {
  const repo = createContactRepo(createJsonDb(fs, file));
  const service = createContactService(repo);
  const line = (c) => "#" + c.id + " " + c.name + " <" + c.email + ">" + (c.phone ? " " + c.phone : "");
  const [command = "help", ...rest] = args;
  if (command === "add") {
    const [name, email, phone] = rest;
    const r = await service.add({ name, email, phone });
    return r.ok ? { output: ["Added " + line(r.contact)], code: 0 } : { output: r.errors, code: 1 };
  }
  if (command === "list" || command === "find") {
    const list = command === "list" ? await repo.all() : await repo.search(rest.join(" "));
    return { output: list.length ? list.map(line) : ["No contacts found."], code: 0 };
  }
  if (command === "remove") {
    const gone = await repo.remove(Number(rest[0]));
    return gone ? { output: ["Removed " + line(gone)], code: 0 } : { output: ["No contact #" + rest[0]], code: 1 };
  }
  if (command === "help") return { output: ["Commands:", '  add "Name" email [phone]', "  list", "  find <text>", "  remove <id>"], code: 0 };
  return { output: ["Unknown command: " + command + ". Try help."], code: 1 };
}
''', ret='{ output: ["runCli is not written yet."], code: 1 }'),
 ],
 app=term_app('''
// The in-memory disk starts with two fictional contacts.
const disk = memoryFs({ "contacts.json": JSON.stringify({ contacts: [{ id: 1, name: "Ada Park", email: "ada@example.com", phone: "+1 555 0100" }, { id: 2, name: "Ben Ito", email: "ben@example.com", phone: "" }], nextId: 3 }, null, 2) + "\\n" });
const execute = (args) => runCli(args, { fs: disk });
'''),
 extra={"cli.js": cli_js("contacts.js")},
 tests=[
  dict(stage=1, name="Valid contacts are cleaned", kind="value", expr="validateContact({ name: '  Dana Lee ', email: 'DANA@Example.com ', phone: '+1 (555) 014-2' })", expect={"ok": True, "value": {"name": "Dana Lee", "email": "dana@example.com", "phone": "+1 (555) 014-2"}}),
  dict(stage=1, name="Every problem is reported", kind="value", expr="[validateContact({ name: 'A', email: 'nope', phone: '12' }).errors, validateContact({ name: 'Bo', email: 'bo@x.io' }).ok]", expect=[["Name must be 2–60 characters.", "Email must look like name@example.com.", "Phone must have 7–15 digits."], True]),
  dict(stage=2, name="The JSON database", kind="value", expr="(async () => { const fs = memoryFs(); const db = createJsonDb(fs, 'c.json'); const empty = await db.read(); const r = await db.update((d) => ({ data: { ...d, nextId: 9 }, result: 'ok' })); let err = ''; try { await createJsonDb(memoryFs({ 'b.json': '{' }), 'b.json').read(); } catch (e) { err = e.message; } return [empty, r, JSON.parse(fs.snapshot()['c.json']).nextId, err]; })()", expect=[{"contacts": [], "nextId": 1}, "ok", 9, "b.json is not valid JSON."]),
  dict(stage=2, name="The repository", kind="value", expr="(async () => { const repo = createContactRepo(createJsonDb(memoryFs(), 'c.json')); await repo.insert({ name: 'Zoe', email: 'z@x.io' }); await repo.insert({ name: 'Ada', email: 'a@x.io' }); const all = (await repo.all()).map((c) => c.id + c.name); const found = await repo.findByEmail('A@X.io'); const hits = (await repo.search('ZO')).length; const gone = await repo.remove(1); return [all, found.name, hits, gone.name, await repo.remove(1)]; })()", expect=[["2Ada", "1Zoe"], "Ada", 1, "Zoe", None]),
  dict(stage=3, name="The service refuses duplicates", kind="value", expr="(async () => { const s = createContactService(createContactRepo(createJsonDb(memoryFs(), 'c.json'))); const a = await s.add({ name: 'Ada Park', email: 'ada@example.com' }); const b = await s.add({ name: 'Ada P', email: 'ADA@example.com' }); return [a.contact.id, b]; })()", expect=[1, {"ok": False, "errors": ["A contact with that email already exists."]}]),
  dict(stage=3, name="The command line", kind="value", expr="(async () => { const fs = memoryFs(); const run = async (a) => (await runCli(a, { fs })); const a = await run(['add', 'Dana Lee', 'DANA@example.com']); const l = await run(['list']); const r = await run(['remove', '7']); return [a.output, l.output, r]; })()", expect=[["Added #1 Dana Lee <dana@example.com>"], ["#1 Dana Lee <dana@example.com>"], {"output": ["No contact #7"], "code": 1}]),
 ],
 ui=[
  dict(stage=1, name="The database file is listed", kind="check", code="return document.querySelector('#files').textContent.includes('── contacts.json')", expectText="contacts.json listed"),
  dict(stage=3, name="Adding a contact", kind="check", code=run_ui('add "Dana Lee" DANA@example.com "+1 555 0142"') + "return " + LAST + " === 'Added #3 Dana Lee <dana@example.com> +1 555 0142' && document.querySelector('#files').textContent.includes('\"nextId\": 4')", expectText="'Added #3 Dana Lee…', nextId 4"),
  dict(stage=3, name="Duplicates are refused", kind="check", code=run_ui('add "Ada Again" ada@example.com') + "return " + LAST + " === 'A contact with that email already exists.'", expectText="duplicate refused"),
  dict(stage=3, name="find and list", kind="check", code=run_ui("find ben") + "const found = " + LAST + "; " + run_ui("list") + "const lines = [...document.querySelectorAll('#screen div')].slice(-3).map((d) => d.textContent); return found === '#2 Ben Ito <ben@example.com>' && lines[0].startsWith('#1 Ada Park') && lines[2].startsWith('#3 Dana Lee')", expectText="find ben → 1 line; list sorted by name"),
 ],
 stages=[
  dict(n=1, slug="validation", title="Validate contacts", lessons=["lesson-121", "lesson-116"], goal="Check and clean contact data before it is stored.", concepts=["normalizing data", "collecting every error", "regular expressions"],
       steps=["Implement validateContact.", "Run the tests."]),
  dict(n=2, slug="database-and-repository", title="Database and repository", lessons=["lesson-114", "lesson-133"], goal="Store contacts in a JSON file and put every query in a repository.", concepts=["read-modify-write", "the repository pattern", "passing the layer below in"],
       steps=["Implement createJsonDb.", "Implement createContactRepo.", "Run the tests."]),
  dict(n=3, slug="service-and-cli", title="Service and commands", lessons=["lesson-133", "lesson-134", "lesson-110"], goal="Add the business rules and the commands.", concepts=["service layer", "dependency injection", "exit codes"],
       steps=["Implement createContactService and runCli.", "Add and find contacts in the browser terminal.", "Run node cli.js list on your computer.", "Run all the tests."]),
 ],
 troubleshooting=[("Two quick adds lose one contact.", "Use db.update so each change reads the latest file before writing."), ("ADA@example.com slips past the duplicate check.", "Store and compare emails in lower case."), ("The service reads the file itself.", "Only the database layer touches fs; the service talks to the repository.")],
 extensions=["Add an edit <id> command that re-validates.", "Swap createJsonDb for SQLite (node:sqlite) without changing the service.", "Export contacts to CSV."],
 prompts=prompts("Database-Backed Contact Manager", "explain what each layer (db, repository, service) is responsible for in my code.", "check my db.update for lost updates.", "replace the JSON database with SQLite behind the same repository."),
 sampleData={"contacts.json": {"contacts": [{"id": 1, "name": "Ada Park", "email": "ada@example.com", "phone": "+1 555 0100"}], "nextId": 2}},
 note="Runs in Node.js 18 or later: `node cli.js add \"Dana Lee\" dana@example.com`.",
 demo="document.querySelector('[data-run=\"list\"]').click();",
)

# ---------------------------------------------------------------- Project 47
P47 = dict(
 number=47, level=5, appTitle="Tested Shopping Cart Service", logicFile="cart.js", dataFile="memory-fs.js", data=MEMORY_FS, dataGlobal=True,
 logicIntro="a shopping cart service designed for testing: money in cents, a catalog and a clock that are passed in, and pure pricing rules.",
 appIntro="the browser terminal (provided).",
 summary="A cart service built test-first: prices in whole cents, discount codes with minimums and expiry dates, tax, stock checks against a catalog that tests replace with a fake, and a clock that tests control. The command line keeps the cart in cart.json.",
 problem="Shopping carts are where small mistakes cost real money: floating-point totals, expired codes that still work, discounts larger than the order, quantities beyond the stock. The way to be sure is tests, and tests need control: money as integers, the catalog passed in so it can be faked and counted, and the date passed in so expiry can be tested today.",
 scope=SCOPE5,
 requirements=["All money is integer cents; format as $12.50.", "Codes: SAVE10 (10% off, expires 2026-12-31), FIVEOFF ($5 off orders of $20 or more), FREESHIP (shipping free); unknown and expired codes give clear messages; a discount never exceeds the subtotal.", "Shipping is $4.99 below $50 and free from $50.", "Tax is 13% of the discounted subtotal, rounded to the nearest cent.", "Adding checks the catalog: unknown product, quantity 1–20, not more than the stock.", "Commands: products, add <id> <qty>, remove <id>, show, checkout [--code CODE] [--date YYYY-MM-DD]."],
 userStories=["As a shopper, I want totals that are always right to the cent.", "As a marketer, I want codes to stop working when they expire.", "As a developer, I want to test the cart without a real database or today's date."],
 acceptance=["2 desk lamps and 3 notebooks show a subtotal of $63.48 and free shipping.", "checkout --code SAVE10 --date 2027-01-05 prints 'Code SAVE10 expired on 2026-12-31.'", "A fake catalog proves the cart looks each product up once per add."],
 layers=[{"name": "Entry point", "file": "cli.js", "role": "Passes node:fs/promises. Provided."}, {"name": "Pricing", "file": "cart.js", "role": "formatCents, priceCode, totals. Your work."}, {"name": "Cart service", "file": "cart.js", "role": "createCart({ catalog }) with injected dependencies. Your work."}, {"name": "Browser terminal", "file": "index.html + app.js", "role": "Provided."}],
 flow="add → cart.add(id, qty) → catalog.get(id) → checks → items · checkout → totals(items, { code, today }) → priceCode → shipping → tax → receipt",
 html=term_html("Cart Service", "Fill a cart and check out with discount codes.", ["products", "add 1 2", "add 2 3", "show", "checkout --code SAVE10", "checkout --code SAVE10 --date 2027-01-05", "add 3 1"]),
 css=TERM_CSS,
 logic=[
  sec(0, "", r'''
// Fictional catalog (prices in cents).
const PRODUCTS = [
  { id: 1, name: "Desk lamp", price: 2499, stock: 12 },
  { id: 2, name: "Notebook", price: 450, stock: 40 },
  { id: 3, name: "Water bottle", price: 1200, stock: 0 },
  { id: 4, name: "Gel pens", price: 325, stock: 25 },
];
const CODES = {
  SAVE10: { type: "percent", value: 10, expires: "2026-12-31" },
  FIVEOFF: { type: "fixed", value: 500, min: 2000 },
  FREESHIP: { type: "shipping" },
};
const SHIPPING = 499;
const FREE_SHIPPING_FROM = 5000;
const TAX_RATE = 0.13;
// A catalog backed by an array. Tests pass their own fake with the same get(id) method.
const createCatalog = (products) => ({ async get(id) { return products.find((p) => p.id === id) || null; } });
'''),
  sec(1, "'$' + dollars + '.' + two-digit cents (negative amounts start with -$)", r'''
// 1250 → "$12.50"
function formatCents(cents) {
  const sign = cents < 0 ? "-" : "";
  const abs = Math.abs(cents);
  return sign + "$" + Math.floor(abs / 100) + "." + String(abs % 100).padStart(2, "0");
}
''', ret='"$0.00"'),
  sec(1, "no code → { ok: true, discount: 0, freeShipping: false }; unknown → 'Unknown code: X'; expired (today > expires) → 'Code X expired on <date>.'; below min → 'X needs a subtotal of $20.00.'; percent → rounded share; fixed → value; never more than the subtotal; shipping → freeShipping", r'''
// What a code is worth for this subtotal on this day.
function priceCode(code, subtotal, today, codes = CODES) {
  if (!code) return { ok: true, discount: 0, freeShipping: false };
  const key = code.toUpperCase();
  const rule = codes[key];
  if (!rule) return { ok: false, error: "Unknown code: " + code };
  if (rule.expires && today > rule.expires) return { ok: false, error: "Code " + key + " expired on " + rule.expires + "." };
  if (rule.min && subtotal < rule.min) return { ok: false, error: key + " needs a subtotal of " + formatCents(rule.min) + "." };
  if (rule.type === "shipping") return { ok: true, discount: 0, freeShipping: true };
  const raw = rule.type === "percent" ? Math.round((subtotal * rule.value) / 100) : rule.value;
  return { ok: true, discount: Math.min(raw, subtotal), freeShipping: false };
}
''', ret='{ ok: true, discount: 0, freeShipping: false }'),
  sec(2, "items is a private array of { id, name, price, qty }; add(id, qty) awaits catalog.get(id) and checks: whole qty 1–20, product exists, total qty <= stock; remove(id); list() returns copies; subtotal()", r'''
// A cart that gets products from the catalog it is given.
function createCart({ catalog }) {
  let items = [];
  return {
    async add(id, qty) {
      if (!Number.isInteger(qty) || qty < 1 || qty > 20) return { ok: false, error: "Quantity must be a whole number from 1 to 20." };
      const product = await catalog.get(id);
      if (!product) return { ok: false, error: "No product with id " + id + "." };
      const inCart = items.find((i) => i.id === id);
      const wanted = qty + (inCart ? inCart.qty : 0);
      if (wanted > product.stock) return { ok: false, error: "Only " + product.stock + " " + product.name + " in stock." };
      items = inCart ? items.map((i) => (i.id === id ? { ...i, qty: wanted } : i)) : [...items, { id, name: product.name, price: product.price, qty }];
      return { ok: true, qty: wanted };
    },
    remove(id) {
      const before = items.length;
      items = items.filter((i) => i.id !== id);
      return items.length < before;
    },
    list() {
      return items.map((i) => ({ ...i }));
    },
    subtotal() {
      return items.reduce((s, i) => s + i.price * i.qty, 0);
    },
    load(saved) {
      items = saved.map((i) => ({ ...i }));
    },
  };
}
''', ret="{ add: async () => ({ ok: false, error: \"Not written yet.\" }), remove: () => false, list: () => [], subtotal: () => 0, load: () => {} }"),
  sec(3, "subtotal; priceCode (stop on error); shipping 0 when the code frees it or the discounted subtotal >= FREE_SHIPPING_FROM, otherwise SHIPPING; tax = round((subtotal - discount) × TAX_RATE); total", r'''
// The receipt numbers, all in cents.
function totals(items, { code, today }) {
  const subtotal = items.reduce((s, i) => s + i.price * i.qty, 0);
  const c = priceCode(code, subtotal, today);
  if (!c.ok) return c;
  const net = subtotal - c.discount;
  const shipping = c.freeShipping || net >= FREE_SHIPPING_FROM || subtotal === 0 ? 0 : SHIPPING;
  const tax = Math.round(net * TAX_RATE);
  return { ok: true, subtotal, discount: c.discount, shipping, tax, total: net + shipping + tax };
}
''', ret='{ ok: false, error: "Not written yet." }'),
  sec(3, "cart.json holds the items; commands products, add <id> <qty>, remove <id>, show, checkout [--code C] [--date D]; today defaults to the date passed in", r'''
// Runs one command. today is passed in so tests (and you) can pick the date.
async function runCli(args, { fs, catalog = createCatalog(PRODUCTS), today = new Date().toISOString().slice(0, 10) }) {
  const cart = createCart({ catalog });
  try {
    cart.load(JSON.parse(await fs.readFile("cart.json", "utf8")));
  } catch (e) {
    cart.load([]);
  }
  const save = () => fs.writeFile("cart.json", JSON.stringify(cart.list(), null, 2) + "\n");
  const opt = (name) => (args.includes("--" + name) ? args[args.indexOf("--" + name) + 1] : undefined);
  const [command = "help", a, b] = args;
  const line = (i) => i.qty + " × " + i.name + " @ " + formatCents(i.price) + " = " + formatCents(i.price * i.qty);
  if (command === "products") return { output: PRODUCTS.map((p) => p.id + " " + p.name + " " + formatCents(p.price) + (p.stock ? " (" + p.stock + " in stock)" : " (sold out)")), code: 0 };
  if (command === "add") {
    const r = await cart.add(Number(a), Number(b));
    if (!r.ok) return { output: [r.error], code: 1 };
    await save();
    return { output: ["Cart: " + cart.list().length + " lines, subtotal " + formatCents(cart.subtotal())], code: 0 };
  }
  if (command === "remove") {
    if (!cart.remove(Number(a))) return { output: ["Product " + a + " is not in the cart."], code: 1 };
    await save();
    return { output: ["Removed product " + a + "."], code: 0 };
  }
  if (command === "show" || command === "checkout") {
    if (cart.list().length === 0) return { output: ["The cart is empty."], code: command === "checkout" ? 1 : 0 };
    const t = totals(cart.list(), { code: opt("code"), today: opt("date") || today });
    if (!t.ok) return { output: [t.error], code: 1 };
    const out = [...cart.list().map(line), "Subtotal " + formatCents(t.subtotal)];
    if (t.discount) out.push("Discount -" + formatCents(t.discount));
    out.push("Shipping " + (t.shipping ? formatCents(t.shipping) : "free"), "Tax " + formatCents(t.tax), "Total " + formatCents(t.total));
    return { output: out, code: 0 };
  }
  return { output: ["Commands: products, add <id> <qty>, remove <id>, show, checkout [--code CODE] [--date YYYY-MM-DD]"], code: command === "help" ? 0 : 1 };
}
''', ret='{ output: ["runCli is not written yet."], code: 1 }'),
 ],
 app=term_app('''
// The in-memory disk starts with an empty cart. The date is fixed so the examples always agree.
const disk = memoryFs({});
const execute = (args) => runCli(args, { fs: disk, today: "2026-03-10" });
'''),
 extra={"cli.js": cli_js("cart.js")},
 tests=[
  dict(stage=1, name="Formatting cents", kind="value", expr="[formatCents(1250), formatCents(5), formatCents(0), formatCents(-499), formatCents(123456)]", expect=["$12.50", "$0.05", "$0.00", "-$4.99", "$1234.56"]),
  dict(stage=1, name="Codes", kind="value", expr="[priceCode('save10', 6348, '2026-03-10'), priceCode('SAVE10', 6348, '2027-01-05').error, priceCode('FIVEOFF', 1999, '2026-03-10').error, priceCode('FIVEOFF', 2000, '2026-03-10').discount, priceCode('FREESHIP', 100, '2026-03-10').freeShipping, priceCode('BOGUS', 100, '2026-03-10').error, priceCode(undefined, 100, 'x').discount]", expect=[{"ok": True, "discount": 635, "freeShipping": False}, "Code SAVE10 expired on 2026-12-31.", "FIVEOFF needs a subtotal of $20.00.", 500, True, "Unknown code: BOGUS", 0]),
  dict(stage=1, name="A discount never exceeds the subtotal", kind="value", expr="priceCode('X', 300, '2026-01-01', { X: { type: 'fixed', value: 500 } }).discount", expect=300),
  dict(stage=2, name="Adding checks the catalog (with a fake)", kind="value", expr="(async () => { const calls = []; const fake = { async get(id) { calls.push(id); return id === 7 ? { id: 7, name: 'Mug', price: 800, stock: 3 } : null; } }; const cart = createCart({ catalog: fake }); const a = await cart.add(7, 2); const b = await cart.add(7, 2); const c = await cart.add(9, 1); const d = await cart.add(7, 0); return [a, b.error, c.error, d.error, calls, cart.subtotal()]; })()", expect=[{"ok": True, "qty": 2}, "Only 3 Mug in stock.", "No product with id 9.", "Quantity must be a whole number from 1 to 20.", [7, 7, 9], 1600]),
  dict(stage=2, name="list returns copies", kind="value", expr="(async () => { const cart = createCart({ catalog: createCatalog(PRODUCTS) }); await cart.add(2, 1); cart.list()[0].qty = 99; return [cart.list()[0].qty, cart.remove(2), cart.remove(2)]; })()", expect=[1, True, False]),
  dict(stage=3, name="Totals with tax and shipping", kind="value", expr="[totals([{ price: 2499, qty: 2 }, { price: 450, qty: 3 }], { today: '2026-03-10' }), totals([{ price: 2499, qty: 2 }, { price: 450, qty: 3 }], { code: 'SAVE10', today: '2026-03-10' }), totals([{ price: 450, qty: 2 }], { today: '2026-03-10' }).shipping]", expect=[{"ok": True, "subtotal": 6348, "discount": 0, "shipping": 0, "tax": 825, "total": 7173}, {"ok": True, "subtotal": 6348, "discount": 635, "shipping": 0, "tax": 743, "total": 6456}, 499]),
  dict(stage=3, name="The command line with a fixed date", kind="value", expr="(async () => { const fs = memoryFs(); const run = (a) => runCli(a, { fs, today: '2027-01-05' }); await run(['add', '1', '2']); const exp = await run(['checkout', '--code', 'SAVE10']); const ok = await run(['checkout', '--code', 'SAVE10', '--date', '2026-12-31']); return [exp, ok.output.slice(-4)]; })()", expect=[{"output": ["Code SAVE10 expired on 2026-12-31."], "code": 1}, ["Discount -$5.00", "Shipping $4.99", "Tax $5.85", "Total $55.82"]]),
 ],
 ui=[
  dict(stage=1, name="The terminal starts with an empty disk", kind="check", code="return document.querySelector('#files').textContent === '(no files)'", expectText="(no files)"),
  dict(stage=3, name="Filling the cart", kind="check", code=run_ui("add 1 2") + run_ui("add 2 3") + "return " + LAST + " === 'Cart: 2 lines, subtotal $63.48' && document.querySelector('#files').textContent.includes('── cart.json')", expectText="'Cart: 2 lines, subtotal $63.48'"),
  dict(stage=3, name="Checkout with a code", kind="check", code=run_ui("checkout --code SAVE10") + "const lines = [...document.querySelectorAll('#screen div')].slice(-5).map((d) => d.textContent); return lines.join('|') === 'Subtotal $63.48|Discount -$6.35|Shipping free|Tax $7.43|Total $64.56'", expectText="discount, free shipping, tax, total"),
  dict(stage=3, name="Expired codes and stock limits", kind="check", code=run_ui("checkout --code SAVE10 --date 2027-01-05") + "const expired = " + LAST + "; " + run_ui("add 3 1") + "return expired === 'Code SAVE10 expired on 2026-12-31.' && " + LAST + " === 'Only 0 Water bottle in stock.'", expectText="expired code and sold-out product refused"),
 ],
 stages=[
  dict(n=1, slug="pricing-rules", title="Pricing rules, test first", lessons=["lesson-118", "lesson-116"], goal="Write the money and discount rules with the tests leading.", concepts=["integer cents", "edge cases first", "passing today in"],
       steps=["Read the tests for formatCents and priceCode before writing code.", "Implement formatCents and priceCode until they pass.", "Run the tests."]),
  dict(n=2, slug="cart-with-fakes", title="A cart with an injected catalog", lessons=["lesson-119", "lesson-134"], goal="Add products through a catalog that tests can replace.", concepts=["fakes and spies", "dependency injection", "defensive copies"],
       steps=["Read how the stage 2 test builds a fake catalog and records calls.", "Implement createCart.", "Run the tests."]),
  dict(n=3, slug="checkout", title="Totals and checkout", lessons=["lesson-117", "lesson-120"], goal="Compute tax, shipping and totals and run the whole flow from the command line.", concepts=["integration tests", "regression tests for money"],
       steps=["Implement totals and runCli.", "Fill a cart and check out in the browser terminal.", "Run node --test in the downloaded project.", "Run all the tests."]),
 ],
 troubleshooting=[("Totals are off by a cent.", "Keep cents as integers and round only when you take a percentage."), ("An expired code still works in tests.", "Pass today in; never call new Date() inside priceCode."), ("The fake catalog is never used.", "The cart must call the catalog it was given, not PRODUCTS directly.")],
 extensions=["Add a code that gives 20% off one product only.", "Write a regression test for a bug you introduce on purpose.", "Reserve stock while the item is in the cart."],
 prompts=prompts("Tested Shopping Cart Service", "explain why my cart uses cents and an injected clock.", "suggest edge cases my tests do not cover yet.", "add a product-specific discount code, tests first."),
 sampleData={"cart.json": [{"id": 1, "name": "Desk lamp", "price": 2499, "qty": 2}]},
 note="Runs in Node.js 18 or later: `node cli.js add 1 2` then `node cli.js checkout --code SAVE10`.",
 demo="document.querySelector('[data-run=\"add 1 2\"]').click();",
)

SCOPE5B = "Level 5 adds security, testing and performance, so you write both files: the logic file holds the rules (pure functions you can test in Node.js) and app.js applies them to the page."

# ---------------------------------------------------------------- Project 48
P48 = dict(
 number=48, level=5, appTitle="Secure Form Processing Application", logicFile="secure.js",
 logicIntro="form security rules: validation, password strength, safe text, rate limiting, CSRF tokens and redaction for logs. No page code.",
 appIntro="applies the rules to a sign-up form and a comment box, and shows a redacted log. You write this file.",
 summary="A sign-up form and comment box that handle hostile input safely: every field validated with an accessible message, a password strength meter that rejects common passwords, comments shown as text (never HTML), a rate limit on attempts, a CSRF token check and logs that never contain a password.",
 problem="Forms are the front door of an application, and attackers try every door. Input can contain script tags, passwords end up in logs, bots hammer the submit button and other sites try to post on a user's behalf. The defences are well known: validate everything, encode output, limit attempts, check a token that only your page knows, and redact secrets before logging.",
 scope=SCOPE5B,
 requirements=["Validate name (2–60), email, password (strength Good or better), matching confirmation and age (whole number 13–120), with a message per field linked by aria-describedby and aria-invalid.", "Password strength 0–4 from length ≥ 12, mixed case, a digit and a symbol; common passwords are 'Too common'.", "Comments are cleaned (control characters removed, at most two blank lines, 280 characters) and always shown with textContent; an escaped HTML view shows what encoding does.", "At most 3 attempts per minute: 'Too many attempts. Try again in n s.'", "A hidden CSRF token from crypto.getRandomValues must match, or 'This form has expired. Reload the page and try again.'", "The log shows the submission with passwords redacted and the email masked."],
 userStories=["As a user, I want to know exactly which field is wrong.", "As a security reviewer, I want no user input to become HTML.", "As an operator, I want logs I can share without leaking secrets."],
 acceptance=["'password' shows 'Too common'.", "A comment '<img src=x onerror=alert(1)>' appears as text and creates no image.", "The fourth attempt within a minute is refused.", "The log shows \"password\": \"[redacted]\" and \"email\": \"d***@example.com\"."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Sign-up form, strength meter, comment box, log."}, {"name": "Rules", "file": "secure.js", "role": "Validation, strength, cleaning, escaping, rate limit, tokens, redaction. Your work."}, {"name": "View and events", "file": "app.js", "role": "Field errors, meter, preview, submission flow, log. Your work."}],
 flow="Submit → limiter.attempt() → verifyToken(csrf) → validateSignup → field errors or welcome → log(redact(data)) · Comment input → cleanComment → textContent + escapeHtml view",
 html='''
<main class="app">
  <h1>Create an account</h1>
  <form id="signup" novalidate>
    <input type="hidden" id="csrf">
    <div class="field"><label for="name">Name</label><input id="name" autocomplete="name" aria-describedby="name-error"><p id="name-error" class="error"></p></div>
    <div class="field"><label for="email">Email</label><input id="email" type="email" autocomplete="email" aria-describedby="email-error"><p id="email-error" class="error"></p></div>
    <div class="field"><label for="password">Password</label><input id="password" type="password" autocomplete="new-password" aria-describedby="password-error strength"><meter id="strength-meter" min="0" max="4" value="0"></meter><p id="strength" class="small muted" aria-live="polite"></p><p id="password-error" class="error"></p></div>
    <div class="field"><label for="confirm">Confirm password</label><input id="confirm" type="password" autocomplete="new-password" aria-describedby="confirm-error"><p id="confirm-error" class="error"></p></div>
    <div class="field"><label for="age">Age</label><input id="age" inputmode="numeric" aria-describedby="age-error"><p id="age-error" class="error"></p></div>
    <button type="submit">Create account</button>
  </form>
  <p id="form-status" role="status"></p>
  <h2>Leave a comment</h2>
  <div class="field"><label for="comment">Comment</label><textarea id="comment" rows="3"></textarea></div>
  <p class="small muted">Preview (shown as text):</p>
  <div id="preview" class="preview"></div>
  <p class="small muted">The same comment escaped for HTML:</p>
  <pre id="escaped"></pre>
  <h2>Server log</h2>
  <pre id="log" aria-live="polite"></pre>
</main>
''',
 css="meter { width: 100%; }\n.preview { border: 1px solid #dde2ea; border-radius: 8px; padding: 8px; white-space: pre-wrap; min-height: 2em; }\npre { background: #f4f6fa; padding: 10px; border-radius: 8px; white-space: pre-wrap; word-break: break-all; }",
 logic=[
  sec(0, "", r'''
// A few of the passwords attackers try first (a real list has millions).
const COMMON_PASSWORDS = ["password", "123456", "12345678", "qwerty", "letmein", "iloveyou", "admin", "welcome"];
'''),
  sec(1, "replace & < > \" ' with &amp; &lt; &gt; &quot; &#39;", r'''
// Makes text safe to put inside HTML.
function escapeHtml(text) {
  return String(text).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
}
''', ret="text"),
  sec(1, "empty → score 0 'Empty'; common → 0 'Too common'; otherwise one point each for length ≥ 12, mixed case, a digit, a symbol; labels Weak, Weak, Fair, Good, Strong; tips for the missing points", r'''
// How strong a password is: { score 0–4, label, tips }.
function passwordStrength(pw) {
  if (!pw) return { score: 0, label: "Empty", tips: ["Enter a password."] };
  if (COMMON_PASSWORDS.includes(pw.toLowerCase())) return { score: 0, label: "Too common", tips: ["Attackers try this password first."] };
  const checks = [
    [pw.length >= 12, "Use at least 12 characters."],
    [/[a-z]/.test(pw) && /[A-Z]/.test(pw), "Mix lower and upper case."],
    [/\d/.test(pw), "Add a number."],
    [/[^A-Za-z0-9]/.test(pw), "Add a symbol."],
  ];
  const score = checks.filter(([ok]) => ok).length;
  return { score, label: ["Weak", "Weak", "Fair", "Good", "Strong"][score], tips: checks.filter(([ok]) => !ok).map(([, tip]) => tip) };
}
''', ret='{ score: 0, label: "", tips: [] }'),
  sec(1, "trim name and email; check each field and collect errors by field name; return { ok, errors, value }", r'''
// Validates the sign-up form. Returns { ok, errors: { field: message }, value }.
function validateSignup({ name = "", email = "", password = "", confirm = "", age = "" }) {
  const errors = {};
  const n = name.trim();
  const e = email.trim().toLowerCase();
  if (n === "") errors.name = "Enter your name.";
  else if (n.length < 2 || n.length > 60) errors.name = "Name must be 2–60 characters.";
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e)) errors.email = "Enter an email like name@example.com.";
  if (passwordStrength(password).score < 3) errors.password = "Choose a stronger password (at least Good).";
  if (confirm !== password || confirm === "") errors.confirm = "Passwords do not match.";
  const a = Number(age);
  if (!/^\d+$/.test(String(age).trim()) || a < 13 || a > 120) errors.age = "Age must be a whole number from 13 to 120.";
  return { ok: Object.keys(errors).length === 0, errors, value: { name: n, email: e, password, age: a } };
}
''', ret='{ ok: false, errors: {}, value: {} }'),
  sec(2, "remove control characters except line breaks and tabs, collapse 3+ line breaks to 2, trim, and cut to max characters ending with …", r'''
// Cleans a comment before it is stored or shown.
function cleanComment(text, max = 280) {
  const t = text.replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g, "").replace(/\r\n?/g, "\n").replace(/\n{3,}/g, "\n\n").trim();
  return t.length > max ? t.slice(0, max - 1) + "…" : t;
}
''', ret="text"),
  sec(2, "keep timestamps of recent attempts; attempt() drops ones older than windowMs; at the limit return { allowed: false, retryInMs } (until the oldest expires), otherwise record and allow", r'''
// Allows at most `limit` attempts per `windowMs`. now() is passed in for testing.
function createRateLimiter({ limit, windowMs, now = () => Date.now() }) {
  let hits = [];
  return {
    attempt() {
      const t = now();
      hits = hits.filter((h) => t - h < windowMs);
      if (hits.length >= limit) return { allowed: false, retryInMs: windowMs - (t - hits[0]) };
      hits.push(t);
      return { allowed: true, retryInMs: 0 };
    },
  };
}
''', ret="{ attempt: () => ({ allowed: true, retryInMs: 0 }) }"),
  sec(3, "bytes (an array of numbers 0–255) → two hex digits each", r'''
// A token from random bytes. The page passes crypto.getRandomValues(new Uint8Array(16)).
function makeToken(bytes) {
  return Array.from(bytes, (b) => b.toString(16).padStart(2, "0")).join("");
}
''', ret='""'),
  sec(3, "false unless both are non-empty strings of the same length; compare every character (do not stop early) and return true only when none differ", r'''
// Compares tokens without stopping at the first difference.
function verifyToken(sent, expected) {
  if (typeof sent !== "string" || typeof expected !== "string" || sent.length === 0 || sent.length !== expected.length) return false;
  let diff = 0;
  for (let i = 0; i < sent.length; i++) diff |= sent.charCodeAt(i) ^ expected.charCodeAt(i);
  return diff === 0;
}
''', ret="true"),
  sec(3, "a copy where password and confirm are '[redacted]' and the email keeps its first letter and domain: d***@example.com", r'''
// A copy of form data that is safe to log.
function redact(data) {
  const out = { ...data };
  for (const k of ["password", "confirm"]) if (k in out) out[k] = "[redacted]";
  if (typeof out.email === "string") out.email = out.email.replace(/^(.)[^@]*@/, "$1***@");
  return out;
}
''', ret="data"),
 ],
 app=[
  sec(0, "", '''
const $ = (id) => document.querySelector("#" + id);
const FIELDS = ["name", "email", "password", "confirm", "age"];
let limiter = createRateLimiter({ limit: 3, windowMs: 60000 });
const sessionToken = makeToken(crypto.getRandomValues(new Uint8Array(16)));
$("csrf").value = sessionToken;
// Adds a line to the server log.
function log(entry) {
  $("log").textContent += entry + "\\n";
}
'''),
  sec(1, "for each field: the message (or '') in #<field>-error and aria-invalid true/false on the input", '''
// Shows the errors next to their fields.
function showErrors(errors) {
  for (const f of FIELDS) {
    $(f + "-error").textContent = errors[f] || "";
    $(f).setAttribute("aria-invalid", String(Boolean(errors[f])));
  }
}
'''),
  sec(1, "on password input: set the meter value and '#strength' to '<label>' plus the first tip", '''
// Live password strength.
function bindStrength() {
  $("password").addEventListener("input", () => {
    const s = passwordStrength($("password").value);
    $("strength-meter").value = s.score;
    $("strength").textContent = s.label + (s.tips.length ? ": " + s.tips[0] : "");
  });
}
'''),
  sec(1, "submit: rate limit, token, validate, showErrors; focus the first invalid field; on success 'Welcome, <name>.' and log(JSON.stringify(redact(data)))", '''
// The submission flow.
function bindSubmit() {
  $("signup").addEventListener("submit", (event) => {
    event.preventDefault();
    const gate = limiter.attempt();
    if (!gate.allowed) {
      $("form-status").textContent = "Too many attempts. Try again in " + Math.ceil(gate.retryInMs / 1000) + " s.";
      return;
    }
    if (!verifyToken($("csrf").value, sessionToken)) {
      $("form-status").textContent = "This form has expired. Reload the page and try again.";
      log("Rejected: bad CSRF token");
      return;
    }
    const data = Object.fromEntries(FIELDS.map((f) => [f, $(f).value]));
    const r = validateSignup(data);
    showErrors(r.errors);
    if (!r.ok) {
      $("form-status").textContent = "Please fix " + Object.keys(r.errors).length + " field(s).";
      $(Object.keys(r.errors)[0]).focus();
      return;
    }
    $("form-status").textContent = "Welcome, " + r.value.name + ".";
    log(JSON.stringify(redact({ ...data, email: r.value.email })));
  });
}
'''),
  sec(2, "on #comment input: #preview.textContent = cleanComment(value); #escaped.textContent = escapeHtml(cleaned)", '''
// The comment preview: always text, never HTML.
function bindComment() {
  $("comment").addEventListener("input", () => {
    const clean = cleanComment($("comment").value);
    $("preview").textContent = clean;
    $("escaped").textContent = escapeHtml(clean);
  });
}
'''),
  sec(0, "", '''
bindStrength();
bindSubmit();
bindComment();
'''),
 ],
 tests=[
  dict(stage=1, name="Escaping HTML", kind="value", expr="escapeHtml('<a href=\"x\">Tom & Jerry\\'s</a>')", expect="&lt;a href=&quot;x&quot;&gt;Tom &amp; Jerry&#39;s&lt;/a&gt;"),
  dict(stage=1, name="Password strength", kind="value", expr="['', 'Password', 'longpassword12', 'Tr0ub4dor&3x!', 'short'].map((p) => passwordStrength(p).label + ':' + passwordStrength(p).score)", expect=["Empty:0", "Too common:0", "Fair:2", "Strong:4", "Weak:0"]),
  dict(stage=1, name="Validation by field", kind="value", expr="[validateSignup({}).errors, validateSignup({ name: ' Dana Lee ', email: 'DANA@example.com', password: 'Tr0ub4dor&3x!', confirm: 'Tr0ub4dor&3x!', age: '34' })]", expect=[{"name": "Enter your name.", "email": "Enter an email like name@example.com.", "password": "Choose a stronger password (at least Good).", "confirm": "Passwords do not match.", "age": "Age must be a whole number from 13 to 120."}, {"ok": True, "errors": {}, "value": {"name": "Dana Lee", "email": "dana@example.com", "password": "Tr0ub4dor&3x!", "age": 34}}]),
  dict(stage=2, name="Cleaning comments", kind="value", expr="[cleanComment('  hi\\u0000 there\\n\\n\\n\\nbye  '), cleanComment('x'.repeat(300)).length, cleanComment('abcdef', 4)]", expect=["hi there\n\nbye", 280, "abc…"]),
  dict(stage=2, name="Rate limiting with a fake clock", kind="value", expr="(() => { let t = 0; const l = createRateLimiter({ limit: 2, windowMs: 1000, now: () => t }); const a = [l.attempt().allowed, l.attempt().allowed]; t = 400; const blocked = l.attempt(); t = 1001; return [a, blocked, l.attempt().allowed]; })()", expect=[[True, True], {"allowed": False, "retryInMs": 600}, True]),
  dict(stage=3, name="Tokens", kind="value", expr="[makeToken([0, 15, 255]), verifyToken('abc', 'abc'), verifyToken('abd', 'abc'), verifyToken('ab', 'abc'), verifyToken('', ''), verifyToken(undefined, 'x')]", expect=["000fff", True, False, False, False, False]),
  dict(stage=3, name="Redaction for logs", kind="value", expr="(() => { const d = { name: 'Dana', email: 'dana@example.com', password: 'secret', confirm: 'secret' }; return [redact(d), d.password]; })()", expect=[{"name": "Dana", "email": "d***@example.com", "password": "[redacted]", "confirm": "[redacted]"}, "secret"]),
 ],
 ui=[
  dict(stage=1, name="Empty submit marks every field", kind="check", code="document.querySelector('#signup').requestSubmit(); return document.querySelector('#name-error').textContent === 'Enter your name.' && document.querySelector('#name').getAttribute('aria-invalid') === 'true' && document.querySelector('#form-status').textContent === 'Please fix 5 field(s).' && document.activeElement === document.querySelector('#name')", expectText="5 errors, focus on Name"),
  dict(stage=1, name="The strength meter", kind="check", code="const p = document.querySelector('#password'); p.value = 'password'; p.dispatchEvent(new Event('input', { bubbles: true })); const common = document.querySelector('#strength').textContent; p.value = 'Tr0ub4dor&3x!'; p.dispatchEvent(new Event('input', { bubbles: true })); return common === 'Too common: Attackers try this password first.' && document.querySelector('#strength').textContent === 'Strong' && document.querySelector('#strength-meter').value === 4", expectText="'Too common…', then 'Strong'"),
  dict(stage=2, name="Comments are shown as text", kind="check", code="const c = document.querySelector('#comment'); c.value = '<img src=x onerror=alert(1)>'; c.dispatchEvent(new Event('input', { bubbles: true })); return document.querySelector('#preview img') === null && document.querySelector('#preview').textContent === '<img src=x onerror=alert(1)>' && document.querySelector('#escaped').textContent === '&lt;img src=x onerror=alert(1)&gt;'", expectText="no <img>, text shown, escaped view"),
  dict(stage=2, name="The fourth attempt is refused", kind="check", code="const f = document.querySelector('#signup'); f.requestSubmit(); f.requestSubmit(); f.requestSubmit(); return /^Too many attempts\\. Try again in \\d+ s\\.$/.test(document.querySelector('#form-status').textContent)", expectText="'Too many attempts. Try again in 60 s.'"),
  dict(stage=3, name="A valid sign-up is logged without secrets", kind="check", code="limiter = createRateLimiter({ limit: 3, windowMs: 60000 }); const set = (id, v) => { document.querySelector('#' + id).value = v; }; set('name', 'Dana Lee'); set('email', 'dana@example.com'); set('password', 'Tr0ub4dor&3x!'); set('confirm', 'Tr0ub4dor&3x!'); set('age', '34'); document.querySelector('#signup').requestSubmit(); const log = document.querySelector('#log').textContent; return document.querySelector('#form-status').textContent === 'Welcome, Dana Lee.' && log.includes('\"password\":\"[redacted]\"') && log.includes('d***@example.com') && !log.includes('Tr0ub4dor')", expectText="'Welcome, Dana Lee.'; password redacted"),
  dict(stage=3, name="A wrong CSRF token is rejected", kind="check", code="document.querySelector('#csrf').value = 'forged'; document.querySelector('#signup').requestSubmit(); return document.querySelector('#form-status').textContent === 'This form has expired. Reload the page and try again.'", expectText="form expired message"),
 ],
 stages=[
  dict(n=1, slug="validate", title="Validate and encode", lessons=["lesson-121", "lesson-141"], goal="Check every field, rate passwords and show accessible errors.", concepts=["validation at the boundary", "output encoding", "aria-invalid and aria-describedby"],
       steps=["Implement escapeHtml, passwordStrength and validateSignup.", "Implement showErrors, bindStrength and bindSubmit.", "Submit the empty form and read the messages.", "Run the tests."]),
  dict(n=2, slug="untrusted-text", title="Untrusted text and rate limits", lessons=["lesson-122", "lesson-123"], goal="Show user text safely and slow down repeated attempts.", concepts=["textContent versus innerHTML", "control characters", "sliding-window rate limits"],
       steps=["Implement cleanComment and createRateLimiter.", "Implement bindComment.", "Paste an <img onerror> comment and see it stay text.", "Run the tests."]),
  dict(n=3, slug="tokens-and-logs", title="Tokens and safe logs", lessons=["lesson-123", "lesson-115"], goal="Check a CSRF token and log submissions without secrets.", concepts=["crypto.getRandomValues", "comparing secrets", "redaction"],
       steps=["Implement makeToken, verifyToken and redact.", "Sign up and read the log.", "Run all the tests."]),
 ],
 troubleshooting=[("The comment preview runs script.", "Never assign user text to innerHTML; use textContent."), ("The password appears in the log.", "Log redact(data), never data."), ("Screen readers do not announce errors.", "Link each error with aria-describedby and set aria-invalid on the input.")],
 extensions=["Check passwords against a larger list loaded from a file.", "Show the remaining wait time counting down.", "Add a honeypot field that bots fill in and people never see."],
 prompts=prompts("Secure Form Processing Application", "explain how my page stops the <img onerror> comment from running.", "review my form for any path where user input reaches HTML or logs unredacted.", "add a honeypot field."),
 sampleData={"attack-strings.json": ["<img src=x onerror=alert(1)>", "\"><script>alert(1)</script>", "javascript:alert(1)"]},
 demo="document.querySelector('#signup').requestSubmit();",
)

RESOURCES = [
  {"name": "index.html", "type": "document", "sizeKB": 18, "durationMs": 120, "renderBlocking": False},
  {"name": "styles.css", "type": "css", "sizeKB": 64, "durationMs": 210, "renderBlocking": True},
  {"name": "app-vendor.js", "type": "script", "sizeKB": 310, "durationMs": 640, "renderBlocking": True},
  {"name": "app.js", "type": "script", "sizeKB": 95, "durationMs": 180, "renderBlocking": False},
  {"name": "hero.jpg", "type": "image", "sizeKB": 480, "durationMs": 900, "renderBlocking": False},
  {"name": "logo.svg", "type": "image", "sizeKB": 6, "durationMs": 40, "renderBlocking": False},
  {"name": "inter.woff2", "type": "font", "sizeKB": 48, "durationMs": 160, "renderBlocking": False},
  {"name": "analytics.js", "type": "script", "sizeKB": 42, "durationMs": 1240, "renderBlocking": False},
]

# ---------------------------------------------------------------- Project 49
P49 = dict(
 number=49, level=5, appTitle="Web Performance Diagnostics Toolkit", logicFile="perf.js",
 logicIntro="performance analysis. Statistics for timings, a resource audit with concrete advice, a budget check and a micro-benchmark whose clock is passed in.",
 appIntro="draws the resource table, the issues, the budget check and the benchmark results. You write this file.",
 summary="A diagnostics page for a fictional website's load: it summarizes request timings (median and 95th percentile), lists concrete fixes for heavy or blocking resources, checks a performance budget and benchmarks two ways of building a string on your own machine.",
 problem="'The site feels slow' is not something you can fix. Numbers are: which files are biggest, which block rendering, how long the slowest requests take, and whether the page fits the budget the team agreed. Averages hide problems, so the toolkit reports the median and the 95th percentile, and its advice names the exact file to fix.",
 scope=SCOPE5B,
 requirements=["Statistics for a list of timings: count, min, max, mean, median and 95th percentile (nearest rank).", "Format times as 0.42 ms, 195.0 ms or 1.24 s.", "Audit resources: total size, size by type, the 3 slowest, and advice for render-blocking scripts, scripts over 250 KB, images over 200 KB and requests over 1 s.", "Check a budget (total KB, JavaScript KB, image KB, requests) and show pass or fail per row.", "Benchmark two functions with an injected clock and say which is faster by how much (medians)."],
 userStories=["As a developer, I want to know which file to fix first.", "As a team, we want a budget that fails loudly when the page grows.", "As a learner, I want to measure code instead of guessing."],
 acceptance=["The timing line reads '8 requests · median 195.0 ms · p95 1.24 s'.", "The issues include 'Compress hero.jpg (480 KB).'", "The budget shows Total size 1,063 KB over 800 KB as failing.", "The benchmark prints which method is faster."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Resource table, issues, budget form, benchmark."}, {"name": "Analysis", "file": "perf.js", "role": "stats, formatMs, analyzeResources, checkBudget, benchmark, compare. Your work."}, {"name": "View and events", "file": "app.js", "role": "Tables, lists, buttons. Your work."}],
 flow="RESOURCES → stats(durations) + analyzeResources → tables and issues · Budget form → checkBudget → pass/fail rows · Run → benchmark(a), benchmark(b) → compare",
 html='''
<main class="app wide">
  <h1>Performance Diagnostics</h1>
  <p class="muted">A fictional page load (sample-data/resources.json).</p>
  <p id="timing" role="status"></p>
  <div class="table-wrap"><table id="resources"><thead><tr><th>File</th><th>Type</th><th class="num">Size</th><th class="num">Time</th><th>Blocks rendering</th></tr></thead><tbody></tbody></table></div>
  <h2>What to fix</h2>
  <ol id="issues"></ol>
  <h2>Performance budget</h2>
  <form id="budget-form" class="row" novalidate>
    <div class="field"><label for="b-total">Total KB</label><input id="b-total" inputmode="numeric" value="800" size="5"></div>
    <div class="field"><label for="b-script">JavaScript KB</label><input id="b-script" inputmode="numeric" value="300" size="5"></div>
    <div class="field"><label for="b-image">Images KB</label><input id="b-image" inputmode="numeric" value="300" size="5"></div>
    <div class="field"><label for="b-requests">Requests</label><input id="b-requests" inputmode="numeric" value="10" size="5"></div>
    <button type="submit">Check budget</button>
  </form>
  <div class="table-wrap"><table id="budget"><thead><tr><th>Metric</th><th class="num">Actual</th><th class="num">Budget</th><th>Result</th></tr></thead><tbody></tbody></table></div>
  <h2>Benchmark on your machine</h2>
  <p class="small muted">Build a 2,000-line string with += or with an array and join().</p>
  <button type="button" id="run-bench">Run benchmark</button>
  <ul id="bench" aria-live="polite"></ul>
</main>
''',
 css=".app.wide { max-width: 860px; }\n.table-wrap { overflow-x: auto; }\n.pass { color: #1f7a3a; font-weight: 700; }\n.fail { color: #b3261e; font-weight: 700; }",
 logic=[
  sec(0, "", '''
// A fictional page load: every file the browser requested.
const RESOURCES = %s;
const r2 = (n) => Math.round(n * 100) / 100;
''' % _json.dumps(RESOURCES, indent=2).replace("false", "false").replace("true", "true")),
  sec(1, "sort a copy; median averages the middle two for an even count; p95 is sorted[ceil(0.95 × n) − 1]; mean rounded to 2 decimals; null for an empty list", r'''
// Summary statistics for a list of timings (ms).
function stats(samples) {
  if (samples.length === 0) return null;
  const s = [...samples].sort((a, b) => a - b);
  const n = s.length;
  const median = n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2;
  return { count: n, min: s[0], max: s[n - 1], mean: r2(s.reduce((a, b) => a + b, 0) / n), median, p95: s[Math.ceil(0.95 * n) - 1] };
}
''', ret="null"),
  sec(1, "under 1 ms: 2 decimals; under 1000: 1 decimal; otherwise seconds with 2 decimals", r'''
// 0.42 ms, 195.0 ms, 1.24 s
function formatMs(ms) {
  if (ms < 1) return ms.toFixed(2) + " ms";
  if (ms < 1000) return ms.toFixed(1) + " ms";
  return (ms / 1000).toFixed(2) + " s";
}
''', ret='String(ms)'),
  sec(2, "totalKB, requests, byType (KB per type), slowest (3 names by durationMs) and issues: for each resource in order, check blocking script, script > 250 KB, image > 200 KB, duration > 1000 ms", r'''
// Audits the resources and returns numbers plus concrete advice.
function analyzeResources(list) {
  const byType = {};
  const issues = [];
  for (const r of list) {
    byType[r.type] = (byType[r.type] || 0) + r.sizeKB;
    if (r.type === "script" && r.renderBlocking) issues.push("Load " + r.name + " with defer or async (it blocks rendering).");
    if (r.type === "script" && r.sizeKB > 250) issues.push("Split " + r.name + " (" + r.sizeKB + " KB); scripts over 250 KB delay interaction.");
    if (r.type === "image" && r.sizeKB > 200) issues.push("Compress " + r.name + " (" + r.sizeKB + " KB).");
    if (r.durationMs > 1000) issues.push(r.name + " took " + r.durationMs.toLocaleString("en-US") + " ms. Load it later or remove it.");
  }
  const slowest = [...list].sort((a, b) => b.durationMs - a.durationMs).slice(0, 3).map((r) => r.name);
  return { totalKB: list.reduce((s, r) => s + r.sizeKB, 0), requests: list.length, byType, slowest, issues };
}
''', ret="{ totalKB: 0, requests: 0, byType: {}, slowest: [], issues: [] }"),
  sec(2, "four rows: Total size, JavaScript (byType.script), Images (byType.image), Requests; each { metric, actual, limit, unit, ok: actual <= limit }", r'''
// Compares the analysis with a budget.
function checkBudget(a, budget) {
  const rows = [
    ["Total size", a.totalKB, budget.totalKB, "KB"],
    ["JavaScript", a.byType.script || 0, budget.scriptKB, "KB"],
    ["Images", a.byType.image || 0, budget.imageKB, "KB"],
    ["Requests", a.requests, budget.requests, ""],
  ];
  return rows.map(([metric, actual, limit, unit]) => ({ metric, actual, limit, unit, ok: actual <= limit }));
}
''', ret="[]"),
  sec(3, "run fn once to warm up, then iterations times: t0 = now(); fn(); push now() − t0", r'''
// Times fn several times with the clock it is given.
function benchmark(fn, { iterations = 30, now = () => performance.now() } = {}) {
  fn();
  const samples = [];
  for (let i = 0; i < iterations; i++) {
    const t0 = now();
    fn();
    samples.push(now() - t0);
  }
  return samples;
}
''', ret="[]"),
  sec(3, "compare medians: within 10% → 'No clear difference between A and B'; otherwise '<faster> is n.n× faster than <slower>'", r'''
// Which of two timing lists is faster, by median.
function compare(nameA, a, nameB, b) {
  const ma = stats(a).median;
  const mb = stats(b).median;
  const ratio = Math.max(ma, mb) / Math.max(Math.min(ma, mb), 1e-9);
  if (ratio < 1.1) return "No clear difference between " + nameA + " and " + nameB;
  return ma < mb ? nameA + " is " + ratio.toFixed(1) + "× faster than " + nameB : nameB + " is " + ratio.toFixed(1) + "× faster than " + nameA;
}
''', ret='""'),
 ],
 app=[
  sec(0, "", '''
const $ = (id) => document.querySelector("#" + id);
const td = (text, cls) => Object.assign(document.createElement("td"), { textContent: text, className: cls || "" });
let analysis = null;
'''),
  sec(1, "a row per resource (size as 'n KB', time with formatMs, blocking Yes/No); #timing 'n requests · median … · p95 …'", '''
// Draws the resource table and the timing line.
function renderResources() {
  $("resources").tBodies[0].replaceChildren(...RESOURCES.map((r) => {
    const tr = document.createElement("tr");
    tr.append(td(r.name), td(r.type), td(r.sizeKB + " KB", "num"), td(formatMs(r.durationMs), "num"), td(r.renderBlocking ? "Yes" : "No"));
    return tr;
  }));
  const s = stats(RESOURCES.map((r) => r.durationMs));
  $("timing").textContent = s.count + " requests · median " + formatMs(s.median) + " · p95 " + formatMs(s.p95);
}
'''),
  sec(2, "analysis = analyzeResources(RESOURCES); one <li> per issue", '''
// Lists the advice.
function renderIssues() {
  analysis = analyzeResources(RESOURCES);
  $("issues").replaceChildren(...analysis.issues.map((i) => Object.assign(document.createElement("li"), { textContent: i })));
}
'''),
  sec(2, "read the four inputs as numbers, checkBudget, draw rows with 'Pass' (class pass) or 'Over by n KB' (class fail); numbers formatted with toLocaleString('en-US')", '''
// Checks the budget from the form.
function renderBudget() {
  const n = (id) => Number($(id).value);
  const rows = checkBudget(analysis, { totalKB: n("b-total"), scriptKB: n("b-script"), imageKB: n("b-image"), requests: n("b-requests") });
  const fmt = (v, unit) => v.toLocaleString("en-US") + (unit ? " " + unit : "");
  $("budget").tBodies[0].replaceChildren(...rows.map((r) => {
    const tr = document.createElement("tr");
    tr.append(td(r.metric), td(fmt(r.actual, r.unit), "num"), td(fmt(r.limit, r.unit), "num"), td(r.ok ? "Pass" : "Over by " + fmt(r.actual - r.limit, r.unit), r.ok ? "pass" : "fail"));
    return tr;
  }));
}
'''),
  sec(3, "benchmark two ways of building a 2,000-line string with performance.now(); list each median and p95, then the compare() sentence", '''
// Measures two implementations on this machine.
function runBenchmark() {
  const lines = Array.from({ length: 2000 }, (_, i) => "Row " + i);
  const plus = () => {
    let s = "";
    for (const l of lines) s += l + "\\n";
    return s;
  };
  const join = () => lines.map((l) => l + "\\n").join("");
  const a = benchmark(plus);
  const b = benchmark(join);
  const line = (name, samples) => {
    const s = stats(samples);
    return name + ": median " + formatMs(s.median) + ", p95 " + formatMs(s.p95) + " (" + s.count + " runs)";
  };
  $("bench").replaceChildren(...[line("+= concatenation", a), line("array join", b), compare("+= concatenation", a, "array join", b)].map((t) => Object.assign(document.createElement("li"), { textContent: t })));
}
'''),
  sec(0, "", '''
renderResources();
renderIssues();
renderBudget();
$("budget-form").addEventListener("submit", (event) => {
  event.preventDefault();
  renderBudget();
});
$("run-bench").addEventListener("click", runBenchmark);
'''),
 ],
 tests=[
  dict(stage=1, name="Statistics", kind="value", expr="[stats([120, 210, 640, 180, 900, 40, 160, 1240]), stats([3, 1, 2]).median, stats([])]", expect=[{"count": 8, "min": 40, "max": 1240, "mean": 436.25, "median": 195, "p95": 1240}, 2, None]),
  dict(stage=1, name="Formatting times", kind="value", expr="[formatMs(0.4213), formatMs(195), formatMs(1240), formatMs(999.96)]", expect=["0.42 ms", "195.0 ms", "1.24 s", "1000.0 ms"]),
  dict(stage=2, name="Resource audit", kind="value", expr="(() => { const a = analyzeResources(RESOURCES); return [a.totalKB, a.requests, a.byType, a.slowest, a.issues]; })()", expect=[1063, 8, {"document": 18, "css": 64, "script": 447, "image": 486, "font": 48}, ["analytics.js", "hero.jpg", "app-vendor.js"], ["Load app-vendor.js with defer or async (it blocks rendering).", "Split app-vendor.js (310 KB); scripts over 250 KB delay interaction.", "Compress hero.jpg (480 KB).", "analytics.js took 1,240 ms. Load it later or remove it."]]),
  dict(stage=2, name="Budget", kind="value", expr="checkBudget(analyzeResources(RESOURCES), { totalKB: 800, scriptKB: 450, imageKB: 300, requests: 10 }).map((r) => r.metric + ':' + r.ok)", expect=["Total size:false", "JavaScript:true", "Images:false", "Requests:true"]),
  dict(stage=3, name="Benchmark with a fake clock", kind="value", expr="(() => { let t = 0; let calls = 0; const samples = benchmark(() => { calls++; t += 5; }, { iterations: 4, now: () => t }); return [samples, calls]; })()", expect=[[5, 5, 5, 5], 5]),
  dict(stage=3, name="Comparing", kind="value", expr="[compare('A', [10, 12, 11], 'B', [2, 3, 2]), compare('A', [1, 2, 3], 'B', [10, 11, 12]), compare('A', [10, 10], 'B', [10.5, 10.5])]", expect=["B is 5.5× faster than A", "A is 5.5× faster than B", "No clear difference between A and B"]),
 ],
 ui=[
  dict(stage=1, name="Resource table and timing line", kind="check", code="return document.querySelectorAll('#resources tbody tr').length === 8 && document.querySelector('#timing').textContent === '8 requests · median 195.0 ms · p95 1.24 s' && document.querySelector('#resources tbody tr:last-child').textContent === 'analytics.jsscript42 KB1.24 sNo'", expectText="8 rows; '8 requests · median 195.0 ms · p95 1.24 s'"),
  dict(stage=2, name="Advice names the files", kind="check", code="const items = [...document.querySelectorAll('#issues li')].map((li) => li.textContent); return items.length === 4 && items[2] === 'Compress hero.jpg (480 KB).'", expectText="4 issues incl. 'Compress hero.jpg (480 KB).'"),
  dict(stage=2, name="Budget rows", kind="check", code="const cells = [...document.querySelectorAll('#budget tbody tr')].map((tr) => tr.lastElementChild.textContent); const first = document.querySelector('#budget tbody tr').textContent; document.querySelector('#b-total').value = '1100'; document.querySelector('#budget-form').requestSubmit(); return cells.join('|') === 'Over by 263 KB|Over by 147 KB|Over by 186 KB|Pass' && first === 'Total size1,063 KB800 KBOver by 263 KB' && document.querySelector('#budget tbody tr .pass') !== null", expectText="3 over, 1 pass; raising the budget passes"),
  dict(stage=3, name="The benchmark reports medians", kind="check", code="document.querySelector('#run-bench').click(); const items = [...document.querySelectorAll('#bench li')].map((li) => li.textContent); return items.length === 3 && /^\\+= concatenation: median [\\d.]+ (ms|s), p95 [\\d.]+ (ms|s) \\(30 runs\\)$/.test(items[0]) && /(faster than|No clear difference)/.test(items[2])", expectText="two result lines and a comparison"),
 ],
 stages=[
  dict(n=1, slug="statistics", title="Timing statistics", lessons=["lesson-124", "lesson-102"], goal="Summarize request times with the median and the 95th percentile.", concepts=["median versus mean", "percentiles", "readable units"],
       steps=["Implement stats and formatMs.", "Implement renderResources.", "Run the tests."]),
  dict(n=2, slug="audit-and-budget", title="Audit and budget", lessons=["lesson-125", "lesson-143"], goal="Turn the resource list into advice and check it against a budget.", concepts=["render-blocking resources", "size budgets", "actionable messages"],
       steps=["Implement analyzeResources and checkBudget.", "Implement renderIssues and renderBudget.", "Change the budget and check again.", "Run the tests."]),
  dict(n=3, slug="benchmark", title="Measure code", lessons=["lesson-124", "lesson-125"], goal="Benchmark two implementations with an injected clock.", concepts=["warm-up runs", "injecting a clock", "comparing medians"],
       steps=["Implement benchmark and compare.", "Implement runBenchmark and press Run.", "Run all the tests."]),
 ],
 troubleshooting=[("The p95 equals the maximum.", "With 8 samples the nearest-rank 95th percentile is the 8th value; that is correct for small lists."), ("Benchmark numbers jump around.", "Compare medians over many runs, and run the benchmark a few times."), ("The budget says NaN.", "Read the inputs with Number() and keep them whole numbers.")],
 extensions=["Read real timings from performance.getEntriesByType('resource') on your own page.", "Add a Largest Contentful Paint check with PerformanceObserver.", "Export the audit as Markdown for a pull request."],
 prompts=prompts("Web Performance Diagnostics Toolkit", "explain why my report uses the median and the 95th percentile instead of the mean.", "check my benchmark for anything that makes the timings unfair.", "read real resource timings from the Performance API."),
 sampleData={"resources.json": RESOURCES},
 demo="document.querySelector('#run-bench').click();",
)

SERVER50 = r'''
#!/usr/bin/env node
// server.js · serves the API and the client over HTTP (provided). Run: node server.js, then open http://localhost:3000
// The client (index.html + app.js) detects that it was served over HTTP and calls the API with fetch().
const http = require("node:http");
const fs = require("node:fs");
const path = require("node:path");
const { createApp, createProjectStore, SEED } = require("./api.js");
const app = createApp({ store: createProjectStore(SEED) });
const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css" };
const PORT = Number(process.env.PORT) || 3000;
http
  .createServer((req, res) => {
    let body = "";
    req.on("data", (chunk) => (body += chunk));
    req.on("end", () => {
      if (req.url.startsWith("/api/")) {
        const r = app.handle({ method: req.method, url: req.url, headers: req.headers, body: body || null });
        res.writeHead(r.status, { ...(r.body === undefined ? {} : { "Content-Type": "application/json" }), ...r.headers });
        return res.end(r.body === undefined ? undefined : JSON.stringify(r.body));
      }
      // Static files from this folder only (basename stops ../ tricks).
      const file = req.url === "/" ? "index.html" : path.basename(req.url.split("?")[0]);
      fs.readFile(path.join(__dirname, file), (err, data) => {
        if (err) {
          res.writeHead(404, { "Content-Type": "text/plain" });
          return res.end("Not found");
        }
        res.writeHead(200, { "Content-Type": TYPES[path.extname(file)] || "application/octet-stream" });
        res.end(data);
      });
    });
  })
  .listen(PORT, () => console.log("Project Tracker on http://localhost:" + PORT));
'''

# ---------------------------------------------------------------- Project 50 (Level 5 capstone)
P50 = dict(
 number=50, level=5, appTitle="Project Tracker", logicFile="api.js",
 logicIntro="the Project Tracker API: middleware (error boundary, logging, body parsing, authentication, roles), validation, a store and a router. A pure handle(request) function that server.js serves over HTTP.",
 appIntro="the client application: it signs in with a practice token, lists, creates and deletes projects, and shows the API's errors where they belong. You write this file.",
 summary="The Level 5 capstone: a complete API and its client. The API has a middleware pipeline (error boundary, request log, JSON parsing), bearer-token authentication, role-based permissions, validation and correct status codes; the client signs in, lists, filters, creates and deletes projects and turns 401, 403 and 422 responses into clear messages. node server.js serves both.",
 problem="Real applications are two programs that must agree: a server that protects data and a client that people use. The server must refuse requests without a valid token (401), refuse actions a role may not take (403), reject bad data with field messages (422) and never leak internal errors (500). The client must show each of those in the right place instead of failing silently.",
 scope="This capstone brings Level 5 together. `api.js` is plain CommonJS that runs in Node.js; `server.js` (provided) serves it and the client with node:http, so `node server.js` gives you a working site at http://localhost:3000. On the academy website the client calls the API in the same page instead of over HTTP. The tokens are fictional practice tokens.",
 requirements=["compose(middleware) runs functions (ctx, next) in order; each can answer or call next().", "authenticate reads 'Authorization: Bearer <token>'; unknown or missing tokens get 401 with WWW-Authenticate: Bearer.", "Roles: viewer reads, editor creates and updates, admin also deletes; a forbidden action is 403 'Your role (viewer) cannot do this.'", "Projects need a name of 3–80 characters and a status of active, paused or done.", "Routes: GET /api/health (public), GET /api/me, GET/POST /api/projects (?status=), PATCH/DELETE /api/projects/:id; 404, 405 with Allow, 400 for bad JSON.", "Every request is logged as method, path, status and user; a thrown error becomes 500 with a generic message and is logged.", "The client shows who is signed in, the filtered list, field errors next to the form and permission errors in an alert."],
 userStories=["As a team member, I want to see and add projects.", "As an admin, I want only admins to delete projects.", "As an operator, I want a log of who did what, and no internal details leaked to clients."],
 acceptance=["Signed in as Cy (viewer), creating a project shows 'Your role (viewer) cannot do this.'", "As Ben (editor), the name 'Go' shows 'Name must be 3–80 characters.' next to the field.", "As Ada (admin), deleting project 3 logs 'DELETE /api/projects/3 → 204 (Ada Park)'.", "Without a token the page says 'Not signed in.'"],
 layers=[{"name": "HTTP server", "file": "server.js", "role": "Serves /api/* with handle() and the client files. Provided."}, {"name": "API", "file": "api.js", "role": "compose, authenticate, requireRole, validateProject, createProjectStore, createApp. Your work."}, {"name": "Client", "file": "index.html + app.js", "role": "Sign-in menu, list, filter, create form, delete buttons, log. Your work (the transport is provided)."}],
 flow="client → api(method, path, body) → handle(req) → errorBoundary → logger → parseBody → router → [authenticate → requireRole] → route → { status, body } → client shows list, field errors or alert",
 html='''
<main class="app wide">
  <h1>Project Tracker</h1>
  <div class="row">
    <div class="field"><label for="user">Signed in as</label><select id="user"><option value="token-ada">Ada Park (admin)</option><option value="token-ben">Ben Ito (editor)</option><option value="token-cy">Cy Moreau (viewer)</option><option value="">Nobody (no token)</option></select></div>
    <div class="field"><label for="filter">Status</label><select id="filter"><option value="">All</option><option>active</option><option>paused</option><option>done</option></select></div>
  </div>
  <p id="who" role="status"></p>
  <p id="error" class="error" role="alert"></p>
  <ul id="projects" class="list"></ul>
  <h2>New project</h2>
  <form id="create" novalidate>
    <div class="row">
      <div class="field" style="flex:1"><label for="name">Name</label><input id="name" autocomplete="off" aria-describedby="name-error"></div>
      <div class="field"><label for="status">Status</label><select id="status"><option>active</option><option>paused</option><option>done</option></select></div>
      <button type="submit">Create</button>
    </div>
    <p id="name-error" class="error"></p>
  </form>
  <h2>Server log</h2>
  <ol id="log" class="small"></ol>
</main>
''',
 css=".app.wide { max-width: 860px; }\n#projects li span { flex: 1; }\n#log { font-family: ui-monospace, monospace; }",
 logic=[
  sec(0, "", r'''
// Fictional practice tokens. A real API issues tokens at sign-in and stores only their hashes.
const USERS = {
  "token-ada": { id: 1, name: "Ada Park", role: "admin" },
  "token-ben": { id: 2, name: "Ben Ito", role: "editor" },
  "token-cy": { id: 3, name: "Cy Moreau", role: "viewer" },
};
const ROLE_RANK = { viewer: 1, editor: 2, admin: 3 };
const STATUSES = ["active", "paused", "done"];
const SEED = [
  { id: 1, name: "Website refresh", status: "active", owner: "Ada Park" },
  { id: 2, name: "Mobile app", status: "paused", owner: "Ben Ito" },
];
const reply = (status, body, headers = {}) => ({ status, headers, body });
// "/api/projects/:id" against "/api/projects/7" → { id: "7" } or null (from Project 45).
function matchPath(pattern, path) {
  const p = pattern.split("/").filter(Boolean);
  const s = path.split("/").filter(Boolean);
  if (p.length !== s.length) return null;
  const params = {};
  for (let i = 0; i < p.length; i++) {
    if (p[i].startsWith(":")) params[p[i].slice(1)] = decodeURIComponent(s[i]);
    else if (p[i] !== s[i]) return null;
  }
  return params;
}
'''),
  sec(1, "return (ctx) => run(0) where run(i) calls middleware[i](ctx, () => run(i + 1)); past the end answer 404", r'''
// Chains middleware: each one gets (ctx, next) and either answers or returns next().
function compose(middleware) {
  return (ctx) => {
    const run = (i) => (i < middleware.length ? middleware[i](ctx, () => run(i + 1)) : reply(404, { error: "Not found" }));
    return run(0);
  };
}
''', ret="() => reply(501, { error: \"compose is not written yet.\" })"),
  sec(1, "match /^Bearer (\\S+)$/ on ctx.req.headers.authorization; unknown → 401 { error: 'Sign in with a valid token.' } with WWW-Authenticate: Bearer; otherwise set ctx.user and return next()", r'''
// Who is calling? Sets ctx.user or answers 401.
function authenticate(ctx, next) {
  const m = /^Bearer (\S+)$/.exec((ctx.req.headers && ctx.req.headers.authorization) || "");
  const user = m && USERS[m[1]];
  if (!user) return reply(401, { error: "Sign in with a valid token." }, { "WWW-Authenticate": "Bearer" });
  ctx.user = user;
  return next();
}
''', ret="next()"),
  sec(1, "return middleware that calls next() when ROLE_RANK of ctx.user.role >= ROLE_RANK[role], otherwise 403 'Your role (<role>) cannot do this.'", r'''
// Only users with at least this role may continue.
function requireRole(role) {
  return (ctx, next) => (ROLE_RANK[ctx.user.role] >= ROLE_RANK[role] ? next() : reply(403, { error: "Your role (" + ctx.user.role + ") cannot do this." }));
}
''', ret="(ctx, next) => next()"),
  sec(2, "input must be an object; name 3–80 characters after trim; status one of STATUSES (default 'active' unless partial); return { ok, value } or { ok: false, errors }", r'''
// Checks project data. partial: true checks only the fields sent (PATCH).
function validateProject(input, { partial = false } = {}) {
  if (!input || typeof input !== "object" || Array.isArray(input)) return { ok: false, errors: { body: "Send a JSON object." } };
  const errors = {};
  const value = {};
  if (input.name !== undefined || !partial) {
    const name = typeof input.name === "string" ? input.name.trim() : "";
    if (name.length < 3 || name.length > 80) errors.name = "Name must be 3–80 characters.";
    else value.name = name;
  }
  if (input.status !== undefined) {
    if (!STATUSES.includes(input.status)) errors.status = "Status must be active, paused or done.";
    else value.status = input.status;
  } else if (!partial) value.status = "active";
  return Object.keys(errors).length ? { ok: false, errors } : { ok: true, value };
}
''', ret='{ ok: false, errors: { body: "Not written yet." } }'),
  sec(2, "private items and nextId; list({ status }) copies; get; create(data) with the next id; update(id, data) or null; remove(id) true/false", r'''
// In-memory project storage. Returns copies.
function createProjectStore(seed) {
  let items = seed.map((p) => ({ ...p }));
  let nextId = items.reduce((m, p) => Math.max(m, p.id), 0) + 1;
  return {
    list({ status } = {}) {
      return items.filter((p) => !status || p.status === status).map((p) => ({ ...p }));
    },
    get(id) {
      const p = items.find((x) => x.id === id);
      return p ? { ...p } : null;
    },
    create(data) {
      const p = { id: nextId++, ...data };
      items.push(p);
      return { ...p };
    },
    update(id, data) {
      const p = items.find((x) => x.id === id);
      if (!p) return null;
      Object.assign(p, data, { id });
      return { ...p };
    },
    remove(id) {
      const n = items.length;
      items = items.filter((x) => x.id !== id);
      return items.length < n;
    },
  };
}
''', ret="null"),
  sec(3, "routes with their own middleware; a router (404 / 405 + Allow); a pipeline compose([errorBoundary, logger, parseBody, router]); return { handle(req), log }", r'''
// The whole API. handle({ method, url, headers, body }) → { status, headers, body }.
function createApp({ store, log = [] }) {
  const notFound = (ctx) => reply(404, { error: "Project " + ctx.params.id + " not found" });
  const routes = [
    ["GET", "/api/health", [], () => reply(200, { status: "ok" })],
    ["GET", "/api/me", [authenticate], (ctx) => reply(200, ctx.user)],
    ["GET", "/api/projects", [authenticate], (ctx) => reply(200, store.list({ status: ctx.query.status }))],
    ["POST", "/api/projects", [authenticate, requireRole("editor")], (ctx) => {
      const v = validateProject(ctx.body);
      if (!v.ok) return reply(422, { error: "Validation failed", fields: v.errors });
      const p = store.create({ ...v.value, owner: ctx.user.name });
      return reply(201, p, { Location: "/api/projects/" + p.id });
    }],
    ["PATCH", "/api/projects/:id", [authenticate, requireRole("editor")], (ctx) => {
      if (!store.get(Number(ctx.params.id))) return notFound(ctx);
      const v = validateProject(ctx.body, { partial: true });
      if (!v.ok) return reply(422, { error: "Validation failed", fields: v.errors });
      return reply(200, store.update(Number(ctx.params.id), v.value));
    }],
    ["DELETE", "/api/projects/:id", [authenticate, requireRole("admin")], (ctx) => (store.remove(Number(ctx.params.id)) ? reply(204, undefined) : notFound(ctx))],
  ];
  const router = (ctx) => {
    const path = ctx.url.pathname.replace(/\/+$/, "");
    const hits = routes.map((r) => [r, matchPath(r[1], path)]).filter(([, params]) => params);
    if (hits.length === 0) return reply(404, { error: "No route for " + path });
    const hit = hits.find(([r]) => r[0] === ctx.req.method);
    if (!hit) return reply(405, { error: ctx.req.method + " is not allowed on " + path }, { Allow: hits.map(([r]) => r[0]).join(", ") });
    ctx.params = hit[1];
    return compose([...hit[0][2], hit[0][3]])(ctx);
  };
  const parseBody = (ctx, next) => {
    if (ctx.req.method === "POST" || ctx.req.method === "PATCH") {
      try {
        ctx.body = JSON.parse(ctx.req.body || "");
      } catch (e) {
        return reply(400, { error: "The body must be valid JSON." });
      }
    }
    return next();
  };
  const logger = (ctx, next) => {
    const res = next();
    log.push({ method: ctx.req.method, path: ctx.url.pathname, status: res.status, user: ctx.user ? ctx.user.name : null });
    return res;
  };
  const errorBoundary = (ctx, next) => {
    try {
      return next();
    } catch (e) {
      log.push({ method: ctx.req.method, path: ctx.url.pathname, status: 500, user: null, error: e.message });
      return reply(500, { error: "Something went wrong. Please try again later." });
    }
  };
  const pipeline = compose([errorBoundary, logger, parseBody, router]);
  return {
    log,
    handle(req) {
      const url = new URL(req.url, "http://localhost");
      return pipeline({ req: { headers: {}, ...req }, url, query: Object.fromEntries(url.searchParams), params: {} });
    },
  };
}
''', ret='{ log: [], handle: () => reply(501, { error: "createApp is not written yet." }) }'),
 ],
 app=[
  sec(0, "", '''
const $ = (id) => document.querySelector("#" + id);
const server = createApp({ store: createProjectStore(SEED) });
let ready = Promise.resolve();
// The transport (provided). In the academy, or opened as a file, the API runs in this page;
// served by node server.js, the client talks to it over HTTP with fetch().
const inPage = typeof academy === "object" || location.protocol === "file:";
async function api(method, path, body) {
  const token = $("user").value;
  const headers = token ? { authorization: "Bearer " + token } : {};
  if (inPage) return server.handle({ method, url: path, headers, body: body === undefined ? null : JSON.stringify(body) });
  const res = await fetch(path, { method, headers: { ...headers, "Content-Type": "application/json" }, body: body === undefined ? undefined : JSON.stringify(body) });
  return { status: res.status, headers: {}, body: res.status === 204 ? undefined : await res.json() };
}
'''),
  sec(3, "one <li> per project: a <span> '<name> · <status> · <owner>' and a Delete button with data-id; 'No projects.' when empty", '''
// Draws the project list.
function renderProjects(list) {
  $("projects").replaceChildren(...(list.length ? list.map((p) => {
    const li = document.createElement("li");
    const text = Object.assign(document.createElement("span"), { textContent: p.name + " · " + p.status + " · " + p.owner });
    const del = Object.assign(document.createElement("button"), { type: "button", className: "secondary", textContent: "Delete" });
    del.dataset.id = p.id;
    li.append(text, del);
    return li;
  }) : [Object.assign(document.createElement("li"), { textContent: "No projects." })]));
}
'''),
  sec(3, "GET /api/me: 401 → 'Not signed in.', the error in #error and an empty list; otherwise 'Signed in as <name> (<role>)' and GET /api/projects with ?status= from #filter; then renderLog()", '''
// Loads who is signed in and the projects.
async function refresh() {
  const me = await api("GET", "/api/me");
  if (me.status === 401) {
    $("who").textContent = "Not signed in.";
    $("error").textContent = me.body.error;
    renderProjects([]);
  } else {
    $("who").textContent = "Signed in as " + me.body.name + " (" + me.body.role + ")";
    const filter = $("filter").value;
    const list = await api("GET", "/api/projects" + (filter ? "?status=" + encodeURIComponent(filter) : ""));
    renderProjects(list.body);
  }
  renderLog();
}
'''),
  sec(3, "turn a response into messages: 422 → field errors under the form (aria-invalid on #name); 401/403/404/500 → #error; success clears both and returns true", '''
// Shows an API response's errors in the right place. Returns true on success.
function handleResult(res) {
  const fields = (res.status === 422 && res.body.fields) || {};
  $("name-error").textContent = fields.name || fields.status || "";
  $("name").setAttribute("aria-invalid", String(Boolean(fields.name)));
  $("error").textContent = res.status >= 400 && res.status !== 422 ? res.body.error : "";
  return res.status < 400;
}
'''),
  sec(3, "submit → POST /api/projects { name, status }; on success clear the name and refresh. Delete clicks → DELETE /api/projects/<id>; on success refresh. #user and #filter changes refresh", '''
// Connects the form, the delete buttons and the menus.
function bindEvents() {
  $("create").addEventListener("submit", (event) => {
    event.preventDefault();
    ready = api("POST", "/api/projects", { name: $("name").value, status: $("status").value }).then(async (res) => {
      if (handleResult(res)) {
        $("name").value = "";
        await refresh();
      } else renderLog();
    });
  });
  $("projects").addEventListener("click", (event) => {
    const b = event.target.closest("[data-id]");
    if (!b) return;
    ready = api("DELETE", "/api/projects/" + b.dataset.id).then(async (res) => {
      if (handleResult(res)) await refresh();
      else renderLog();
    });
  });
  for (const id of ["user", "filter"]) {
    $(id).addEventListener("change", () => {
      $("error").textContent = "";
      ready = refresh();
    });
  }
}
'''),
  sec(3, "one <li> per server.log entry: 'METHOD path → status (user)'", '''
// Shows the server's request log (in-page mode only; node server.js keeps it on the server).
function renderLog() {
  $("log").replaceChildren(...server.log.map((e) => Object.assign(document.createElement("li"), { textContent: e.method + " " + e.path + " → " + e.status + (e.user ? " (" + e.user + ")" : "") })));
}
'''),
  sec(0, "", '''
bindEvents();
ready = refresh();
'''),
 ],
 extra={"server.js": SERVER50},
 tests=[
  dict(stage=1, name="compose runs middleware in order", kind="value", expr="(() => { const ctx = { trail: [] }; const r = compose([(c, next) => { c.trail.push('a'); const res = next(); c.trail.push('a2'); return res; }, (c) => { c.trail.push('b'); return reply(200, 'ok'); }])(ctx); return [r.status, ctx.trail, compose([])({}).status]; })()", expect=[200, ["a", "b", "a2"], 404]),
  dict(stage=1, name="authenticate", kind="value", expr="(() => { const ok = { req: { headers: { authorization: 'Bearer token-cy' } } }; const r1 = authenticate(ok, () => 'next'); const r2 = authenticate({ req: { headers: {} } }, () => 'next'); const r3 = authenticate({ req: { headers: { authorization: 'Bearer nope' } } }, () => 'next'); return [r1, ok.user.name, r2.status, r2.headers['WWW-Authenticate'], r3.body.error]; })()", expect=["next", "Cy Moreau", 401, "Bearer", "Sign in with a valid token."]),
  dict(stage=1, name="requireRole", kind="value", expr="[requireRole('editor')({ user: { role: 'admin' } }, () => 'next'), requireRole('admin')({ user: { role: 'editor' } }, () => 'next').body.error]", expect=["next", "Your role (editor) cannot do this."]),
  dict(stage=2, name="Validating projects", kind="value", expr="[validateProject({ name: ' Docs site ' }), validateProject({ name: 'Go', status: 'later' }).errors, validateProject({ status: 'done' }, { partial: true }), validateProject(null).ok]", expect=[{"ok": True, "value": {"name": "Docs site", "status": "active"}}, {"name": "Name must be 3–80 characters.", "status": "Status must be active, paused or done."}, {"ok": True, "value": {"status": "done"}}, False]),
  dict(stage=2, name="The project store", kind="value", expr="(() => { const s = createProjectStore(SEED); const p = s.create({ name: 'Docs', status: 'done', owner: 'Ben Ito' }); s.update(1, { status: 'done' }); return [p.id, s.list({ status: 'done' }).map((x) => x.id), s.remove(2), s.remove(2), s.update(9, {}), SEED[0].status]; })()", expect=[3, [1, 3], True, False, None, "active"]),
  dict(stage=3, name="Authentication and roles end to end", kind="value", expr="(() => { const app = createApp({ store: createProjectStore(SEED) }); const as = (token, method, url, body) => app.handle({ method, url, headers: token ? { authorization: 'Bearer ' + token } : {}, body: body === undefined ? null : JSON.stringify(body) }); return [as(null, 'GET', '/api/health').status, as(null, 'GET', '/api/projects').status, as('token-cy', 'GET', '/api/projects?status=paused').body.length, as('token-cy', 'POST', '/api/projects', { name: 'Docs' }).status, as('token-ben', 'POST', '/api/projects', { name: 'Docs' }).body, as('token-ben', 'DELETE', '/api/projects/3').status, as('token-ada', 'DELETE', '/api/projects/3').status]; })()", expect=[200, 401, 1, 403, {"id": 3, "name": "Docs", "status": "active", "owner": "Ben Ito"}, 403, 204]),
  dict(stage=3, name="Errors: 400, 404, 405, 422 and the log", kind="value", expr="(() => { const app = createApp({ store: createProjectStore(SEED) }); const h = { authorization: 'Bearer token-ada' }; const r = [app.handle({ method: 'POST', url: '/api/projects', headers: h, body: '{' }).status, app.handle({ method: 'PATCH', url: '/api/projects/1', headers: h, body: '{\"status\":\"later\"}' }).status, app.handle({ method: 'GET', url: '/api/nothing', headers: h }).status, app.handle({ method: 'PUT', url: '/api/projects/1', headers: h }).headers.Allow, app.handle({ method: 'DELETE', url: '/api/projects/7', headers: h }).body.error]; return [r, app.log.at(-1)]; })()", expect=[[400, 422, 404, "PATCH, DELETE", "Project 7 not found"], {"method": "DELETE", "path": "/api/projects/7", "status": 404, "user": "Ada Park"}]),
  dict(stage=3, name="A crash becomes a safe 500", kind="value", expr="(() => { const app = createApp({ store: { list() { throw new Error('disk on fire'); } } }); const r = app.handle({ method: 'GET', url: '/api/projects', headers: { authorization: 'Bearer token-ada' } }); return [r.status, r.body.error.includes('disk'), app.log[0].error]; })()", expect=[500, False, "disk on fire"]),
 ],
 ui=[
  dict(stage=1, name="The sign-in menu lists the practice users", kind="check", code="return document.querySelectorAll('#user option').length === 4 && document.querySelector('#user').value === 'token-ada'", expectText="4 options, Ada selected"),
  dict(stage=3, name="Signed in as Ada", kind="check", code="await ready; return document.querySelector('#who').textContent === 'Signed in as Ada Park (admin)' && [...document.querySelectorAll('#projects li span')].map((s) => s.textContent).join('|') === 'Website refresh · active · Ada Park|Mobile app · paused · Ben Ito'", expectText="2 projects for Ada"),
  dict(stage=3, name="A viewer cannot create", kind="check", code="await ready; const u = document.querySelector('#user'); u.value = 'token-cy'; u.dispatchEvent(new Event('change', { bubbles: true })); await ready; document.querySelector('#name').value = 'Docs site'; document.querySelector('#create').requestSubmit(); await ready; return document.querySelector('#error').textContent === 'Your role (viewer) cannot do this.' && document.querySelectorAll('#projects li').length === 2", expectText="403 shown in the alert"),
  dict(stage=3, name="An editor gets field errors, then creates", kind="check", code="await ready; const u = document.querySelector('#user'); u.value = 'token-ben'; u.dispatchEvent(new Event('change', { bubbles: true })); await ready; document.querySelector('#name').value = 'Go'; document.querySelector('#create').requestSubmit(); await ready; const fieldError = document.querySelector('#name-error').textContent; const invalid = document.querySelector('#name').getAttribute('aria-invalid'); document.querySelector('#name').value = 'Docs site'; document.querySelector('#create').requestSubmit(); await ready; return fieldError === 'Name must be 3–80 characters.' && invalid === 'true' && document.querySelectorAll('#projects li').length === 3 && document.querySelector('#projects li:last-child span').textContent === 'Docs site · active · Ben Ito' && document.querySelector('#name').value === ''", expectText="field error, then 'Docs site · active · Ben Ito'"),
  dict(stage=3, name="Only an admin can delete", kind="check", code="await ready; document.querySelector('#projects li:last-child button').click(); await ready; const denied = document.querySelector('#error').textContent; const u = document.querySelector('#user'); u.value = 'token-ada'; u.dispatchEvent(new Event('change', { bubbles: true })); await ready; document.querySelector('[data-id=\"3\"]').click(); await ready; return denied === 'Your role (editor) cannot do this.' && document.querySelectorAll('#projects li').length === 2 && [...document.querySelectorAll('#log li')].map((li) => li.textContent).includes('DELETE /api/projects/3 → 204 (Ada Park)')", expectText="editor refused; admin deletes; logged"),
  dict(stage=3, name="No token means not signed in", kind="check", code="await ready; const u = document.querySelector('#user'); u.value = ''; u.dispatchEvent(new Event('change', { bubbles: true })); await ready; return document.querySelector('#who').textContent === 'Not signed in.' && document.querySelector('#error').textContent === 'Sign in with a valid token.' && document.querySelector('#projects').textContent === 'No projects.'", expectText="'Not signed in.'"),
 ],
 stages=[
  dict(n=1, slug="middleware-and-auth", title="Middleware and authentication", lessons=["lesson-113", "lesson-115"], goal="Chain middleware and protect routes with tokens and roles.", concepts=["the middleware pattern", "bearer tokens", "401 versus 403", "role ranks"],
       steps=["Read the practice tokens and roles.", "Implement compose, authenticate and requireRole.", "Run the tests."]),
  dict(n=2, slug="data", title="Validation and storage", lessons=["lesson-121", "lesson-114", "lesson-133"], goal="Validate projects and keep them in a store.", concepts=["field errors", "partial updates", "copies out of the store"],
       steps=["Implement validateProject and createProjectStore.", "Run the tests."]),
  dict(n=3, slug="app-and-client", title="The API and its client", lessons=["lesson-111", "lesson-117", "lesson-135"], goal="Assemble the pipeline and build the client that uses it.", concepts=["error boundaries", "request logging", "mapping status codes to UI", "integration tests"],
       steps=["Implement createApp.", "Implement the client functions in app.js.", "Switch users and try every action.", "Download the project, run node server.js and open http://localhost:3000.", "Run all the tests."]),
 ],
 troubleshooting=[("Everything is 401 in the browser.", "The token travels in the Authorization header as 'Bearer token-ada'; check the header name in api()."), ("A viewer can delete.", "Put requireRole('admin') in the DELETE route's middleware list."), ("Internal error text reaches the client.", "The error boundary logs e.message and answers with a generic message.")],
 extensions=["Add a rate limit middleware (from Project 48) to the pipeline.", "Store projects in a JSON file with the database layer from Project 46.", "Add an audit endpoint, admin only, that returns the log."],
 prompts=prompts("Project Tracker API and client", "explain the order of my middleware and why the error boundary comes first.", "review my API for any route that skips authentication or leaks internal errors.", "add a rate-limit middleware with tests."),
 sampleData={"projects.json": [{"id": 1, "name": "Website refresh", "status": "active", "owner": "Ada Park"}], "users.json": [{"token": "token-ada", "name": "Ada Park", "role": "admin"}]},
 note="Runs in Node.js 18 or later: `node server.js`, then open http://localhost:3000. The tokens are fictional practice values.",
 demo="document.querySelector('#user').value = 'token-cy'; document.querySelector('#user').dispatchEvent(new Event('change'));",
)
