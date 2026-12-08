"""Level 6 projects 56–60: complete applications (CRM, e-commerce admin, developer toolkit, knowledge base, portfolio).
Built with project_kit."""
import json as _json
from project_kit import sec, prompts
from projects_l6a import SCOPE6

# ---------------------------------------------------------------- Project 56
CONTACTS = [
  {"id": "c1", "name": "Mira Chen", "company": "Northwind Studio", "email": "mira@example.com"},
  {"id": "c2", "name": "Tom Alvarez", "company": "Blue Harbor Cafe", "email": "tom@example.com"},
  {"id": "c3", "name": "Priya Nair", "company": "Greenleaf Clinic", "email": "priya@example.com"},
  {"id": "c4", "name": "Sam Okafor", "company": "Atlas Bikes", "email": "sam@example.com"},
]
DEALS = [
  {"id": "d1", "contactId": "c1", "title": "Website redesign", "value": 12000, "stage": "proposal", "lastContact": "2026-06-10", "history": []},
  {"id": "d2", "contactId": "c2", "title": "Online ordering", "value": 4500, "stage": "qualified", "lastContact": "2026-05-20", "history": []},
  {"id": "d3", "contactId": "c3", "title": "Booking system", "value": 8000, "stage": "lead", "lastContact": "2026-06-01", "history": []},
  {"id": "d4", "contactId": "c4", "title": "Spare-parts shop", "value": 6000, "stage": "won", "lastContact": "2026-05-02", "history": []},
  {"id": "d5", "contactId": "c1", "title": "Support plan", "value": 2400, "stage": "lead", "lastContact": "2026-04-28", "history": []},
  {"id": "d6", "contactId": "c2", "title": "Loyalty app", "value": 3000, "stage": "lost", "lastContact": "2026-03-15", "history": []},
]

P56 = dict(
 number=56, level=6, appTitle="Customer Relationship Management System", logicFile="crm.js",
 logicIntro="a small CRM in layers: a repository for each kind of record, a service that owns the sales pipeline rules, and reports (forecast, follow-ups, search). The clock is injected.",
 appIntro="draws the pipeline board, contacts, the forecast and the follow-up list, and handles the forms. You write this file.",
 summary="Manage fictional customers and deals: contacts and deals live in repositories, a CRM service moves deals through the pipeline (lead → qualified → proposal → won or lost) and records history, and reports show the weighted forecast and who needs a follow-up call. 'Today' is a setting, so the follow-up rules can be tested on any date.",
 problem="CRMs are where business rules pile up: which pipeline moves are allowed, what a deal is worth before it closes, who has gone quiet. Putting storage behind a repository, the rules in a service and the date behind an injected clock keeps each rule testable and lets the storage change later (localStorage today, an API tomorrow) without touching the rules.",
 scope=SCOPE6,
 requirements=["Repositories return copies, assign ids (c5, d7, …) and refuse unknown ids.", "Contacts need a name and a valid, unique email.", "Deals move only lead → qualified → proposal → won, with lost possible from any open stage and proposal able to go back to qualified; every move is recorded with the date.", "Forecast: open pipeline, weighted forecast (lead 10%, qualified 30%, proposal 60%) and won value.", "Follow-ups: open deals with no contact for 14 days or more, oldest first, relative to the chosen 'today'.", "Search by deal, company or contact; everything is saved."],
 userStories=["As a salesperson, I want to see my pipeline as columns.", "As a salesperson, I want a list of customers I have not spoken to for two weeks.", "As a manager, I want a realistic forecast, not just the total of every deal."],
 acceptance=["The forecast shows Open $26,900, Weighted $9,590 and Won $6,000.", "Follow-ups list Support plan (48 days), Online ordering (26 days) and Booking system (14 days).", "Booking system can only move to qualified or lost.", "A contact with the email mira@example.com is refused: 'That email is already a contact.'"],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Board, forecast, follow-ups, contacts, forms."}, {"name": "Repositories, service, reports", "file": "crm.js", "role": "createRepository, validateContact, canMove, createCrm, forecast, followUps, searchDeals. Your work."}, {"name": "View", "file": "app.js", "role": "Renders and forwards events. Your work."}],
 flow="Form → validate → repository.add · Move select → crm.moveDeal (canMove? history + lastContact = clock()) → save → render board, forecast, follow-ups",
 html='''
<main class="app wide">
  <h1>Sales CRM</h1>
  <div class="row">
    <div class="field"><label for="today">Pretend today is</label><input id="today" type="date" value="2026-06-15"></div>
    <div class="field" style="flex:1"><label for="search">Search deals</label><input id="search" type="search" autocomplete="off"></div>
  </div>
  <p id="board-error" class="error" role="alert"></p>
  <div id="board" class="board"></div>
  <div class="split">
    <section aria-labelledby="fc-h"><h2 id="fc-h">Forecast</h2><dl id="forecast" class="stats"></dl></section>
    <section aria-labelledby="fu-h"><h2 id="fu-h">Follow up</h2><ul id="followups" class="list"></ul></section>
  </div>
  <h2>New deal</h2>
  <form id="deal-form" class="row" novalidate>
    <div class="field"><label for="deal-contact">Contact</label><select id="deal-contact"></select></div>
    <div class="field"><label for="deal-title">Deal</label><input id="deal-title" autocomplete="off"></div>
    <div class="field"><label for="deal-value">Value ($)</label><input id="deal-value" type="number" min="1"></div>
    <button type="submit">Add deal</button>
  </form>
  <p id="deal-error" class="error" role="alert"></p>
  <h2>Contacts</h2>
  <table class="data"><thead><tr><th scope="col">Name</th><th scope="col">Company</th><th scope="col">Email</th><th scope="col">Deals</th></tr></thead><tbody id="contacts"></tbody></table>
  <form id="contact-form" novalidate aria-describedby="contact-errors">
    <fieldset><legend>New contact</legend>
      <div class="row">
        <div class="field"><label for="c-name">Name</label><input id="c-name" autocomplete="off"></div>
        <div class="field"><label for="c-company">Company</label><input id="c-company" autocomplete="off"></div>
        <div class="field"><label for="c-email">Email</label><input id="c-email" type="email" autocomplete="off"></div>
      </div>
      <button type="submit">Add contact</button>
    </fieldset>
    <ul id="contact-errors" class="error" aria-live="polite"></ul>
  </form>
</main>
''',
 css=".app.wide { max-width: 1040px; }\n.error { color: #b00020; }\n.board { display: grid; grid-template-columns: repeat(5, minmax(150px, 1fr)); gap: 8px; overflow-x: auto; }\n@media (max-width: 700px) { .board { grid-template-columns: 1fr; } }\n.column { background: #f3f5f9; border-radius: 10px; padding: 8px; }\n.column h2 { font-size: 0.95rem; margin: 0 0 6px; }\n.deal { background: #fff; border: 1px solid #dde2ea; border-radius: 8px; padding: 6px; margin: 0 0 6px; list-style: none; }\n.deal select { width: 100%; }\n.column ul { padding: 0; margin: 0; }\n.split { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px; }\n.stats { display: grid; grid-template-columns: auto auto; gap: 4px 12px; }\n.stats dd { margin: 0; font-weight: 700; }\ntable.data { border-collapse: collapse; width: 100%; }\ntable.data td, table.data th { border-bottom: 1px solid #dde2ea; padding: 6px; text-align: left; }",
 logic=[
  sec(0, "", '''
// Fictional customers and deals.
const CONTACTS = %s;
const DEALS = %s;
const STAGES = ["lead", "qualified", "proposal", "won", "lost"];
const PROBABILITY = { lead: 0.1, qualified: 0.3, proposal: 0.6, won: 1, lost: 0 };
const MOVES = { lead: ["qualified", "lost"], qualified: ["proposal", "lost"], proposal: ["won", "lost", "qualified"], won: [], lost: [] };
// Whole days from one ISO date to another (UTC).
const daysBetween = (fromIso, toIso) => Math.round((Date.parse(toIso + "T00:00:00Z") - Date.parse(fromIso + "T00:00:00Z")) / 86400000);
''' % (_json.dumps(CONTACTS, indent=2), _json.dumps(DEALS, indent=2))),
  sec(1, "keep structuredClone copies in a Map; all/get return copies; add assigns prefix + next number (after the highest existing); update merges a patch and throws 'No record <id>.' for unknown ids; remove returns true/false", r'''
// An in-memory repository. Callers never get the stored objects themselves.
function createRepository(items, prefix) {
  const store = new Map(items.map((i) => [i.id, structuredClone(i)]));
  let next = Math.max(0, ...items.map((i) => Number(String(i.id).slice(prefix.length)) || 0)) + 1;
  const copy = (x) => (x ? structuredClone(x) : undefined);
  return {
    all: () => [...store.values()].map(copy),
    get: (id) => copy(store.get(id)),
    add(data) {
      const item = { ...structuredClone(data), id: prefix + next++ };
      store.set(item.id, item);
      return copy(item);
    },
    update(id, patch) {
      if (!store.has(id)) throw new Error("No record " + id + ".");
      const item = { ...store.get(id), ...structuredClone(patch), id };
      store.set(id, item);
      return copy(item);
    },
    remove: (id) => store.delete(id),
  };
}
''', ret="{ all: () => [], get: () => undefined, add: () => null, update: () => null, remove: () => false }"),
  sec(1, "messages: 'Name is required.', 'Enter a valid email like name@example.com.', 'That email is already a contact.' (case-insensitive)", r'''
// Checks a new contact against the existing ones.
function validateContact(data, existing) {
  const errors = [];
  const email = String(data.email || "").trim().toLowerCase();
  if (!String(data.name || "").trim()) errors.push("Name is required.");
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) errors.push("Enter a valid email like name@example.com.");
  else if (existing.some((c) => c.email.toLowerCase() === email)) errors.push("That email is already a contact.");
  return errors;
}
''', ret="[]"),
  sec(2, "true when MOVES[from] includes to", r'''
// Is this pipeline move allowed?
function canMove(from, to) {
  return (MOVES[from] || []).includes(to);
}
''', ret="false"),
  sec(2, "addDeal (contact must exist: 'Choose a contact.'; title: 'Give the deal a title.'; value > 0: 'Value must be more than 0.') starts at lead with lastContact = clock(); moveDeal checks canMove ('Cannot move a deal from x to y.'), adds { from, to, on } to history and sets lastContact; logActivity sets lastContact; pipeline() groups deals by stage with their contact", r'''
// The CRM service: owns the pipeline rules. Repositories and the clock are injected.
function createCrm({ contacts, deals, clock }) {
  return {
    addDeal({ contactId, title, value }) {
      if (!contacts.get(contactId)) throw new Error("Choose a contact.");
      if (!String(title || "").trim()) throw new Error("Give the deal a title.");
      if (!(Number(value) > 0)) throw new Error("Value must be more than 0.");
      return deals.add({ contactId, title: String(title).trim(), value: Number(value), stage: "lead", lastContact: clock(), history: [] });
    },
    moveDeal(id, to) {
      const d = deals.get(id);
      if (!d) throw new Error("No record " + id + ".");
      if (!canMove(d.stage, to)) throw new Error("Cannot move a deal from " + d.stage + " to " + to + ".");
      return deals.update(id, { stage: to, lastContact: clock(), history: [...d.history, { from: d.stage, to, on: clock() }] });
    },
    logActivity(id) {
      return deals.update(id, { lastContact: clock() });
    },
    pipeline() {
      const out = Object.fromEntries(STAGES.map((s) => [s, []]));
      for (const d of deals.all()) out[d.stage].push({ ...d, contact: contacts.get(d.contactId) });
      return out;
    },
  };
}
''', ret="{ addDeal: () => null, moveDeal: () => null, logActivity: () => null, pipeline: () => Object.fromEntries(STAGES.map((s) => [s, []])) }"),
  sec(3, "{ open: value of lead/qualified/proposal deals, weighted: Σ value × PROBABILITY (rounded), won }", r'''
// What is the pipeline worth?
function forecast(deals) {
  const open = deals.filter((d) => d.stage !== "won" && d.stage !== "lost");
  return {
    open: open.reduce((s, d) => s + d.value, 0),
    weighted: Math.round(open.reduce((s, d) => s + d.value * PROBABILITY[d.stage], 0)),
    won: deals.filter((d) => d.stage === "won").reduce((s, d) => s + d.value, 0),
  };
}
''', ret="{ open: 0, weighted: 0, won: 0 }"),
  sec(3, "open deals with daysBetween(lastContact, today) >= days, as { id, title, daysSince }, most days first", r'''
// Deals that need a call.
function followUps(deals, todayIso, days = 14) {
  return deals
    .filter((d) => d.stage !== "won" && d.stage !== "lost")
    .map((d) => ({ id: d.id, title: d.title, daysSince: daysBetween(d.lastContact, todayIso) }))
    .filter((d) => d.daysSince >= days)
    .sort((a, b) => b.daysSince - a.daysSince);
}
''', ret="[]"),
  sec(3, "ids of deals whose title, contact name or company contains the query (case-insensitive); every id for an empty query", r'''
// Search deals by deal title, contact name or company.
function searchDeals(deals, contacts, query) {
  const q = query.trim().toLowerCase();
  return deals
    .filter((d) => {
      if (!q) return true;
      const c = contacts.find((x) => x.id === d.contactId) || {};
      return [d.title, c.name, c.company].some((v) => String(v || "").toLowerCase().includes(q));
    })
    .map((d) => d.id);
}
''', ret="deals.map((d) => d.id)"),
 ],
 app=[
  sec(0, "", '''
const KEY = "jspa-crm";
const $ = (id) => document.querySelector("#" + id);
const money = new Intl.NumberFormat("en-US", { style: "currency", currency: "USD", maximumFractionDigits: 0 });
const saved = loadSaved();
const contacts = createRepository(saved.contacts, "c");
const deals = createRepository(saved.deals, "d");
const crm = createCrm({ contacts, deals, clock: () => $("today").value });
const LABELS = { lead: "Lead", qualified: "Qualified", proposal: "Proposal", won: "Won", lost: "Lost" };
'''),
  sec(1, "a row per contact: name, company, email, number of deals; also fill #deal-contact with one option per contact", '''
// Contacts table and the contact choices for new deals.
function renderContacts() {
  const all = deals.all();
  $("contacts").replaceChildren(...contacts.all().map((c) => {
    const tr = document.createElement("tr");
    for (const v of [c.name, c.company, c.email, String(all.filter((d) => d.contactId === c.id).length)]) tr.append(Object.assign(document.createElement("td"), { textContent: v }));
    return tr;
  }));
  $("deal-contact").replaceChildren(...contacts.all().map((c) => Object.assign(document.createElement("option"), { value: c.id, textContent: c.name + " (" + c.company + ")" })));
}
'''),
  sec(1, "validateContact(form, contacts.all()); show the messages or contacts.add, save, reset and render", '''
// The new-contact form.
function bindContactForm() {
  $("contact-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const data = { name: $("c-name").value.trim(), company: $("c-company").value.trim(), email: $("c-email").value.trim().toLowerCase() };
    const errors = validateContact(data, contacts.all());
    $("contact-errors").replaceChildren(...errors.map((e) => Object.assign(document.createElement("li"), { textContent: e })));
    if (errors.length) return;
    contacts.add(data);
    save();
    $("contact-form").reset();
    render();
  });
}
'''),
  sec(2, "a .column per stage: h2 'Proposal (1) · $12,000', then a li.deal per deal (title, company, value) with a 'Move <title> to' select listing MOVES for its stage (data-deal); hide cards not in searchDeals", '''
// The pipeline board.
function renderBoard() {
  const p = crm.pipeline();
  const visible = new Set(searchDeals(deals.all(), contacts.all(), $("search").value));
  $("board").replaceChildren(...STAGES.map((stage) => {
    const col = Object.assign(document.createElement("section"), { className: "column" });
    col.dataset.stage = stage;
    const total = p[stage].reduce((s, d) => s + d.value, 0);
    const list = document.createElement("ul");
    list.append(...p[stage].map((d) => {
      const li = Object.assign(document.createElement("li"), { className: "deal" });
      li.dataset.id = d.id;
      li.hidden = !visible.has(d.id);
      li.append(Object.assign(document.createElement("strong"), { textContent: d.title }), Object.assign(document.createElement("div"), { className: "small", textContent: d.contact.company + " · " + money.format(d.value) }));
      if (MOVES[stage].length) {
        const select = document.createElement("select");
        select.dataset.deal = d.id;
        select.setAttribute("aria-label", "Move " + d.title + " to");
        select.append(Object.assign(document.createElement("option"), { value: "", textContent: "Move to…" }), ...MOVES[stage].map((s) => Object.assign(document.createElement("option"), { value: s, textContent: LABELS[s] })));
        li.append(select);
      }
      return li;
    }));
    col.append(Object.assign(document.createElement("h2"), { textContent: LABELS[stage] + " (" + p[stage].length + ") · " + money.format(total) }), list);
    return col;
  }));
}
'''),
  sec(2, "select change → crm.moveDeal in try/catch (errors in #board-error); deal form → crm.addDeal in try/catch (errors in #deal-error); save and render on success", '''
// Moving deals and adding new ones.
function bindDeals() {
  $("board").addEventListener("change", (event) => {
    const select = event.target.closest("[data-deal]");
    if (!select || !select.value) return;
    try {
      crm.moveDeal(select.dataset.deal, select.value);
      $("board-error").textContent = "";
    } catch (error) {
      $("board-error").textContent = error.message;
      return;
    }
    save();
    render();
  });
  $("deal-form").addEventListener("submit", (event) => {
    event.preventDefault();
    try {
      crm.addDeal({ contactId: $("deal-contact").value, title: $("deal-title").value, value: $("deal-value").value });
    } catch (error) {
      $("deal-error").textContent = error.message;
      return;
    }
    $("deal-error").textContent = "";
    $("deal-form").reset();
    save();
    render();
  });
}
'''),
  sec(3, "#forecast: dt/dd pairs 'Open pipeline', 'Weighted forecast', 'Won'", '''
// The forecast panel.
function renderForecast() {
  const f = forecast(deals.all());
  $("forecast").replaceChildren(...[["Open pipeline", f.open], ["Weighted forecast", f.weighted], ["Won", f.won]].flatMap(([k, v]) => [Object.assign(document.createElement("dt"), { textContent: k }), Object.assign(document.createElement("dd"), { textContent: money.format(v) })]));
}
'''),
  sec(3, "li per follow-up: '<title> · <company> · n days' and a 'Log a call' button (data-log); 'Everyone is up to date.' when empty", '''
// Who needs a call.
function renderFollowUps() {
  const list = followUps(deals.all(), $("today").value);
  $("followups").replaceChildren(...(list.length ? list.map((f) => {
    const li = document.createElement("li");
    const company = contacts.get(deals.get(f.id).contactId).company;
    const b = Object.assign(document.createElement("button"), { type: "button", textContent: "Log a call" });
    b.dataset.log = f.id;
    b.setAttribute("aria-label", "Log a call for " + f.title);
    li.append(Object.assign(document.createElement("span"), { textContent: f.title + " · " + company + " · " + f.daysSince + " days " }), b);
    return li;
  }) : [Object.assign(document.createElement("li"), { textContent: "Everyone is up to date." })]));
}
'''),
  sec(3, "Log a call → crm.logActivity, save, render; #today and #search changes re-render", '''
// Follow-ups, today and search.
function bindReports() {
  $("followups").addEventListener("click", (event) => {
    const b = event.target.closest("[data-log]");
    if (!b) return;
    crm.logActivity(b.dataset.log);
    save();
    render();
  });
  $("today").addEventListener("change", render);
  $("search").addEventListener("input", renderBoard);
}
'''),
  sec(3, "write { contacts: contacts.all(), deals: deals.all() } to KEY", '''
// Saves both repositories.
function save() {
  localStorage.setItem(KEY, JSON.stringify({ contacts: contacts.all(), deals: deals.all() }));
}
'''),
  sec(3, "parse KEY in try/catch; use it when contacts and deals are arrays; otherwise { contacts: CONTACTS, deals: DEALS }", '''
// Loads saved records.
function loadSaved() {
  try {
    const s = JSON.parse(localStorage.getItem(KEY));
    if (s && Array.isArray(s.contacts) && Array.isArray(s.deals)) return s;
  } catch (e) {
    // fall through to the sample data
  }
  return { contacts: CONTACTS, deals: DEALS };
}
''', ret="{ contacts: CONTACTS, deals: DEALS }"),
  sec(0, "", '''
function render() {
  renderContacts();
  renderBoard();
  renderForecast();
  renderFollowUps();
}
bindContactForm();
bindDeals();
bindReports();
render();
'''),
 ],
 tests=[
  dict(stage=1, name="Repositories return copies and assign ids", kind="value", expr="(() => { const r = createRepository(CONTACTS, 'c'); const a = r.get('c1'); a.name = 'Changed'; const added = r.add({ name: 'Lee Park', email: 'lee@example.com' }); const u = r.update('c2', { company: 'Harbor Cafe' }); let err = ''; try { r.update('c99', {}); } catch (e) { err = e.message; } return [r.get('c1').name, added.id, u.company, u.name, r.remove('c3'), r.remove('c3'), r.all().length, err, CONTACTS.length]; })()", expect=["Mira Chen", "c5", "Harbor Cafe", "Tom Alvarez", True, False, 4, "No record c99.", 4]),
  dict(stage=1, name="Contact validation", kind="value", expr="[validateContact({ name: '', email: 'nope' }, CONTACTS), validateContact({ name: 'Mira', email: 'MIRA@example.com' }, CONTACTS), validateContact({ name: 'Lee', email: 'lee@example.com' }, CONTACTS)]", expect=[["Name is required.", "Enter a valid email like name@example.com."], ["That email is already a contact."], []]),
  dict(stage=2, name="Allowed moves", kind="value", expr="[canMove('lead', 'qualified'), canMove('lead', 'won'), canMove('proposal', 'qualified'), canMove('won', 'lost'), canMove('nope', 'lead')]", expect=[True, False, True, False, False]),
  dict(stage=2, name="The CRM service", kind="value", expr="(() => { let today = '2026-06-15'; const crm = createCrm({ contacts: createRepository(CONTACTS, 'c'), deals: createRepository(DEALS, 'd'), clock: () => today }); const msg = (f) => { try { f(); return 'ok'; } catch (e) { return e.message; } }; const moved = crm.moveDeal('d3', 'qualified'); today = '2026-06-16'; const added = crm.addDeal({ contactId: 'c4', title: ' Repairs ', value: '900' }); const p = crm.pipeline(); return [moved.history, moved.lastContact, added, msg(() => crm.moveDeal('d3', 'won')), msg(() => crm.addDeal({ contactId: 'zz', title: 'x', value: 1 })), msg(() => crm.addDeal({ contactId: 'c1', title: ' ', value: 1 })), msg(() => crm.addDeal({ contactId: 'c1', title: 'x', value: 0 })), Object.values(p).map((x) => x.length), p.qualified[0].contact.name]; })()", expect=[[{"from": "lead", "to": "qualified", "on": "2026-06-15"}], "2026-06-15", {"contactId": "c4", "title": "Repairs", "value": 900, "stage": "lead", "lastContact": "2026-06-16", "history": [], "id": "d7"}, "Cannot move a deal from qualified to won.", "Choose a contact.", "Give the deal a title.", "Value must be more than 0.", [2, 2, 1, 1, 1], "Tom Alvarez"]),
  dict(stage=3, name="Forecast", kind="value", expr="[forecast(DEALS), forecast([])]", expect=[{"open": 26900, "weighted": 9590, "won": 6000}, {"open": 0, "weighted": 0, "won": 0}]),
  dict(stage=3, name="Follow-ups depend on the date", kind="value", expr="[followUps(DEALS, '2026-06-15'), followUps(DEALS, '2026-05-01').length, daysBetween('2026-02-27', '2026-03-01')]", expect=[[{"id": "d5", "title": "Support plan", "daysSince": 48}, {"id": "d2", "title": "Online ordering", "daysSince": 26}, {"id": "d3", "title": "Booking system", "daysSince": 14}], 0, 2]),
  dict(stage=3, name="Search", kind="value", expr="[searchDeals(DEALS, CONTACTS, 'northwind'), searchDeals(DEALS, CONTACTS, 'PRIYA'), searchDeals(DEALS, CONTACTS, ' ').length, searchDeals(DEALS, CONTACTS, 'zzz')]", expect=[["d1", "d5"], ["d3"], 6, []]),
 ],
 ui=[
  dict(stage=1, name="Contacts and validation", kind="check", code="const rows = document.querySelectorAll('#contacts tr'); document.querySelector('#c-name').value = 'Mira C'; document.querySelector('#c-email').value = 'mira@example.com'; document.querySelector('#contact-form').requestSubmit(); const err = document.querySelector('#contact-errors').textContent; document.querySelector('#c-name').value = 'Lee Park'; document.querySelector('#c-company').value = 'Park Florists'; document.querySelector('#c-email').value = 'lee@example.com'; document.querySelector('#contact-form').requestSubmit(); return rows.length === 4 && rows[0].cells[3].textContent === '2' && err === 'That email is already a contact.' && document.querySelectorAll('#contacts tr').length === 5 && document.querySelectorAll('#deal-contact option').length === 5", expectText="duplicate refused, then 5 contacts"),
  dict(stage=2, name="The pipeline board", kind="check", code="const col = (s) => document.querySelector('.column[data-stage=' + s + ']'); const options = [...document.querySelectorAll('[data-deal=d3] option')].map((o) => o.value).join(); return col('proposal').querySelector('h2').textContent === 'Proposal (1) · $12,000' && col('lead').querySelectorAll('.deal').length === 2 && options === ',qualified,lost' && !col('won').querySelector('select')", expectText="'Proposal (1) · $12,000'; lead can go to qualified or lost"),
  dict(stage=2, name="Moving and adding deals", kind="check", code="const s = document.querySelector('[data-deal=d3]'); s.value = 'qualified'; s.dispatchEvent(new Event('change', { bubbles: true })); document.querySelector('#deal-form').requestSubmit(); const err = document.querySelector('#deal-error').textContent; document.querySelector('#deal-contact').value = 'c4'; document.querySelector('#deal-title').value = 'Repairs'; document.querySelector('#deal-value').value = '900'; document.querySelector('#deal-form').requestSubmit(); return document.querySelector('.column[data-stage=qualified] h2').textContent === 'Qualified (2) · $12,500' && err === 'Give the deal a title.' && document.querySelector('.column[data-stage=lead] h2').textContent === 'Lead (2) · $3,300'", expectText="Booking system qualified; Repairs added"),
  dict(stage=3, name="Forecast and follow-ups", kind="check", code="const dd = [...document.querySelectorAll('#forecast dd')].map((d) => d.textContent).join('|'); const items = [...document.querySelectorAll('#followups li')].map((li) => li.querySelector('span').textContent.trim()); return dd === '$27,800|$11,280|$6,000' && items.join('|') === 'Support plan · Northwind Studio · 48 days|Online ordering · Blue Harbor Cafe · 26 days'", expectText="'$27,800|$11,280|$6,000' after the moves"),
  dict(stage=3, name="Logging a call and changing today", kind="check", code="document.querySelector('[data-log=d5]').click(); const left = document.querySelectorAll('#followups [data-log]').length; const today = document.querySelector('#today'); today.value = '2026-05-01'; today.dispatchEvent(new Event('change')); const none = document.querySelector('#followups').textContent; today.value = '2026-06-15'; today.dispatchEvent(new Event('change')); const search = document.querySelector('#search'); search.value = 'atlas'; search.dispatchEvent(new Event('input')); const shown = [...document.querySelectorAll('.deal')].filter((d) => !d.hidden).length; search.value = ''; search.dispatchEvent(new Event('input')); return left === 1 && none === 'Everyone is up to date.' && shown === 2 && JSON.parse(localStorage.getItem('jspa-crm')).deals.find((d) => d.id === 'd5').lastContact === '2026-06-15'", expectText="one follow-up left; search finds Atlas Bikes' deals"),
 ],
 stages=[
  dict(n=1, slug="repositories", title="Repositories", lessons=["lesson-133", "lesson-129"], goal="Store records behind a repository that hands out copies.", concepts=["repository pattern", "defensive copies", "id generation"],
       steps=["Read CONTACTS and DEALS.", "Implement createRepository and validateContact.", "Implement renderContacts and bindContactForm.", "Run the tests."]),
  dict(n=2, slug="pipeline-service", title="The pipeline service", lessons=["lesson-133", "lesson-134"], goal="Put the pipeline rules in a service with an injected clock.", concepts=["service layer", "state machines", "dependency injection"],
       steps=["Implement canMove and createCrm.", "Implement renderBoard and bindDeals.", "Move a deal and add one.", "Run the tests."]),
  dict(n=3, slug="reports", title="Reports and follow-ups", lessons=["lesson-128", "lesson-141"], goal="Report what the pipeline is worth and who needs a call.", concepts=["weighted forecasts", "date logic with an injected today", "search"],
       steps=["Implement forecast, followUps and searchDeals.", "Implement renderForecast, renderFollowUps, bindReports, save and loadSaved.", "Change 'today' and log a call.", "Run all the tests."]),
 ],
 troubleshooting=[("Changing a deal object changes the stored deal.", "The repository must return structuredClone copies."), ("Follow-ups change every day.", "Use the injected today, never new Date(), inside followUps."), ("A deal jumps from lead to won.", "moveDeal must check canMove before updating.")],
 extensions=["Add notes to each deal's history.", "Swap the repositories for ones that call a REST API; the service should not change.", "Show the win rate per month from the history."],
 prompts=prompts("Customer Relationship Management System", "explain what the repository protects me from.", "check moveDeal and canMove for moves that should not be possible.", "replace createRepository with a version backed by fetch, keeping the same methods."),
 sampleData={"contacts.json": CONTACTS, "deals.json": DEALS},
 demo="const s = document.querySelector('[data-deal=d3]'); s.value = 'qualified'; s.dispatchEvent(new Event('change', { bubbles: true }));",
)

# ---------------------------------------------------------------- Project 57
PRODUCTS = [
  {"sku": "LAMP", "name": "Desk lamp", "price": 2499, "stock": 12, "category": "home", "reorderAt": 5},
  {"sku": "NOTE", "name": "Notebook", "price": 450, "stock": 40, "category": "office", "reorderAt": 15},
  {"sku": "MUG", "name": "Camping mug", "price": 975, "stock": 4, "category": "outdoor", "reorderAt": 5},
  {"sku": "PENS", "name": "Gel pens", "price": 325, "stock": 25, "category": "office", "reorderAt": 10},
  {"sku": "POT", "name": "Plant pot", "price": 1500, "stock": 3, "category": "home", "reorderAt": 3},
]
ORDERS = [
  {"id": "o1001", "customer": "Ada Park", "date": "2026-06-01", "status": "pending", "promo": "NONE", "items": [{"sku": "LAMP", "qty": 1}, {"sku": "NOTE", "qty": 2}]},
  {"id": "o1002", "customer": "Ben Ito", "date": "2026-06-02", "status": "paid", "promo": "BULK", "items": [{"sku": "PENS", "qty": 10}, {"sku": "NOTE", "qty": 5}]},
  {"id": "o1003", "customer": "Cy Moreau", "date": "2026-06-03", "status": "shipped", "promo": "SAVE10", "items": [{"sku": "POT", "qty": 2}]},
  {"id": "o1004", "customer": "Dee Rao", "date": "2026-06-04", "status": "pending", "promo": "NONE", "items": [{"sku": "MUG", "qty": 6}]},
  {"id": "o1005", "customer": "Eli Shaw", "date": "2026-06-05", "status": "delivered", "promo": "SHIPFREE", "items": [{"sku": "LAMP", "qty": 2}]},
]

P57 = dict(
 number=57, level=6, appTitle="E-Commerce Management Platform", logicFile="shop.js",
 logicIntro="a shop back office: inventory rules, promotion strategies, order pricing in cents, an order state machine that reserves and returns stock, and a sales report.",
 appIntro="draws the inventory, the order list, the order detail with its actions and the sales report. You write this file.",
 summary="Run a fictional online shop's back office: watch stock and restock low items, price orders with promotions, shipping and tax, move orders through pending → paid → shipped → delivered (or cancelled and refunded) with stock reserved and returned automatically, and read the sales report.",
 problem="An order is more than a total. Payment must reserve stock (and fail clearly when there is not enough), a refund must put it back, promotions must be applied the same way everywhere, and money must be exact. Working in cents, keeping promotions as strategies and making status changes go through one transition function keeps all of that correct.",
 scope=SCOPE6,
 requirements=["Prices are whole cents; formatting happens only in the view.", "Low stock = stock at or below the reorder level; restocking adds units.", "Promotions are strategies: NONE, SAVE10 (10% off), BULK (15% off lines of 5 or more), SHIPFREE (no shipping).", "Shipping is $5.99 under $50 after discounts; tax is 13% of the discounted subtotal.", "Orders move pending → paid → shipped → delivered; pending can be cancelled; paid and delivered orders can be refunded. Paying reserves stock, refunding a paid order returns it.", "The sales report counts paid, shipped and delivered orders: revenue, orders per status, average order and best seller."],
 userStories=["As a shop owner, I want to know what to reorder.", "As a shop owner, I want payment to fail when an item is out of stock.", "As a manager, I want revenue and the best seller at a glance."],
 acceptance=["Inventory flags Camping mug and Plant pot as low stock.", "Order o1001 totals $44.40 (subtotal $33.99, shipping $5.99, tax $4.42).", "Paying o1004 shows 'Only 4 left of Camping mug.'", "The report shows revenue $151.79 from 3 orders and best seller Gel pens (10)."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Inventory, orders, detail, report."}, {"name": "Domain", "file": "shop.js", "role": "Inventory, promotions, pricing, transitions, report. Your work."}, {"name": "View", "file": "app.js", "role": "Renders state and forwards events. Your work."}],
 flow="Pay → transition(order, 'paid', products) → reserveStock (enough?) → new order + products → save → render inventory, orders, report",
 html='''
<main class="app wide">
  <h1>Shop Admin</h1>
  <p id="error" class="error" role="alert"></p>
  <h2>Inventory</h2>
  <table class="data"><thead><tr><th scope="col">SKU</th><th scope="col">Product</th><th scope="col">Price</th><th scope="col">Stock</th><th scope="col"><span class="sr-only">Actions</span></th></tr></thead><tbody id="inventory"></tbody></table>
  <div class="split">
    <section aria-labelledby="orders-h"><h2 id="orders-h">Orders</h2><ul id="orders" class="list"></ul></section>
    <section id="detail" aria-labelledby="detail-h"><h2 id="detail-h">Order</h2>
      <p id="detail-meta"></p>
      <div class="field"><label for="promo">Promotion</label><select id="promo"><option value="NONE">None</option><option value="SAVE10">SAVE10: 10% off</option><option value="BULK">BULK: 15% off lines of 5+</option><option value="SHIPFREE">SHIPFREE: free shipping</option></select></div>
      <table class="data"><tbody id="lines"></tbody></table>
      <dl id="totals" class="stats"></dl>
      <div id="actions" class="row"></div>
    </section>
  </div>
  <h2>Sales report</h2>
  <dl id="report" class="stats"></dl>
</main>
''',
 css=".app.wide { max-width: 980px; }\n.error { color: #b00020; }\n.split { display: grid; grid-template-columns: minmax(240px, 1fr) 2fr; gap: 16px; }\n@media (max-width: 700px) { .split { grid-template-columns: 1fr; } }\ntable.data { border-collapse: collapse; width: 100%; }\ntable.data td, table.data th { border-bottom: 1px solid #dde2ea; padding: 6px; text-align: left; }\n.badge { background: #fff1d6; color: #7a4a00; border-radius: 99px; padding: 1px 8px; font-size: 0.85rem; margin-left: 6px; }\n.stats { display: grid; grid-template-columns: auto auto; gap: 4px 12px; }\n.stats dd { margin: 0; font-weight: 700; }\n#orders button { width: 100%; text-align: left; }\n[aria-current=true] { outline: 2px solid #3b5bdb; }\n.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }",
 logic=[
  sec(0, "", '''
// Fictional products (prices in cents) and orders.
const PRODUCTS = %s;
const ORDERS = %s;
const SHIPPING = 599;
const FREE_SHIPPING_FROM = 5000;
const TAX_RATE = 0.13;
const FLOW = { pending: ["paid", "cancelled"], paid: ["shipped", "refunded"], shipped: ["delivered"], delivered: ["refunded"], cancelled: [], refunded: [] };
const COUNTED = ["paid", "shipped", "delivered"];
''' % (_json.dumps(PRODUCTS, indent=2), _json.dumps(ORDERS, indent=2))),
  sec(1, "products at or below reorderAt as { sku, name, stock }", r'''
// What needs reordering.
function lowStock(products) {
  return products.filter((p) => p.stock <= p.reorderAt).map((p) => ({ sku: p.sku, name: p.name, stock: p.stock }));
}
''', ret="[]"),
  sec(1, "qty must be a positive whole number ('Restock with a whole number above 0.'); return new products with stock + qty", r'''
// Adds stock (pure).
function restock(products, sku, qty) {
  if (!Number.isInteger(qty) || qty <= 0) throw new Error("Restock with a whole number above 0.");
  return products.map((p) => (p.sku === sku ? { ...p, stock: p.stock + qty } : p));
}
''', ret="products"),
  sec(1, "check every item first ('Only n left of <name>.', 'Unknown product <sku>.'); then return new products with the quantities taken off (sign = -1 returns them)", r'''
// Takes (or with sign -1, returns) stock for order items. All or nothing.
function reserveStock(products, items, sign = 1) {
  for (const item of items) {
    const p = products.find((x) => x.sku === item.sku);
    if (!p) throw new Error("Unknown product " + item.sku + ".");
    if (sign > 0 && p.stock < item.qty) throw new Error("Only " + p.stock + " left of " + p.name + ".");
  }
  return products.map((p) => {
    const qty = items.filter((i) => i.sku === p.sku).reduce((s, i) => s + i.qty, 0);
    return qty ? { ...p, stock: p.stock - sign * qty } : p;
  });
}
''', ret="products"),
  sec(2, "an object of promotion strategies { label, discount(lines) → cents, freeShipping }: NONE, SAVE10 (10% of the subtotal, rounded), BULK (15% of each line with qty >= 5, rounded per line), SHIPFREE", r'''
// Factory for promotion strategies.
function makePromos() {
  const sum = (lines) => lines.reduce((s, l) => s + l.total, 0);
  return {
    NONE: { label: "No promotion", discount: () => 0, freeShipping: false },
    SAVE10: { label: "10% off", discount: (lines) => Math.round(sum(lines) * 0.1), freeShipping: false },
    BULK: { label: "15% off lines of 5 or more", discount: (lines) => lines.filter((l) => l.qty >= 5).reduce((s, l) => s + Math.round(l.total * 0.15), 0), freeShipping: false },
    SHIPFREE: { label: "Free shipping", discount: () => 0, freeShipping: true },
  };
}
''', ret="{}"),
  sec(0, "", '''
const PROMOS = makePromos();
'''),
  sec(2, "lines { sku, name, qty, unit, total }; unknown promo → Error('Unknown promo code \"X\".'); discount from the strategy; shipping SHIPPING below FREE_SHIPPING_FROM after discount (0 with freeShipping); tax = round(net × TAX_RATE); total = net + shipping + tax", r'''
// Prices an order in cents.
function priceOrder(order, products) {
  const promo = PROMOS[order.promo || "NONE"];
  if (!promo) throw new Error('Unknown promo code "' + order.promo + '".');
  const lines = order.items.map((i) => {
    const p = products.find((x) => x.sku === i.sku);
    if (!p) throw new Error("Unknown product " + i.sku + ".");
    return { sku: p.sku, name: p.name, qty: i.qty, unit: p.price, total: p.price * i.qty };
  });
  const subtotal = lines.reduce((s, l) => s + l.total, 0);
  const discount = promo.discount(lines);
  const net = subtotal - discount;
  const shipping = promo.freeShipping || net >= FREE_SHIPPING_FROM ? 0 : SHIPPING;
  const tax = Math.round(net * TAX_RATE);
  return { lines, subtotal, discount, shipping, tax, total: net + shipping + tax };
}
''', ret="{ lines: [], subtotal: 0, discount: 0, shipping: 0, tax: 0, total: 0 }"),
  sec(3, "FLOW[order.status] must include to ('Cannot change an order from x to y.'); paid reserves stock, refunded from paid returns it; return { order: { ...order, status: to }, products }", r'''
// The only way an order changes status.
function transition(order, to, products) {
  if (!(FLOW[order.status] || []).includes(to)) throw new Error("Cannot change an order from " + order.status + " to " + to + ".");
  let next = products;
  if (to === "paid") next = reserveStock(products, order.items);
  if (to === "refunded" && order.status === "paid") next = reserveStock(products, order.items, -1);
  return { order: { ...order, status: to }, products: next };
}
''', ret="{ order, products }"),
  sec(3, "for COUNTED orders: revenue (Σ totals), count, average (rounded), best seller { sku, name, qty } (most units); byStatus counts every order", r'''
// The sales report.
function salesReport(orders, products) {
  const counted = orders.filter((o) => COUNTED.includes(o.status));
  const revenue = counted.reduce((s, o) => s + priceOrder(o, products).total, 0);
  const units = {};
  for (const o of counted) for (const i of o.items) units[i.sku] = (units[i.sku] || 0) + i.qty;
  const [sku, qty] = Object.entries(units).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))[0] || [null, 0];
  const byStatus = {};
  for (const o of orders) byStatus[o.status] = (byStatus[o.status] || 0) + 1;
  return { revenue, count: counted.length, average: counted.length ? Math.round(revenue / counted.length) : 0, bestSeller: sku ? { sku, name: products.find((p) => p.sku === sku).name, qty } : null, byStatus };
}
''', ret="{ revenue: 0, count: 0, average: 0, bestSeller: null, byStatus: {} }"),
 ],
 app=[
  sec(0, "", '''
const KEY = "jspa-shop";
const $ = (id) => document.querySelector("#" + id);
const usd = (cents) => new Intl.NumberFormat("en-US", { style: "currency", currency: "USD" }).format(cents / 100);
let state = loadState();
let selectedId = state.orders[0].id;
const selected = () => state.orders.find((o) => o.id === selectedId);
'''),
  sec(1, "a row per product: sku, name, price, stock (+ a 'Low stock' badge), and a 'Restock 10' button (data-restock, aria-label naming the product)", '''
// The inventory table.
function renderInventory() {
  const low = new Set(lowStock(state.products).map((p) => p.sku));
  $("inventory").replaceChildren(...state.products.map((p) => {
    const tr = document.createElement("tr");
    tr.dataset.sku = p.sku;
    const stock = document.createElement("td");
    stock.append(String(p.stock));
    if (low.has(p.sku)) stock.append(Object.assign(document.createElement("span"), { className: "badge", textContent: "Low stock" }));
    const b = Object.assign(document.createElement("button"), { type: "button", textContent: "Restock 10" });
    b.dataset.restock = p.sku;
    b.setAttribute("aria-label", "Restock 10 " + p.name);
    const action = document.createElement("td");
    action.append(b);
    tr.append(...[p.sku, p.name, usd(p.price)].map((v) => Object.assign(document.createElement("td"), { textContent: v })), stock, action);
    return tr;
  }));
}
'''),
  sec(1, "Restock buttons → state.products = restock(…, 10), save, render", '''
// Restocking.
function bindInventory() {
  $("inventory").addEventListener("click", (event) => {
    const b = event.target.closest("[data-restock]");
    if (!b) return;
    state = { ...state, products: restock(state.products, b.dataset.restock, 10) };
    save();
    render();
  });
}
'''),
  sec(2, "a button per order 'o1001 · Ada Park · pending · $44.40' (data-order, aria-current on the selected one)", '''
// The order list.
function renderOrders() {
  $("orders").replaceChildren(...state.orders.map((o) => {
    const li = document.createElement("li");
    const b = Object.assign(document.createElement("button"), { type: "button", textContent: o.id + " · " + o.customer + " · " + o.status + " · " + usd(priceOrder(o, state.products).total) });
    b.dataset.order = o.id;
    b.setAttribute("aria-current", String(o.id === selectedId));
    li.append(b);
    return li;
  }));
}
'''),
  sec(2, "#detail-meta '<id> · <customer> · <date> · <status>'; #promo value; a row per line 'qty × name', unit and total; #totals Subtotal, Discount (−), Shipping, Tax, Total; then renderActions(order)", '''
// The selected order.
function renderDetail() {
  const o = selected();
  const price = priceOrder(o, state.products);
  $("detail-meta").textContent = o.id + " · " + o.customer + " · " + o.date + " · " + o.status;
  $("promo").value = o.promo;
  $("promo").disabled = o.status !== "pending";
  $("lines").replaceChildren(...price.lines.map((l) => {
    const tr = document.createElement("tr");
    for (const v of [l.qty + " × " + l.name, usd(l.unit), usd(l.total)]) tr.append(Object.assign(document.createElement("td"), { textContent: v }));
    return tr;
  }));
  $("totals").replaceChildren(...[["Subtotal", usd(price.subtotal)], ["Discount", "−" + usd(price.discount)], ["Shipping", usd(price.shipping)], ["Tax", usd(price.tax)], ["Total", usd(price.total)]].flatMap(([k, v]) => [Object.assign(document.createElement("dt"), { textContent: k }), Object.assign(document.createElement("dd"), { textContent: v })]));
  renderActions(o);
}
'''),
  sec(2, "order buttons select an order; the promo select updates the selected (pending) order", '''
// Choosing orders and promotions.
function bindOrders() {
  $("orders").addEventListener("click", (event) => {
    const b = event.target.closest("[data-order]");
    if (!b) return;
    selectedId = b.dataset.order;
    $("error").textContent = "";
    render();
  });
  $("promo").addEventListener("change", () => {
    state = { ...state, orders: state.orders.map((o) => (o.id === selectedId ? { ...o, promo: $("promo").value } : o)) };
    save();
    render();
  });
}
'''),
  sec(3, "#actions gets a button per allowed next status ('Mark paid', 'Mark shipped', …) with data-to", '''
// Buttons for the allowed status changes.
function renderActions(order) {
  $("actions").replaceChildren(...FLOW[order.status].map((to) => {
    const b = Object.assign(document.createElement("button"), { type: "button", textContent: "Mark " + to });
    b.dataset.to = to;
    return b;
  }));
}
'''),
  sec(3, "action buttons → transition in try/catch; errors go to #error; success replaces the order and products, saves and renders", '''
// Changing an order's status.
function bindActions() {
  $("actions").addEventListener("click", (event) => {
    const b = event.target.closest("[data-to]");
    if (!b) return;
    try {
      const result = transition(selected(), b.dataset.to, state.products);
      state = { products: result.products, orders: state.orders.map((o) => (o.id === selectedId ? result.order : o)) };
      $("error").textContent = "";
    } catch (error) {
      $("error").textContent = error.message;
      return;
    }
    save();
    render();
  });
}
'''),
  sec(3, "#report: Revenue, Orders counted, Average order, Best seller 'Gel pens (10)', and 'Pending', 'Paid', … counts", '''
// The sales report.
function renderReport() {
  const r = salesReport(state.orders, state.products);
  const rows = [["Revenue", usd(r.revenue)], ["Orders counted", String(r.count)], ["Average order", usd(r.average)], ["Best seller", r.bestSeller ? r.bestSeller.name + " (" + r.bestSeller.qty + ")" : "—"], ...Object.entries(r.byStatus).map(([k, v]) => [k[0].toUpperCase() + k.slice(1), String(v)])];
  $("report").replaceChildren(...rows.flatMap(([k, v]) => [Object.assign(document.createElement("dt"), { textContent: k }), Object.assign(document.createElement("dd"), { textContent: v })]));
}
'''),
  sec(3, "write state to KEY", '''
// Saves products and orders.
function save() {
  localStorage.setItem(KEY, JSON.stringify(state));
}
'''),
  sec(3, "parse KEY in try/catch; use it when products and orders are non-empty arrays; otherwise copies of PRODUCTS and ORDERS", '''
// Loads saved products and orders.
function loadState() {
  try {
    const s = JSON.parse(localStorage.getItem(KEY));
    if (s && Array.isArray(s.products) && s.products.length && Array.isArray(s.orders) && s.orders.length) return s;
  } catch (e) {
    // fall through to the sample data
  }
  return { products: structuredClone(PRODUCTS), orders: structuredClone(ORDERS) };
}
''', ret="{ products: structuredClone(PRODUCTS), orders: structuredClone(ORDERS) }"),
  sec(0, "", '''
function render() {
  renderInventory();
  renderOrders();
  renderDetail();
  renderReport();
}
bindInventory();
bindOrders();
bindActions();
render();
'''),
 ],
 tests=[
  dict(stage=1, name="Low stock and restocking", kind="value", expr="(() => { let err = ''; try { restock(PRODUCTS, 'MUG', 1.5); } catch (e) { err = e.message; } const r = restock(PRODUCTS, 'MUG', 10); return [lowStock(PRODUCTS), lowStock(r).map((p) => p.sku), PRODUCTS[2].stock, err]; })()", expect=[[{"sku": "MUG", "name": "Camping mug", "stock": 4}, {"sku": "POT", "name": "Plant pot", "stock": 3}], ["POT"], 4, "Restock with a whole number above 0."]),
  dict(stage=1, name="Reserving stock is all or nothing", kind="value", expr="(() => { const msg = (f) => { try { f(); return 'ok'; } catch (e) { return e.message; } }; const r = reserveStock(PRODUCTS, [{ sku: 'LAMP', qty: 1 }, { sku: 'NOTE', qty: 2 }, { sku: 'NOTE', qty: 1 }]); return [r.map((p) => p.stock), reserveStock(r, [{ sku: 'LAMP', qty: 1 }], -1)[0].stock, msg(() => reserveStock(PRODUCTS, [{ sku: 'LAMP', qty: 1 }, { sku: 'MUG', qty: 6 }])), msg(() => reserveStock(PRODUCTS, [{ sku: 'HAT', qty: 1 }])), PRODUCTS[0].stock]; })()", expect=[[11, 37, 4, 25, 3], 12, "Only 4 left of Camping mug.", "Unknown product HAT.", 12]),
  dict(stage=2, name="Promotion strategies", kind="value", expr="(() => { const p = makePromos(); const lines = [{ qty: 10, total: 3250 }, { qty: 5, total: 2250 }, { qty: 1, total: 999 }]; return [Object.keys(p), p.NONE.discount(lines), p.SAVE10.discount(lines), p.BULK.discount(lines), p.SHIPFREE.freeShipping]; })()", expect=[["NONE", "SAVE10", "BULK", "SHIPFREE"], 0, 650, 826, True]),
  dict(stage=2, name="Pricing orders", kind="value", expr="(() => { const short = (o) => { const p = priceOrder(o, PRODUCTS); return [p.subtotal, p.discount, p.shipping, p.tax, p.total]; }; let err = ''; try { priceOrder({ ...ORDERS[0], promo: 'FREE' }, PRODUCTS); } catch (e) { err = e.message; } return [...ORDERS.map(short), priceOrder(ORDERS[0], PRODUCTS).lines[1], err]; })()", expect=[[3399, 0, 599, 442, 4440], [5500, 826, 599, 608, 5881], [3000, 300, 599, 351, 3650], [5850, 0, 0, 761, 6611], [4998, 0, 0, 650, 5648], {"sku": "NOTE", "name": "Notebook", "qty": 2, "unit": 450, "total": 900}, "Unknown promo code \"FREE\"."]),
  dict(stage=3, name="Order transitions move stock", kind="value", expr="(() => { const msg = (f) => { try { f(); return 'ok'; } catch (e) { return e.message; } }; const paid = transition(ORDERS[0], 'paid', PRODUCTS); const refunded = transition(paid.order, 'refunded', paid.products); return [paid.order.status, paid.products.map((p) => p.stock), refunded.products.map((p) => p.stock), transition(ORDERS[0], 'cancelled', PRODUCTS).products === PRODUCTS, msg(() => transition(ORDERS[0], 'shipped', PRODUCTS)), msg(() => transition(ORDERS[3], 'paid', PRODUCTS)), ORDERS[0].status]; })()", expect=["paid", [11, 38, 4, 25, 3], [12, 40, 4, 25, 3], True, "Cannot change an order from pending to shipped.", "Only 4 left of Camping mug.", "pending"]),
  dict(stage=3, name="Sales report", kind="value", expr="[salesReport(ORDERS, PRODUCTS), salesReport([], PRODUCTS)]", expect=[{"revenue": 15179, "count": 3, "average": 5060, "bestSeller": {"sku": "PENS", "name": "Gel pens", "qty": 10}, "byStatus": {"pending": 2, "paid": 1, "shipped": 1, "delivered": 1}}, {"revenue": 0, "count": 0, "average": 0, "bestSeller": None, "byStatus": {}}]),
 ],
 ui=[
  dict(stage=1, name="Inventory with low-stock flags", kind="check", code="const low = [...document.querySelectorAll('#inventory .badge')].map((b) => b.closest('tr').dataset.sku).join(); document.querySelector('[data-restock=POT]').click(); const pot = document.querySelector('#inventory tr[data-sku=POT]'); return low === 'MUG,POT' && pot.cells[3].textContent === '13' && !pot.querySelector('.badge') && document.querySelector('#inventory tr[data-sku=LAMP]').cells[2].textContent === '$24.99'", expectText="MUG and POT flagged; POT restocked to 13"),
  dict(stage=2, name="Order pricing", kind="check", code="const dd = [...document.querySelectorAll('#totals dd')].map((d) => d.textContent).join('|'); return document.querySelector('[data-order=o1001]').textContent === 'o1001 · Ada Park · pending · $44.40' && dd === '$33.99|−$0.00|$5.99|$4.42|$44.40' && document.querySelector('#lines tr').cells[0].textContent === '1 × Desk lamp'", expectText="o1001 totals $44.40"),
  dict(stage=2, name="Promotions change the total", kind="check", code="const promo = document.querySelector('#promo'); promo.value = 'SAVE10'; promo.dispatchEvent(new Event('change')); const dd = [...document.querySelectorAll('#totals dd')].map((d) => d.textContent); document.querySelector('[data-order=o1002]').click(); const locked = document.querySelector('#promo').disabled; document.querySelector('[data-order=o1001]').click(); return dd[1] === '−$3.40' && dd[4] === '$40.56' && locked", expectText="SAVE10 takes $3.40 off"),
  dict(stage=3, name="Paying needs stock", kind="check", code="document.querySelector('[data-order=o1004]').click(); document.querySelector('[data-to=paid]').click(); const err = document.querySelector('#error').textContent; document.querySelector('[data-order=o1001]').click(); document.querySelector('[data-to=paid]').click(); return err === 'Only 4 left of Camping mug.' && document.querySelector('#detail-meta').textContent.endsWith('paid') && document.querySelector('#inventory tr[data-sku=LAMP]').cells[3].textContent === '11' && [...document.querySelectorAll('#actions button')].map((b) => b.textContent).join() === 'Mark shipped,Mark refunded'", expectText="o1001 paid; LAMP stock 11"),
  dict(stage=3, name="The sales report", kind="check", code="const dd = [...document.querySelectorAll('#report dd')].map((d) => d.textContent); return dd.slice(0, 4).join('|') === '$192.35|4|$48.09|Gel pens (10)' && JSON.parse(localStorage.getItem('jspa-shop')).orders[0].status === 'paid'", expectText="revenue includes o1001"),
 ],
 stages=[
  dict(n=1, slug="inventory", title="Inventory", lessons=["lesson-129", "lesson-135"], goal="Track stock and reserve it all-or-nothing.", concepts=["integer money and quantities", "validate before you change", "pure updates"],
       steps=["Read PRODUCTS and ORDERS (prices in cents).", "Implement lowStock, restock and reserveStock.", "Implement renderInventory and bindInventory.", "Run the tests."]),
  dict(n=2, slug="pricing", title="Pricing with promotions", lessons=["lesson-132", "lesson-127"], goal="Price orders with promotion strategies, shipping and tax.", concepts=["strategy pattern", "rounding in cents", "formatting only in the view"],
       steps=["Implement makePromos and priceOrder.", "Implement renderOrders, renderDetail and bindOrders.", "Try each promotion on o1001.", "Run the tests."]),
  dict(n=3, slug="order-lifecycle", title="Order lifecycle and reports", lessons=["lesson-133", "lesson-128"], goal="Move orders through their states and report sales.", concepts=["state machines", "side effects in one place", "aggregation"],
       steps=["Implement transition and salesReport.", "Implement renderActions, bindActions, renderReport, save and loadState.", "Pay, ship and refund orders.", "Run all the tests."]),
 ],
 troubleshooting=[("Totals are off by a cent.", "Keep cents as whole numbers and round each discount and the tax once."), ("Stock goes negative.", "Check every item before changing any stock."), ("An order skips from pending to shipped.", "Every status change must go through transition, which checks FLOW.")],
 extensions=["Add a 'buy 2, get 1 free' promotion as a new strategy.", "Record who changed each order and when.", "Export the sales report as CSV."],
 prompts=prompts("E-Commerce Management Platform", "explain why prices are kept in cents.", "check transition and reserveStock for ways stock could be lost or duplicated.", "add a 'returned' status for delivered orders that puts stock back."),
 sampleData={"products.json": PRODUCTS, "orders.json": ORDERS},
 demo="document.querySelector('[data-to=paid]').click();",
)

# ---------------------------------------------------------------- Project 58
P58 = dict(
 number=58, level=6, appTitle="Developer Productivity Toolkit", logicFile="toolkit.js",
 logicIntro="a plugin-style toolkit: a tool registry, five tools (case converter, Base64, JSON formatter, regex tester, line diff), pipelines that chain tools and share codes that reopen a tool with its input.",
 appIntro="builds the tool picker and each tool's options from the registry, shows output, history, pipelines and share codes. You write this file.",
 summary="A toolbox of everyday developer utilities in one page: convert identifiers between camelCase, snake_case and friends, encode and decode Base64 (UTF-8 safe), format and sort JSON, test regular expressions and compare text line by line. Tools are plugins in a registry, so the page builds its controls from each tool's description, tools can be chained ('case:snake > base64:encode') and a run can be shared as a code.",
 problem="Small tools are easy; a toolkit that keeps growing is not. If every tool is wired into the page by hand, each new one means new HTML, new event code and new bugs. A registry where each tool describes its options and exposes one run(input, options) function lets the page, the history, pipelines and share codes work for every tool, including ones added later.",
 scope=SCOPE6,
 requirements=["A registry that refuses bad or duplicate tools and turns tool errors into { ok: false, error }.", "Case conversion splits camelCase, acronyms, spaces, dashes and underscores into words.", "Base64 works for any UTF-8 text and rejects invalid input.", "JSON can be formatted, minified or sorted, with a clear message for invalid JSON.", "The regex tester lists every match with its position and groups; the line diff marks removed and added lines.", "Pipelines run tools in order and stop at the first failure; share codes reopen a tool with its input and options; the last runs are kept as history."],
 userStories=["As a developer, I want quick conversions without pasting code into a console.", "As a developer, I want to chain conversions I do often.", "As a toolkit maintainer, I want to add a tool without touching the page code."],
 acceptance=["'Hello world from the toolkit' in snake case is 'hello_world_from_the_toolkit'.", "'héllo' encodes to 'aMOpbGxv'.", "Invalid JSON shows 'Invalid JSON: check quotes, commas and brackets.'", "The pipeline 'case:kebab > base64:encode' turns 'parseHTTPResponse' into 'cGFyc2UtaHR0cC1yZXNwb25zZQ=='."],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Picker, generated options, input/output, history, pipeline, share."}, {"name": "Registry and tools", "file": "toolkit.js", "role": "createRegistry, the tool functions, pipelines, share codes. Your work."}, {"name": "View", "file": "app.js", "role": "Builds controls from tool descriptions and shows results. Your work."}],
 flow="Pick a tool → renderOptions(tool.options) → input/option change → registry.run(id, input, options) → { ok, output, info } or { ok: false, error } → output + history",
 html='''
<main class="app wide">
  <h1>Developer Toolkit</h1>
  <div class="row">
    <div class="field"><label for="tool">Tool</label><select id="tool"></select></div>
    <p id="tool-desc" class="muted small"></p>
  </div>
  <div id="options" class="row"></div>
  <label for="input">Input</label>
  <textarea id="input" rows="5">Hello world from the toolkit</textarea>
  <p><button type="button" id="run">Run</button></p>
  <p id="tool-error" class="error" role="alert"></p>
  <p id="info" class="small"></p>
  <pre id="output" aria-live="polite" aria-label="Output"></pre>
  <h2>History</h2>
  <ol id="history" class="list small"></ol>
  <h2>Pipeline</h2>
  <div class="row">
    <div class="field" style="flex:1"><label for="pipeline">Steps (tool:option &gt; tool:option)</label><input id="pipeline" value="case:kebab &gt; base64:encode" autocomplete="off"></div>
    <button type="button" id="run-pipeline">Run pipeline</button>
  </div>
  <ol id="pipeline-steps" class="list small"></ol>
  <h2>Share</h2>
  <div class="row">
    <button type="button" id="share">Create share code</button>
    <div class="field" style="flex:1"><label for="share-code">Share code</label><input id="share-code" readonly></div>
  </div>
  <div class="row">
    <div class="field" style="flex:1"><label for="load-code">Open a share code</label><input id="load-code" autocomplete="off"></div>
    <button type="button" id="load">Open</button>
  </div>
  <p id="share-status" role="status"></p>
</main>
''',
 css=".app.wide { max-width: 900px; }\n.error { color: #b00020; }\ntextarea { width: 100%; font-family: ui-monospace, monospace; }\npre#output { background: #0f1720; color: #e6edf3; padding: 10px; border-radius: 8px; min-height: 3em; white-space: pre-wrap; word-break: break-all; }\n#history button { text-align: left; }",
 logic=[
  sec(1, "register(tool) checks the id (/^[a-z][a-z0-9-]*$/: \"A tool needs an id like 'json' or 'line-diff'.\"), duplicates ('A tool called \"x\" is already registered.') and run ('Tool \"x\" needs a run function.'); list() gives { id, name, description }; run(id, input, options) returns { ok: true, output, info } or { ok: false, error } and never throws", r'''
// A registry of tools. Each tool: { id, name, description, mainOption, options, run(input, options) → { output, info } }.
function createRegistry() {
  const tools = new Map();
  return {
    register(tool) {
      if (!tool || !/^[a-z][a-z0-9-]*$/.test(tool.id || "")) throw new Error("A tool needs an id like 'json' or 'line-diff'.");
      if (tools.has(tool.id)) throw new Error('A tool called "' + tool.id + '" is already registered.');
      if (typeof tool.run !== "function") throw new Error('Tool "' + tool.id + '" needs a run function.');
      tools.set(tool.id, { options: [], ...tool });
    },
    list: () => [...tools.values()].map((t) => ({ id: t.id, name: t.name, description: t.description })),
    get: (id) => tools.get(id),
    run(id, input, options = {}) {
      const tool = tools.get(id);
      if (!tool) return { ok: false, error: 'No tool called "' + id + '".' };
      try {
        const r = tool.run(String(input), options);
        return { ok: true, output: r.output, info: r.info || "" };
      } catch (error) {
        return { ok: false, error: error.message };
      }
    },
  };
}
''', ret="{ register() {}, list: () => [], get: () => undefined, run: () => ({ ok: false, error: 'Not built yet.' }) }"),
  sec(1, "split before capitals (also HTTPResponse → HTTP Response), then on anything that is not a letter or digit; lower-case every word", r'''
// Words in an identifier or a sentence.
function splitWords(text) {
  return text
    .replace(/([a-z0-9])([A-Z])/g, "$1 $2")
    .replace(/([A-Z]+)([A-Z][a-z])/g, "$1 $2")
    .split(/[^A-Za-z0-9]+/)
    .filter(Boolean)
    .map((w) => w.toLowerCase());
}
''', ret="[]"),
  sec(1, "styles camel, pascal, snake, kebab, constant, title; unknown → Error('Unknown style \"x\".')", r'''
// Converts text to an identifier style.
function convertCase(text, style) {
  const w = splitWords(text);
  const cap = (s) => s.charAt(0).toUpperCase() + s.slice(1);
  const styles = {
    camel: () => w.map((x, i) => (i ? cap(x) : x)).join(""),
    pascal: () => w.map(cap).join(""),
    snake: () => w.join("_"),
    kebab: () => w.join("-"),
    constant: () => w.join("_").toUpperCase(),
    title: () => w.map(cap).join(" "),
  };
  if (!styles[style]) throw new Error('Unknown style "' + style + '".');
  return styles[style]();
}
''', ret='""'),
  sec(1, "TextEncoder bytes → binary string → btoa", r'''
// UTF-8 text to Base64.
function toBase64(text) {
  let binary = "";
  for (const byte of new TextEncoder().encode(text)) binary += String.fromCharCode(byte);
  return btoa(binary);
}
''', ret='""'),
  sec(1, "remove whitespace; check /^[A-Za-z0-9+/]*={0,2}$/ and length % 4 ('Not valid Base64.'); atob → bytes → TextDecoder with fatal: true ('The decoded bytes are not UTF-8 text.')", r'''
// Base64 back to UTF-8 text.
function fromBase64(code) {
  const clean = code.replace(/\s+/g, "");
  if (!/^[A-Za-z0-9+/]*={0,2}$/.test(clean) || clean.length % 4 !== 0) throw new Error("Not valid Base64.");
  const bytes = Uint8Array.from(atob(clean), (c) => c.charCodeAt(0));
  try {
    return new TextDecoder("utf-8", { fatal: true }).decode(bytes);
  } catch (e) {
    throw new Error("The decoded bytes are not UTF-8 text.");
  }
}
''', ret='""'),
  sec(2, "parse ('Invalid JSON: check quotes, commas and brackets.'); mode format (2 spaces), minify, or sort (keys sorted at every level, 2 spaces); info 'Object with n keys', 'Array with n items' or the type", r'''
// Formats JSON. Returns { output, info }.
function formatJson(text, mode = "format") {
  let value;
  try {
    value = JSON.parse(text);
  } catch (e) {
    throw new Error("Invalid JSON: check quotes, commas and brackets.");
  }
  const sortKeys = (v) => (Array.isArray(v) ? v.map(sortKeys) : v && typeof v === "object" ? Object.fromEntries(Object.keys(v).sort().map((k) => [k, sortKeys(v[k])])) : v);
  const output = mode === "minify" ? JSON.stringify(value) : JSON.stringify(mode === "sort" ? sortKeys(value) : value, null, 2);
  const info = Array.isArray(value) ? "Array with " + value.length + " items" : value && typeof value === "object" ? "Object with " + Object.keys(value).length + " keys" : value === null ? "null" : typeof value;
  return { output, info };
}
''', ret="{ output: '', info: '' }"),
  sec(2, "empty pattern → 'Enter a pattern.'; build the RegExp with g added, invalid → 'Invalid regular expression.'; up to 100 { match, index, groups } from matchAll", r'''
// Every match of a pattern.
function findMatches(text, pattern, flags = "") {
  if (!pattern) throw new Error("Enter a pattern.");
  let re;
  try {
    re = new RegExp(pattern, flags.includes("g") ? flags : flags + "g");
  } catch (e) {
    throw new Error("Invalid regular expression.");
  }
  return [...text.matchAll(re)].slice(0, 100).map((m) => ({ match: m[0], index: m.index, groups: m.slice(1) }));
}
''', ret="[]"),
  sec(2, "longest-common-subsequence table over the lines; walk it to emit { type: ' ' | '-' | '+', text }, removed lines before added ones", r'''
// A line-by-line diff.
function lineDiff(a, b) {
  const x = a.split("\n"), y = b.split("\n");
  const dp = Array.from({ length: x.length + 1 }, () => Array(y.length + 1).fill(0));
  for (let i = x.length - 1; i >= 0; i--) {
    for (let j = y.length - 1; j >= 0; j--) dp[i][j] = x[i] === y[j] ? dp[i + 1][j + 1] + 1 : Math.max(dp[i + 1][j], dp[i][j + 1]);
  }
  const out = [];
  let i = 0, j = 0;
  while (i < x.length && j < y.length) {
    if (x[i] === y[j]) {
      out.push({ type: " ", text: x[i] });
      i += 1;
      j += 1;
    } else if (dp[i + 1][j] >= dp[i][j + 1]) out.push({ type: "-", text: x[i++] });
    else out.push({ type: "+", text: y[j++] });
  }
  while (i < x.length) out.push({ type: "-", text: x[i++] });
  while (j < y.length) out.push({ type: "+", text: y[j++] });
  return out;
}
''', ret="[]"),
  sec(3, "split on '>', trim; each step 'tool:option' or 'tool' → { tool, option }; no steps → Error('Add at least one step like case:snake.')", r'''
// Reads "case:kebab > base64:encode".
function parsePipeline(text) {
  const steps = text.split(">").map((s) => s.trim()).filter(Boolean).map((s) => {
    const i = s.indexOf(":");
    return i < 0 ? { tool: s, option: "" } : { tool: s.slice(0, i).trim(), option: s.slice(i + 1).trim() };
  });
  if (!steps.length) throw new Error("Add at least one step like case:snake.");
  return steps;
}
''', ret="[]"),
  sec(3, "run each step with registry.run(tool, current, { [mainOption]: option }); record { tool, ok, output | error }; stop at the first failure; return { ok, output, steps }", r'''
// Runs tools one after another.
function runPipeline(registry, text, input) {
  const steps = [];
  let current = input;
  for (const step of parsePipeline(text)) {
    const tool = registry.get(step.tool);
    const options = tool && step.option ? { [tool.mainOption]: step.option } : {};
    const r = registry.run(step.tool, current, options);
    if (!r.ok) {
      steps.push({ tool: step.tool, ok: false, error: r.error });
      return { ok: false, output: current, steps };
    }
    current = r.output;
    steps.push({ tool: step.tool, ok: true, output: current });
  }
  return { ok: true, output: current, steps };
}
''', ret="{ ok: false, output: input, steps: [] }"),
  sec(3, "toBase64(JSON.stringify({ t: tool, i: input, o: options }))", r'''
// A share code for one run.
function encodeShare(tool, input, options) {
  return toBase64(JSON.stringify({ t: tool, i: input, o: options }));
}
''', ret='""'),
  sec(3, "fromBase64 + JSON.parse; must have a known tool, a string input and an options object; anything else → Error('This share code is not valid.')", r'''
// Reads a share code. Returns { tool, input, options }.
function decodeShare(code, registry) {
  try {
    const d = JSON.parse(fromBase64(code.trim()));
    if (d && registry.get(d.t) && typeof d.i === "string" && d.o && typeof d.o === "object" && !Array.isArray(d.o)) return { tool: d.t, input: d.i, options: d.o };
  } catch (e) {
    // fall through
  }
  throw new Error("This share code is not valid.");
}
''', ret="null"),
  sec(0, "", '''
// The toolkit's tools. Adding a tool means adding one register call.
const registry = createRegistry();
registry.register({ id: "case", name: "Case converter", description: "camelCase, PascalCase, snake_case, kebab-case, CONSTANT_CASE and Title Case.", mainOption: "style",
  options: [{ name: "style", label: "Style", choices: ["camel", "pascal", "snake", "kebab", "constant", "title"] }],
  run: (input, o) => ({ output: convertCase(input, o.style || "camel"), info: splitWords(input).length + " words" }) });
registry.register({ id: "base64", name: "Base64", description: "Encode or decode UTF-8 text.", mainOption: "mode",
  options: [{ name: "mode", label: "Mode", choices: ["encode", "decode"] }],
  run: (input, o) => (o.mode === "decode" ? { output: fromBase64(input), info: "Decoded" } : { output: toBase64(input), info: new TextEncoder().encode(input).length + " bytes encoded" }) });
registry.register({ id: "json", name: "JSON formatter", description: "Format, minify or sort JSON.", mainOption: "mode",
  options: [{ name: "mode", label: "Mode", choices: ["format", "minify", "sort"] }],
  run: (input, o) => formatJson(input, o.mode || "format") });
registry.register({ id: "regex", name: "Regex tester", description: "List every match with its position and groups.", mainOption: "pattern",
  options: [{ name: "pattern", label: "Pattern" }, { name: "flags", label: "Flags" }],
  run: (input, o) => {
    const m = findMatches(input, o.pattern || "", o.flags || "");
    return { output: m.map((x) => x.index + ": " + x.match + (x.groups.length ? " [" + x.groups.join(", ") + "]" : "")).join("\\n"), info: m.length + (m.length === 1 ? " match" : " matches") };
  } });
registry.register({ id: "diff", name: "Line diff", description: "Compare the input with another text line by line.", mainOption: "compareWith",
  options: [{ name: "compareWith", label: "Compare with", multiline: true }],
  run: (input, o) => {
    const d = lineDiff(input, o.compareWith || "");
    return { output: d.map((l) => l.type + " " + l.text).join("\\n"), info: "+" + d.filter((l) => l.type === "+").length + " −" + d.filter((l) => l.type === "-").length };
  } });
'''),
 ],
 app=[
  sec(0, "", '''
const $ = (id) => document.querySelector("#" + id);
let current = "case";
let history = [];
'''),
  sec(1, "fill #tool with registry.list() (value = id, text = name)", '''
// The tool picker, built from the registry.
function renderPicker() {
  $("tool").replaceChildren(...registry.list().map((t) => Object.assign(document.createElement("option"), { value: t.id, textContent: t.name })));
  $("tool").value = current;
}
'''),
  sec(1, "#tool-desc gets the description; #options gets a labelled control per option: a select for choices, a textarea when multiline, otherwise an input; ids 'opt-<name>', data-option = name", '''
// Controls generated from the tool's option descriptions.
function renderOptions() {
  const tool = registry.get(current);
  $("tool-desc").textContent = tool.description;
  $("options").replaceChildren(...tool.options.map((o) => {
    const wrap = Object.assign(document.createElement("div"), { className: "field" });
    let control;
    if (o.choices) {
      control = document.createElement("select");
      control.append(...o.choices.map((c) => Object.assign(document.createElement("option"), { value: c, textContent: c })));
    } else if (o.multiline) {
      control = Object.assign(document.createElement("textarea"), { rows: 4 });
    } else {
      control = Object.assign(document.createElement("input"), { autocomplete: "off" });
    }
    control.id = "opt-" + o.name;
    control.dataset.option = o.name;
    wrap.append(Object.assign(document.createElement("label"), { htmlFor: control.id, textContent: o.label }), control);
    return wrap;
  }));
}
'''),
  sec(1, "an object { name: value } from every [data-option] control", '''
// Reads the current option values.
function readOptions() {
  return Object.fromEntries([...$("options").querySelectorAll("[data-option]")].map((c) => [c.dataset.option, c.value]));
}
''', ret="{}"),
  sec(1, "registry.run(current, input, readOptions()); show output and info, or the error (and clear the output); then addHistory for successful runs", '''
// Runs the current tool.
function runCurrent() {
  const options = readOptions();
  const r = registry.run(current, $("input").value, options);
  $("tool-error").textContent = r.ok ? "" : r.error;
  $("output").textContent = r.ok ? r.output : "";
  $("info").textContent = r.ok ? r.info : "";
  if (r.ok) addHistory({ tool: current, input: $("input").value, options });
}
'''),
  sec(1, "#tool change → current, renderOptions, runCurrent; #run click; input/change inside #options and input on #input → runCurrent", '''
// Tool, option and input events.
function bindTool() {
  $("tool").addEventListener("change", () => {
    current = $("tool").value;
    renderOptions();
    runCurrent();
  });
  $("run").addEventListener("click", runCurrent);
  $("options").addEventListener("change", runCurrent);
  $("options").addEventListener("input", runCurrent);
  $("input").addEventListener("input", runCurrent);
}
'''),
  sec(2, "put the run first in history unless it equals the latest one; keep 5; renderHistory", '''
// Remembers recent runs.
function addHistory(entry) {
  const same = history[0] && JSON.stringify(history[0]) === JSON.stringify(entry);
  if (!same) history = [entry, ...history].slice(0, 5);
  renderHistory();
}
'''),
  sec(2, "a button per entry '<tool>: <first 30 characters of input>' (data-history = index)", '''
// The history list.
function renderHistory() {
  $("history").replaceChildren(...history.map((h, i) => {
    const li = document.createElement("li");
    const b = Object.assign(document.createElement("button"), { type: "button", textContent: h.tool + ": " + h.input.slice(0, 30) });
    b.dataset.history = String(i);
    li.append(b);
    return li;
  }));
}
'''),
  sec(2, "set current, the picker, the input and every option control from a { tool, input, options } entry; then runCurrent", '''
// Reopens a run (from history or a share code).
function restore(entry) {
  current = entry.tool;
  $("tool").value = current;
  renderOptions();
  $("input").value = entry.input;
  for (const [name, value] of Object.entries(entry.options)) {
    const c = $("options").querySelector('[data-option="' + name + '"]');
    if (c) c.value = value;
  }
  runCurrent();
}
'''),
  sec(2, "clicks on history buttons restore that entry", '''
// History clicks.
function bindHistory() {
  $("history").addEventListener("click", (event) => {
    const b = event.target.closest("[data-history]");
    if (b) restore(history[Number(b.dataset.history)]);
  });
}
'''),
  sec(3, "Run pipeline: runPipeline(registry, #pipeline, #input) in try/catch; a li per step '1. case: parse-http-response' or '2. base64 failed: …'; the final output goes to #output", '''
// Pipelines.
function bindPipeline() {
  $("run-pipeline").addEventListener("click", () => {
    try {
      const r = runPipeline(registry, $("pipeline").value, $("input").value);
      $("pipeline-steps").replaceChildren(...r.steps.map((s) => Object.assign(document.createElement("li"), { textContent: s.ok ? s.tool + ": " + s.output : s.tool + " failed: " + s.error })));
      $("output").textContent = r.output;
      $("tool-error").textContent = r.ok ? "" : "The pipeline stopped at " + r.steps[r.steps.length - 1].tool + ".";
    } catch (error) {
      $("tool-error").textContent = error.message;
    }
  });
}
'''),
  sec(3, "Create share code → encodeShare into #share-code; Open → decodeShare(#load-code) then restore, with 'Opened <tool name>.' or the error in #share-status", '''
// Share codes.
function bindShare() {
  $("share").addEventListener("click", () => {
    $("share-code").value = encodeShare(current, $("input").value, readOptions());
    $("share-status").textContent = "Share code created.";
  });
  $("load").addEventListener("click", () => {
    try {
      const entry = decodeShare($("load-code").value, registry);
      restore(entry);
      $("share-status").textContent = "Opened " + registry.get(entry.tool).name + ".";
    } catch (error) {
      $("share-status").textContent = error.message;
    }
  });
}
'''),
  sec(0, "", '''
renderPicker();
renderOptions();
bindTool();
bindHistory();
bindPipeline();
bindShare();
runCurrent();
'''),
 ],
 tests=[
  dict(stage=1, name="The registry", kind="value", expr="(() => { const r = createRegistry(); const msg = (f) => { try { f(); return 'ok'; } catch (e) { return e.message; } }; r.register({ id: 'upper', name: 'Upper', description: 'Upper case', run: (i) => ({ output: i.toUpperCase() }) }); r.register({ id: 'boom', name: 'Boom', run: () => { throw new Error('Exploded.'); } }); return [msg(() => r.register({ id: 'Bad Id', run() {} })), msg(() => r.register({ id: 'upper', run() {} })), msg(() => r.register({ id: 'x' })), r.list().map((t) => t.id), r.run('upper', 'hi'), r.run('boom', 'x'), r.run('nope', 'x')]; })()", expect=["A tool needs an id like 'json' or 'line-diff'.", "A tool called \"upper\" is already registered.", "Tool \"x\" needs a run function.", ["upper", "boom"], {"ok": True, "output": "HI", "info": ""}, {"ok": False, "error": "Exploded."}, {"ok": False, "error": "No tool called \"nope\"."}]),
  dict(stage=1, name="Case conversion", kind="value", expr="(() => { let err = ''; try { convertCase('a', 'sponge'); } catch (e) { err = e.message; } return [splitWords('parseHTTPResponse v2-final_copy'), ['camel', 'pascal', 'snake', 'kebab', 'constant', 'title'].map((s) => convertCase('Hello world from the toolkit', s)), err]; })()", expect=[["parse", "http", "response", "v2", "final", "copy"], ["helloWorldFromTheToolkit", "HelloWorldFromTheToolkit", "hello_world_from_the_toolkit", "hello-world-from-the-toolkit", "HELLO_WORLD_FROM_THE_TOOLKIT", "Hello World From The Toolkit"], "Unknown style \"sponge\"."]),
  dict(stage=1, name="Base64 with UTF-8", kind="value", expr="(() => { const msg = (f) => { try { return f(); } catch (e) { return e.message; } }; return [toBase64('Hello'), toBase64('héllo'), fromBase64('aMOpbGxv'), fromBase64(' SGVs\\nbG8= '), msg(() => fromBase64('abc')), msg(() => fromBase64('/w==')), fromBase64(toBase64('✓ done'))]; })()", expect=["SGVsbG8=", "aMOpbGxv", "héllo", "Hello", "Not valid Base64.", "The decoded bytes are not UTF-8 text.", "✓ done"]),
  dict(stage=2, name="JSON formatting", kind="value", expr="(() => { let err = ''; try { formatJson('{\"a\": 1,}'); } catch (e) { err = e.message; } return [formatJson('{\"b\":1,\"a\":[1,2]}'), formatJson('{ \"b\": 1, \"a\": { \"d\": 1, \"c\": 2 } }', 'sort').output, formatJson(' [1, 2, 3] ', 'minify'), formatJson('\"hi\"').info, err]; })()", expect=[{"output": "{\n  \"b\": 1,\n  \"a\": [\n    1,\n    2\n  ]\n}", "info": "Object with 2 keys"}, "{\n  \"a\": {\n    \"c\": 2,\n    \"d\": 1\n  },\n  \"b\": 1\n}", {"output": "[1,2,3]", "info": "Array with 3 items"}, "string", "Invalid JSON: check quotes, commas and brackets."]),
  dict(stage=2, name="Regex matches", kind="value", expr="(() => { const msg = (f) => { try { return f(); } catch (e) { return e.message; } }; return [findMatches('ada@example.com, ben@example.org', '(\\\\w+)@example\\\\.(\\\\w+)'), findMatches('A a', 'a', 'i').length, msg(() => findMatches('x', '(')), msg(() => findMatches('x', ''))]; })()", expect=[[{"match": "ada@example.com", "index": 0, "groups": ["ada", "com"]}, {"match": "ben@example.org", "index": 17, "groups": ["ben", "org"]}], 2, "Invalid regular expression.", "Enter a pattern."]),
  dict(stage=2, name="Line diff", kind="value", expr="[lineDiff('a\\nb\\nc', 'a\\nc\\nd').map((l) => l.type + l.text), lineDiff('same', 'same').length]", expect=[[" a", "-b", " c", "+d"], 1]),
  dict(stage=3, name="Pipelines", kind="value", expr="[parsePipeline(' case:kebab > base64 '), runPipeline(registry, 'case:kebab > base64:encode', 'parseHTTPResponse'), runPipeline(registry, 'base64:decode > case:snake', 'not base64!').steps]", expect=[[{"tool": "case", "option": "kebab"}, {"tool": "base64", "option": ""}], {"ok": True, "output": "cGFyc2UtaHR0cC1yZXNwb25zZQ==", "steps": [{"tool": "case", "ok": True, "output": "parse-http-response"}, {"tool": "base64", "ok": True, "output": "cGFyc2UtaHR0cC1yZXNwb25zZQ=="}]}, [{"tool": "base64", "ok": False, "error": "Not valid Base64."}]]),
  dict(stage=3, name="Share codes", kind="value", expr="(() => { const msg = (f) => { try { return f(); } catch (e) { return e.message; } }; const code = encodeShare('case', 'héllo world', { style: 'snake' }); return [decodeShare(code, registry), msg(() => decodeShare('nonsense', registry)), msg(() => decodeShare(encodeShare('nope', '', {}), registry)), msg(() => decodeShare(toBase64('[1]'), registry))]; })()", expect=[{"tool": "case", "input": "héllo world", "options": {"style": "snake"}}, "This share code is not valid.", "This share code is not valid.", "This share code is not valid."]),
 ],
 ui=[
  dict(stage=1, name="Tools and options come from the registry", kind="check", code="const tools = [...document.querySelectorAll('#tool option')].map((o) => o.value).join(); const style = document.querySelector('#opt-style'); const first = document.querySelector('#output').textContent; style.value = 'snake'; style.dispatchEvent(new Event('change', { bubbles: true })); return tools === 'case,base64,json,regex,diff' && first === 'helloWorldFromTheToolkit' && document.querySelector('#output').textContent === 'hello_world_from_the_toolkit' && document.querySelector('#info').textContent === '5 words' && document.querySelector('label[for=opt-style]').textContent === 'Style'", expectText="5 tools; snake case output"),
  dict(stage=1, name="Switching tools rebuilds the options", kind="check", code="const tool = document.querySelector('#tool'); tool.value = 'base64'; tool.dispatchEvent(new Event('change')); const input = document.querySelector('#input'); input.value = 'héllo'; input.dispatchEvent(new Event('input')); const encoded = document.querySelector('#output').textContent; document.querySelector('#opt-mode').value = 'decode'; document.querySelector('#opt-mode').dispatchEvent(new Event('change', { bubbles: true })); const err = document.querySelector('#tool-error').textContent; return encoded === 'aMOpbGxv' && err === 'Not valid Base64.' && document.querySelector('#output').textContent === '' && !document.querySelector('#opt-style')", expectText="'aMOpbGxv', then 'Not valid Base64.'"),
  dict(stage=2, name="JSON, regex and diff tools", kind="check", code="const tool = document.querySelector('#tool'); const input = document.querySelector('#input'); const pick = (id) => { tool.value = id; tool.dispatchEvent(new Event('change')); }; pick('json'); input.value = '{\"b\":1,\"a\":2}'; document.querySelector('#opt-mode').value = 'sort'; document.querySelector('#run').click(); const json = document.querySelector('#output').textContent; pick('regex'); input.value = 'v1.2 and v3.4'; document.querySelector('#opt-pattern').value = 'v(\\\\d)'; document.querySelector('#run').click(); const regex = document.querySelector('#info').textContent; pick('diff'); input.value = 'one\\ntwo'; document.querySelector('#opt-compareWith').value = 'one\\nthree'; document.querySelector('#run').click(); return json === '{\\n  \"a\": 2,\\n  \"b\": 1\\n}' && regex === '2 matches' && document.querySelector('#output').textContent === '  one\\n- two\\n+ three' && document.querySelector('#opt-compareWith').tagName === 'TEXTAREA'", expectText="sorted JSON, 2 matches, a diff"),
  dict(stage=2, name="History restores a run", kind="check", code="const items = document.querySelectorAll('#history button'); const target = [...items].find((b) => b.textContent.startsWith('json:')); target.click(); return items.length === 5 && document.querySelector('#tool').value === 'json' && document.querySelector('#opt-mode').value === 'sort' && document.querySelector('#output').textContent.startsWith('{\\n  \"a\"')", expectText="5 entries; the JSON run comes back"),
  dict(stage=3, name="Pipeline", kind="check", code="document.querySelector('#input').value = 'parseHTTPResponse'; document.querySelector('#run-pipeline').click(); const steps = [...document.querySelectorAll('#pipeline-steps li')].map((li) => li.textContent).join('|'); document.querySelector('#pipeline').value = ' '; document.querySelector('#run-pipeline').click(); return steps === 'case: parse-http-response|base64: cGFyc2UtaHR0cC1yZXNwb25zZQ==' && document.querySelector('#output').textContent === 'cGFyc2UtaHR0cC1yZXNwb25zZQ==' && document.querySelector('#tool-error').textContent === 'Add at least one step like case:snake.'", expectText="two steps, then a message for an empty pipeline"),
  dict(stage=3, name="Share codes reopen a run", kind="check", code="const tool = document.querySelector('#tool'); tool.value = 'case'; tool.dispatchEvent(new Event('change')); document.querySelector('#opt-style').value = 'constant'; document.querySelector('#input').value = 'max retries'; document.querySelector('#share').click(); const code = document.querySelector('#share-code').value; tool.value = 'json'; tool.dispatchEvent(new Event('change')); document.querySelector('#load-code').value = 'garbage'; document.querySelector('#load').click(); const bad = document.querySelector('#share-status').textContent; document.querySelector('#load-code').value = code; document.querySelector('#load').click(); return bad === 'This share code is not valid.' && document.querySelector('#share-status').textContent === 'Opened Case converter.' && document.querySelector('#output').textContent === 'MAX_RETRIES'", expectText="'Opened Case converter.' and MAX_RETRIES"),
 ],
 stages=[
  dict(n=1, slug="registry", title="The registry and first tools", lessons=["lesson-132", "lesson-134"], goal="Build a registry and let the page build itself from tool descriptions.", concepts=["plugin registries", "describing options as data", "UTF-8 and Base64"],
       steps=["Implement createRegistry, splitWords, convertCase, toBase64 and fromBase64.", "Read the register calls at the end of toolkit.js.", "Implement renderPicker, renderOptions, readOptions, runCurrent and bindTool.", "Run the tests."]),
  dict(n=2, slug="more-tools", title="More tools and history", lessons=["lesson-139", "lesson-135"], goal="Add three tools without touching the page code, and remember runs.", concepts=["open/closed design", "error isolation", "LCS diff"],
       steps=["Implement formatJson, findMatches and lineDiff.", "Implement addHistory, renderHistory, restore and bindHistory.", "Use every tool once, then reopen a run from history.", "Run the tests."]),
  dict(n=3, slug="pipelines-and-sharing", title="Pipelines and sharing", lessons=["lesson-136", "lesson-145"], goal="Chain tools and share a run as a code.", concepts=["composition", "serialising state", "validating untrusted codes"],
       steps=["Implement parsePipeline, runPipeline, encodeShare and decodeShare.", "Implement bindPipeline and bindShare.", "Run a pipeline and open a share code.", "Run all the tests."]),
 ],
 troubleshooting=[("btoa throws 'characters outside of the Latin1 range'.", "Encode to UTF-8 bytes with TextEncoder first."), ("A bad regex freezes the page.", "Wrap new RegExp in try/catch and cap the number of matches."), ("A new tool shows no controls.", "Give it an options array; the page builds controls only from that description.")],
 extensions=["Add a URL encode/decode tool with one register call.", "Add a 'timestamp' tool that converts between ISO dates and Unix time.", "Save favourite pipelines in localStorage."],
 prompts=prompts("Developer Productivity Toolkit", "explain how the registry lets me add a tool without changing app.js.", "check fromBase64 and decodeShare for inputs that could break the page.", "add a URL encoder tool and its tests."),
 sampleData={"pipelines.json": ["case:kebab > base64:encode", "base64:decode > json:format"]},
 demo="document.querySelector('#run-pipeline').click();",
)

# ---------------------------------------------------------------- Project 59
NOTES = [
  {"id": "deploy-checklist", "title": "Deploy checklist", "tags": ["process"], "body": "Run the tests before every release. Deploys happen on Tuesdays after the [[Release calendar]] is checked. If a deploy fails, follow the [[Rollback guide]]."},
  {"id": "rollback-guide", "title": "Rollback guide", "tags": ["process", "incidents"], "body": "A rollback restores the previous build in about five minutes. Announce the rollback in the team channel. Write a short note in the [[Incident log]]."},
  {"id": "release-calendar", "title": "Release calendar", "tags": ["process"], "body": "Releases go out every second Tuesday. Freeze weeks are listed for December. See the [[Deploy checklist]] for the steps."},
  {"id": "incident-log", "title": "Incident log", "tags": ["incidents"], "body": "Every incident gets a date, an owner and a summary. Review open incidents on Fridays. Link the related [[Rollback guide]] steps."},
  {"id": "code-review-rules", "title": "Code review rules", "tags": ["quality"], "body": "Every pull request needs one approval. Reviewers check tests, naming and accessibility. Large changes are split before review. See the [[Testing handbook]]."},
  {"id": "onboarding", "title": "Onboarding", "tags": ["people"], "body": "New developers read the [[Deploy checklist]] and the [[Code review rules]] in their first week. Ask questions in the team channel."},
]

P59 = dict(
 number=59, level=6, appTitle="AI-Powered Knowledge Base", logicFile="kb.js",
 logicIntro="a knowledge base: wiki links and backlinks, a TF-IDF search index, and question answering that cites its sources, falls back between providers and verifies every citation.",
 appIntro="draws the note list, the note with its links and backlinks, search results, the question panel with sources, and the new-note form. You write this file.",
 summary="A team handbook as linked notes: [[wiki links]] connect notes, every note shows its backlinks and missing pages, a TF-IDF index ranks search results, and questions are answered from the best-matching notes with numbered citations. The answer comes from an offline fixture by default or the academy's practice AI on the website, and every citation is checked before the answer is shown.",
 problem="Knowledge tools are only trusted when answers can be traced back to the notes they came from. That needs links and backlinks to navigate, a search that ranks rare words above common ones, and an answer step that cites sources and is checked: a citation must point at a real source and every sentence must be backed by one. Retrieval decides what the AI sees, so most of the quality comes from ordinary JavaScript.",
 scope=SCOPE6 + " Answers use an offline fixture by default. On the academy website you can switch to the practice AI (a rule-based stand-in at https://api.example.com/ai/chat, fictional key demo-ai-key, five requests per run). Never put a real API key in browser code.",
 requirements=["[[Title]] links connect notes by slug; backlinks and missing pages are computed from all notes.", "Search ranks notes with TF-IDF (title words count twice) and shows a snippet.", "New notes need a unique title and some text.", "Questions use the top three search results as numbered sources.", "Answerers share one interface and fall back in order; the fixture works offline.", "Answers are verified: at least one citation, every citation matches a source, every sentence has a citation."],
 userStories=["As a team member, I want to find the right note without knowing its title.", "As a reader, I want to see which notes link to the one I am reading.", "As a team lead, I want AI answers that show where they came from."],
 acceptance=["The graph line reads '6 notes · 7 links · missing: Testing handbook'.", "Rollback guide shows backlinks from Deploy checklist and Incident log.", "Searching 'rollback' lists Rollback guide first.", "Asking 'What happens when a deploy fails?' gives an answer with [1] citations and 'Checked: every sentence cites a source.'"],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "List, note view, search, ask panel, new-note form."}, {"name": "Knowledge engine", "file": "kb.js", "role": "Links, graph, index, search, answerers, verification. Your work."}, {"name": "View", "file": "app.js", "role": "Renders notes and answers and forwards events. Your work."}],
 flow="Question → search(index, question, 3) → numbered sources → answerer (fixture or practice AI, with fallback) → verifyAnswer → answer + sources + check",
 html='''
<main class="app wide">
  <h1>Team Knowledge Base</h1>
  <p id="graph-info" class="small"></p>
  <div class="split">
    <aside>
      <label for="search">Search notes</label>
      <input id="search" type="search" autocomplete="off">
      <ul id="results" class="list"></ul>
    </aside>
    <article id="note" aria-labelledby="note-title">
      <h2 id="note-title"></h2>
      <p id="note-tags" class="muted small"></p>
      <p id="note-body"></p>
      <h3>Linked from</h3>
      <ul id="backlinks"></ul>
    </article>
  </div>
  <section aria-labelledby="ask-h">
    <h2 id="ask-h">Ask your notes</h2>
    <div class="row">
      <div class="field" style="flex:1"><label for="question">Question</label><input id="question" value="What happens when a deploy fails?" autocomplete="off"></div>
      <div class="field"><label for="answerer">Answer with</label><select id="answerer"><option value="fixture">Offline fixture</option><option value="practice">Practice AI (academy website only)</option></select></div>
      <button type="button" id="ask">Ask</button>
    </div>
    <div id="answer-box" aria-live="polite">
      <p id="answer"></p>
      <p id="answer-by" class="muted small"></p>
      <p id="answer-check"></p>
      <ol id="sources"></ol>
    </div>
  </section>
  <form id="new-note" novalidate aria-describedby="new-errors">
    <fieldset><legend>New note</legend>
      <div class="field"><label for="new-title">Title</label><input id="new-title" autocomplete="off"></div>
      <div class="field"><label for="new-body">Text (use [[Note title]] to link)</label><textarea id="new-body" rows="3"></textarea></div>
      <button type="submit">Add note</button>
    </fieldset>
    <ul id="new-errors" class="error" aria-live="polite"></ul>
  </form>
</main>
''',
 css=".app.wide { max-width: 960px; }\n.split { display: grid; grid-template-columns: minmax(200px, 1fr) 2fr; gap: 16px; }\n@media (max-width: 700px) { .split { grid-template-columns: 1fr; } }\n.error { color: #b00020; }\n.wiki { background: none; border: none; padding: 0; color: #1d4ed8; text-decoration: underline; cursor: pointer; font: inherit; }\n.missing { color: #a04500; text-decoration: underline dotted; }\n#results button { text-align: left; width: 100%; }\n.snippet { display: block; font-size: 0.85rem; color: #4b5563; }\n.ok { color: #1f7a3a; }\n.warn { color: #a04500; }\ntextarea { width: 100%; }",
 logic=[
  sec(0, "", '''
// Fictional team notes. [[Title]] links to another note.
const NOTES = %s;
const AI_URL = "https://api.example.com/ai/chat";
// demo-ai-key is the academy's fictional practice key. Never put a real API key in browser code.
const PRACTICE_KEY = "demo-ai-key";
const STOP = new Set("the a an and or of to in on for is are be with after before every each about this that it its by at as from your their what when how does do in".split(" "));
const splitSentences = (text) => text.split(/(?<=[.!?])\\s+/).map((s) => s.trim()).filter(Boolean);
''' % _json.dumps(NOTES, indent=2)),
  sec(1, "lower-case, runs of anything but a-z and 0-9 become '-', no leading or trailing '-'", r'''
// "Deploy checklist" → "deploy-checklist".
function slugify(title) {
  return title.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
}
''', ret='""'),
  sec(1, "the trimmed titles inside [[ ]] in order, without duplicates", r'''
// Titles linked from a note body.
function extractLinks(body) {
  return [...new Set([...body.matchAll(/\[\[([^\]]+)\]\]/g)].map((m) => m[1].trim()))];
}
''', ret="[]"),
  sec(1, "links[id] = ids of existing linked notes; backlinks[id] = ids of notes linking to it (in note order); broken = [{ from, title }] for links to missing notes; count = number of working links", r'''
// The link graph of all notes.
function buildGraph(notes) {
  const ids = new Set(notes.map((n) => n.id));
  const links = {}, backlinks = Object.fromEntries(notes.map((n) => [n.id, []]));
  const broken = [];
  for (const n of notes) {
    links[n.id] = [];
    for (const title of extractLinks(n.body)) {
      const id = slugify(title);
      if (ids.has(id)) {
        links[n.id].push(id);
        backlinks[id].push(n.id);
      } else broken.push({ from: n.id, title });
    }
  }
  return { links, backlinks, broken, count: Object.values(links).reduce((s, l) => s + l.length, 0) };
}
''', ret="{ links: {}, backlinks: {}, broken: [], count: 0 }"),
  sec(2, "lower-case words (a-z, 0-9) of 2+ characters that are not in STOP; [[ ]] are ignored", r'''
// Words that matter for search.
function tokenize(text) {
  return (text.toLowerCase().match(/[a-z0-9]+/g) || []).filter((w) => w.length > 1 && !STOP.has(w));
}
''', ret="[]"),
  sec(2, "for each note, term counts and length over tokenize(title + ' ' + title + ' ' + body); df = how many notes contain each term; N = notes", r'''
// A TF-IDF index. Title words count twice.
function buildIndex(notes) {
  const docs = notes.map((n) => {
    const words = tokenize(n.title + " " + n.title + " " + n.body);
    const tf = new Map();
    for (const w of words) tf.set(w, (tf.get(w) || 0) + 1);
    return { id: n.id, tf, length: words.length };
  });
  const df = new Map();
  for (const d of docs) for (const w of d.tf.keys()) df.set(w, (df.get(w) || 0) + 1);
  return { docs, df, N: docs.length };
}
''', ret="{ docs: [], df: new Map(), N: 0 }"),
  sec(2, "score = Σ over unique query terms (count / length) × (ln((N + 1) / (df + 1)) + 1); keep scores above 0, highest first (then by id), rounded to 3 decimals; at most limit", r'''
// Ranked search results [{ id, score }].
function search(index, query, limit = 5) {
  const terms = [...new Set(tokenize(query))];
  if (!terms.length) return [];
  const idf = (t) => Math.log((index.N + 1) / ((index.df.get(t) || 0) + 1)) + 1;
  return index.docs
    .map((d) => ({ id: d.id, score: terms.reduce((s, t) => s + ((d.tf.get(t) || 0) / d.length) * idf(t), 0) }))
    .filter((r) => r.score > 0)
    .sort((a, b) => b.score - a.score || a.id.localeCompare(b.id))
    .slice(0, limit)
    .map((r) => ({ id: r.id, score: Math.round(r.score * 1000) / 1000 }));
}
''', ret="[]"),
  sec(2, "the first sentence (links shown as plain titles) containing a query term, else the first sentence; cut to 80 characters with '…'", r'''
// A short excerpt for a search result.
function snippet(body, query) {
  const terms = tokenize(query);
  const sentences = splitSentences(body.replace(/\[\[([^\]]+)\]\]/g, "$1"));
  const hit = sentences.find((s) => tokenize(s).some((w) => terms.includes(w))) || sentences[0] || "";
  return hit.length > 80 ? hit.slice(0, 79) + "…" : hit;
}
''', ret='""'),
  sec(2, "messages: 'Give the note a title.', 'A note called \"x\" already exists.' (same slug), 'Write something in the note.'", r'''
// Checks a new note.
function validateNote(notes, draft) {
  const errors = [];
  const title = String(draft.title || "").trim();
  if (!title || !slugify(title)) errors.push("Give the note a title.");
  else if (notes.some((n) => n.id === slugify(title))) errors.push('A note called "' + title + '" already exists.');
  if (!String(draft.body || "").trim()) errors.push("Write something in the note.");
  return errors;
}
''', ret="[]"),
  sec(3, "{ name: 'Offline fixture', async answer({ question, sources }) }: for each source, its first sentence sharing a word with the question (or its first sentence for source 1), without the final punctuation, plus ' [n].'; join with spaces", r'''
// An offline answerer: quotes the matching sentence of each source and cites it.
function createFixtureAnswerer() {
  return {
    name: "Offline fixture",
    async answer({ question, sources }) {
      const terms = tokenize(question);
      const parts = [];
      for (const s of sources) {
        const sentences = splitSentences(s.text);
        const hit = sentences.find((x) => tokenize(x).some((w) => terms.includes(w))) || (s.n === 1 ? sentences[0] : null);
        if (hit) parts.push(hit.replace(/[.!?]+$/, "") + " [" + s.n + "].");
      }
      return parts.join(" ");
    },
  };
}
''', ret="{ name: 'Offline fixture', answer: async () => '' }"),
  sec(3, "{ name: 'Practice AI', async answer({ sources }) }: POST { prompt: 'summarize: [1] text [2] text …' } with Authorization: Bearer <key>; non-OK → Error('AI request failed (status): message'); return data.reply", r'''
// The academy's practice AI as an answerer. fetchFn is injected.
function createPracticeAnswerer({ fetchFn, url = AI_URL, key = PRACTICE_KEY }) {
  return {
    name: "Practice AI",
    async answer({ sources }) {
      const prompt = "summarize: " + sources.map((s) => "[" + s.n + "] " + s.text).join(" ");
      const response = await fetchFn(url, { method: "POST", headers: { "Content-Type": "application/json", Authorization: "Bearer " + key }, body: JSON.stringify({ prompt }) });
      const data = await response.json().catch(() => ({}));
      if (!response.ok) throw new Error("AI request failed (" + response.status + "): " + (data.error || "no details"));
      return String(data.reply ?? "");
    },
  };
}
''', ret="{ name: 'Practice AI', answer: async () => '' }"),
  sec(3, "problems: 'The answer cites no sources.', 'Citation [n] does not match a source.', 'Sentence k has no citation.'; { ok, problems, cited: sorted unique valid numbers }", r'''
// Checks the citations in an answer.
function verifyAnswer(answer, sourceCount) {
  const problems = [];
  const numbers = [...answer.matchAll(/\[(\d+)\]/g)].map((m) => Number(m[1]));
  if (!numbers.length) problems.push("The answer cites no sources.");
  for (const n of new Set(numbers)) if (n < 1 || n > sourceCount) problems.push("Citation [" + n + "] does not match a source.");
  if (numbers.length) splitSentences(answer).forEach((s, i) => { if (!/\[\d+\]/.test(s)) problems.push("Sentence " + (i + 1) + " has no citation."); });
  const cited = [...new Set(numbers.filter((n) => n >= 1 && n <= sourceCount))].sort((a, b) => a - b);
  return { ok: problems.length === 0, problems, cited };
}
''', ret="{ ok: true, problems: [], cited: [] }"),
  sec(3, "top 3 search results become sources { n, id, title, text (links as plain titles) }; none → { answer: 'No notes match this question.', by: 'Search', … }; try answerers in order recording failures; return { answer, by, failures, sources, check }", r'''
// Answers a question from the notes, with fallback and verification.
async function askQuestion(question, notes, index, answerers) {
  const results = search(index, question, 3);
  if (!results.length) return { answer: "No notes match this question.", by: "Search", failures: [], sources: [], check: { ok: true, problems: [], cited: [] } };
  const sources = results.map((r, i) => {
    const note = notes.find((x) => x.id === r.id);
    return { n: i + 1, id: note.id, title: note.title, text: note.body.replace(/\[\[([^\]]+)\]\]/g, "$1") };
  });
  const failures = [];
  for (const a of answerers) {
    try {
      const answer = await a.answer({ question, sources });
      return { answer, by: a.name, failures, sources, check: verifyAnswer(answer, sources.length) };
    } catch (error) {
      failures.push(a.name + ": " + error.message);
    }
  }
  throw new Error("No answerer could answer: " + failures.join("; "));
}
''', ret="{ answer: '', by: '', failures: [], sources: [], check: { ok: true, problems: [], cited: [] } }"),
 ],
 app=[
  sec(0, "", '''
const KEY = "jspa-kb";
const $ = (id) => document.querySelector("#" + id);
let notes = loadNotes();
let graph, index;
let openId = notes[0].id;
let ready = Promise.resolve();
const fixture = createFixtureAnswerer();
const practice = createPracticeAnswerer({ fetchFn: (...args) => fetch(...args) });
const practiceAvailable = typeof academy === "object";
const byTitle = () => [...notes].sort((a, b) => a.title.localeCompare(b.title));
function refresh() {
  graph = buildGraph(notes);
  index = buildIndex(notes);
}
'''),
  sec(1, "a button per item (data-open = id) with the title and, when given, a .snippet; 'No notes match.' when empty", '''
// The note list or the search results.
function renderList(items) {
  $("results").replaceChildren(...(items.length ? items.map((item) => {
    const li = document.createElement("li");
    const b = Object.assign(document.createElement("button"), { type: "button", textContent: item.title });
    b.dataset.open = item.id;
    if (item.snippet) b.append(Object.assign(document.createElement("span"), { className: "snippet", textContent: item.snippet }));
    li.append(b);
    return li;
  }) : [Object.assign(document.createElement("li"), { textContent: "No notes match." })]));
}
'''),
  sec(1, "show the note: title, '#tag' list, the body with [[links]] as .wiki buttons (data-open) or .missing spans '<title> (missing)', and backlink buttons (or 'No other note links here.')", '''
// Shows one note.
function openNote(id) {
  const note = notes.find((n) => n.id === id);
  if (!note) return;
  openId = id;
  $("note-title").textContent = note.title;
  $("note-tags").textContent = note.tags.map((t) => "#" + t).join(" ");
  const ids = new Set(notes.map((n) => n.id));
  $("note-body").replaceChildren(...note.body.split(/(\\[\\[[^\\]]+\\]\\])/).filter(Boolean).map((part) => {
    const m = /^\\[\\[([^\\]]+)\\]\\]$/.exec(part);
    if (!m) return document.createTextNode(part);
    const target = slugify(m[1]);
    if (!ids.has(target)) return Object.assign(document.createElement("span"), { className: "missing", textContent: m[1] + " (missing)" });
    const b = Object.assign(document.createElement("button"), { type: "button", className: "wiki", textContent: m[1] });
    b.dataset.open = target;
    return b;
  }));
  const back = graph.backlinks[id] || [];
  $("backlinks").replaceChildren(...(back.length ? back.map((from) => {
    const li = document.createElement("li");
    const b = Object.assign(document.createElement("button"), { type: "button", className: "wiki", textContent: notes.find((n) => n.id === from).title });
    b.dataset.open = from;
    li.append(b);
    return li;
  }) : [Object.assign(document.createElement("li"), { textContent: "No other note links here." })]));
}
'''),
  sec(1, "'6 notes · 7 links · missing: Testing handbook' (or '· no missing pages')", '''
// One line about the link graph.
function renderGraphInfo() {
  const missing = [...new Set(graph.broken.map((b) => b.title))];
  $("graph-info").textContent = notes.length + " notes · " + graph.count + " links · " + (missing.length ? "missing: " + missing.join(", ") : "no missing pages");
}
'''),
  sec(1, "any click on a [data-open] button inside main opens that note", '''
// Following links.
function bindNotes() {
  document.querySelector("main").addEventListener("click", (event) => {
    const b = event.target.closest("[data-open]");
    if (b) openNote(b.dataset.open);
  });
}
'''),
  sec(2, "#search input: empty → every note by title; otherwise search(index, query) mapped to { id, title, snippet }", '''
// Search as you type.
function bindSearch() {
  $("search").addEventListener("input", () => {
    const q = $("search").value;
    if (!q.trim()) return renderList(byTitle());
    renderList(search(index, q).map((r) => {
      const note = notes.find((n) => n.id === r.id);
      return { id: r.id, title: note.title, snippet: snippet(note.body, q) };
    }));
  });
}
'''),
  sec(2, "validateNote; show errors or add { id: slugify(title), title, tags: [], body }, save, refresh, re-render the list and graph line, open the new note, reset", '''
// The new-note form.
function bindNewNote() {
  $("new-note").addEventListener("submit", (event) => {
    event.preventDefault();
    const draft = { title: $("new-title").value.trim(), body: $("new-body").value.trim() };
    const errors = validateNote(notes, draft);
    $("new-errors").replaceChildren(...errors.map((e) => Object.assign(document.createElement("li"), { textContent: e })));
    if (errors.length) return;
    notes = [...notes, { id: slugify(draft.title), title: draft.title, tags: [], body: draft.body }];
    localStorage.setItem(KEY, JSON.stringify(notes));
    refresh();
    renderList(byTitle());
    renderGraphInfo();
    openNote(slugify(draft.title));
    $("new-note").reset();
  });
}
'''),
  sec(3, "[practice (only when available and chosen), then fixture]", '''
// Answerers to try, in order.
function chooseAnswerers() {
  return $("answerer").value === "practice" && practiceAvailable ? [practice, fixture] : [fixture];
}
''', ret="[fixture]"),
  sec(3, "#answer, #answer-by ('By <name>' plus ' after: <failures>'), #answer-check ('Checked: every sentence cites a source.' or 'Check failed: …'), and a source list 'Title' buttons (data-open)", '''
// Shows an answer with its sources.
function renderAnswer(r) {
  $("answer").textContent = r.answer;
  $("answer-by").textContent = "By " + r.by + (r.failures.length ? " after: " + r.failures.join("; ") : "");
  $("answer-check").className = r.check.ok ? "ok" : "warn";
  $("answer-check").textContent = !r.sources.length ? "" : r.check.ok ? "Checked: every sentence cites a source." : "Check failed: " + r.check.problems.join(" ");
  $("sources").replaceChildren(...r.sources.map((s) => {
    const li = document.createElement("li");
    const b = Object.assign(document.createElement("button"), { type: "button", className: "wiki", textContent: s.title });
    b.dataset.open = s.id;
    li.append(b);
    return li;
  }));
}
'''),
  sec(3, "Ask → ready = askQuestion(…) with aria-busy on #answer-box and the button disabled; render the result or the error; disable the practice option when it is not available", '''
// Asking questions.
function bindAsk() {
  if (!practiceAvailable) $("answerer").querySelector("[value=practice]").disabled = true;
  $("ask").addEventListener("click", () => {
    $("answer-box").setAttribute("aria-busy", "true");
    $("ask").disabled = true;
    ready = askQuestion($("question").value, notes, index, chooseAnswerers())
      .then(renderAnswer)
      .catch((error) => {
        $("answer").textContent = error.message;
      })
      .finally(() => {
        $("answer-box").setAttribute("aria-busy", "false");
        $("ask").disabled = false;
      });
  });
}
'''),
  sec(3, "parse KEY in try/catch; use it when it is a non-empty array of notes with id, title, tags and body; otherwise a copy of NOTES", '''
// Loads saved notes.
function loadNotes() {
  try {
    const s = JSON.parse(localStorage.getItem(KEY));
    if (Array.isArray(s) && s.length && s.every((n) => n && typeof n.id === "string" && typeof n.title === "string" && Array.isArray(n.tags) && typeof n.body === "string")) return s;
  } catch (e) {
    // fall through to the sample notes
  }
  return structuredClone(NOTES);
}
''', ret="structuredClone(NOTES)"),
  sec(0, "", '''
refresh();
bindNotes();
bindSearch();
bindNewNote();
bindAsk();
renderList(byTitle());
renderGraphInfo();
openNote(openId);
'''),
 ],
 tests=[
  dict(stage=1, name="Slugs and links", kind="value", expr="[slugify('  Deploy checklist! '), slugify('Q&A: 2026'), extractLinks('See [[Rollback guide]] and [[ Rollback guide ]] or [[Incident log]].'), extractLinks('no links')]", expect=["deploy-checklist", "q-a-2026", ["Rollback guide", "Incident log"], []]),
  dict(stage=1, name="The link graph", kind="value", expr="(() => { const g = buildGraph(NOTES); return [g.links['deploy-checklist'], g.backlinks['rollback-guide'], g.backlinks['onboarding'], g.broken, g.count]; })()", expect=[["release-calendar", "rollback-guide"], ["deploy-checklist", "incident-log"], [], [{"from": "code-review-rules", "title": "Testing handbook"}], 7]),
  dict(stage=2, name="Tokens and the index", kind="value", expr="(() => { const i = buildIndex(NOTES); return [tokenize('What happens when a [[Deploy]] fails, in 2026?'), i.N, i.df.get('rollback'), i.docs[1].tf.get('rollback'), i.docs[1].length]; })()", expect=[["happens", "deploy", "fails", "2026"], 6, 3, 4, 19]),
  dict(stage=2, name="Ranked search", kind="value", expr="(() => { const i = buildIndex(NOTES); return [search(i, 'rollback').map((r) => r.id), search(i, 'deploy fails').map((r) => r.id), search(i, 'the and of'), search(i, 'team channel', 1)]; })()", expect=[["rollback-guide", "incident-log", "deploy-checklist"], ["deploy-checklist", "onboarding", "release-calendar"], [], [{"id": "onboarding", "score": 0.231}]]),
  dict(stage=2, name="Snippets and new notes", kind="value", expr="[snippet(NOTES[0].body, 'rollback'), snippet(NOTES[2].body, 'zzz'), validateNote(NOTES, { title: ' ', body: '' }), validateNote(NOTES, { title: 'Rollback Guide', body: 'x' }), validateNote(NOTES, { title: 'Testing handbook', body: 'Write tests first.' })]", expect=["If a deploy fails, follow the Rollback guide.", "Releases go out every second Tuesday.", ["Give the note a title.", "Write something in the note."], ["A note called \"Rollback Guide\" already exists."], []]),
  dict(stage=3, name="Verifying citations", kind="value", expr="[verifyAnswer('Run the tests [1]. Roll back fast [2].', 3), verifyAnswer('Run the tests. Roll back [4].', 3), verifyAnswer('No idea.', 2)]", expect=[{"ok": True, "problems": [], "cited": [1, 2]}, {"ok": False, "problems": ["Citation [4] does not match a source.", "Sentence 1 has no citation."], "cited": []}, {"ok": False, "problems": ["The answer cites no sources."], "cited": []}]),
  dict(stage=3, name="Answering with sources", kind="value", expr="await (async () => { const i = buildIndex(NOTES); const r = await askQuestion('What happens when a deploy fails?', NOTES, i, [createFixtureAnswerer()]); const none = await askQuestion('zebra', NOTES, i, [createFixtureAnswerer()]); return [r.sources.map((s) => s.n + ':' + s.id), r.answer, r.check.ok, none.answer]; })()", expect=[["1:deploy-checklist", "2:onboarding", "3:release-calendar"], "If a deploy fails, follow the Rollback guide [1]. New developers read the Deploy checklist and the Code review rules in their first week [2]. See the Deploy checklist for the steps [3].", True, "No notes match this question."]),
  dict(stage=3, name="Fallback and the practice AI request", kind="value", expr="await (async () => { const calls = []; const ok = createPracticeAnswerer({ fetchFn: async (url, init) => { calls.push([url, init.headers.Authorization, JSON.parse(init.body).prompt]); return { ok: true, status: 200, json: async () => ({ reply: '[1] A rollback restores the previous build.' }) }; } }); const reply = await ok.answer({ sources: [{ n: 1, text: 'A rollback restores the previous build.' }] }); const down = createPracticeAnswerer({ fetchFn: async () => ({ ok: false, status: 401, json: async () => ({ error: 'Missing key' }) }) }); const r = await askQuestion('rollback', NOTES, buildIndex(NOTES), [down, createFixtureAnswerer()]); return [reply, calls, r.by, r.failures]; })()", expect=["[1] A rollback restores the previous build.", [["https://api.example.com/ai/chat", "Bearer demo-ai-key", "summarize: [1] A rollback restores the previous build."]], "Offline fixture", ["Practice AI: AI request failed (401): Missing key"]]),
 ],
 ui=[
  dict(stage=1, name="Notes, links and backlinks", kind="check", code="const titles = [...document.querySelectorAll('#results button')].map((b) => b.textContent); const first = document.querySelector('#note-title').textContent; document.querySelector('#note-body [data-open=\"rollback-guide\"]').click(); const back = [...document.querySelectorAll('#backlinks button')].map((b) => b.textContent).join('|'); return document.querySelector('#graph-info').textContent === '6 notes · 7 links · missing: Testing handbook' && titles[0] === 'Code review rules' && first === 'Deploy checklist' && document.querySelector('#note-title').textContent === 'Rollback guide' && back === 'Deploy checklist|Incident log'", expectText="graph line; Rollback guide backlinks"),
  dict(stage=1, name="Missing pages are marked", kind="check", code="document.querySelector('#results [data-open=\"code-review-rules\"]').click(); return document.querySelector('#note-body .missing').textContent === 'Testing handbook (missing)' && document.querySelector('#backlinks').textContent.includes('Onboarding') && document.querySelector('#note-tags').textContent === '#quality'", expectText="'Testing handbook (missing)'"),
  dict(stage=2, name="Search with snippets", kind="check", code="const s = document.querySelector('#search'); s.value = 'rollback'; s.dispatchEvent(new Event('input')); const first = document.querySelector('#results button'); const ok = first.dataset.open === 'rollback-guide' && first.querySelector('.snippet').textContent === 'A rollback restores the previous build in about five minutes.'; s.value = 'zebra'; s.dispatchEvent(new Event('input')); const none = document.querySelector('#results').textContent; s.value = ''; s.dispatchEvent(new Event('input')); return ok && none === 'No notes match.' && document.querySelectorAll('#results button').length === 6", expectText="Rollback guide first; 'No notes match.' for zebra"),
  dict(stage=2, name="Adding a note fixes a missing page", kind="check", code="document.querySelector('#new-title').value = 'Rollback guide'; document.querySelector('#new-body').value = 'x'; document.querySelector('#new-note').requestSubmit(); const err = document.querySelector('#new-errors').textContent; document.querySelector('#new-title').value = 'Testing handbook'; document.querySelector('#new-body').value = 'Write a failing test first. Link it from the [[Code review rules]].'; document.querySelector('#new-note').requestSubmit(); return err === 'A note called \"Rollback guide\" already exists.' && document.querySelector('#graph-info').textContent === '7 notes · 9 links · no missing pages' && document.querySelector('#note-title').textContent === 'Testing handbook' && JSON.parse(localStorage.getItem('jspa-kb')).length === 7", expectText="'7 notes · 9 links · no missing pages'"),
  dict(stage=3, name="Answers cite their sources", kind="check", code="document.querySelector('#ask').click(); const busy = document.querySelector('#answer-box').getAttribute('aria-busy'); await ready; const sources = [...document.querySelectorAll('#sources button')].map((b) => b.dataset.open); return busy === 'true' && /\\[1\\]/.test(document.querySelector('#answer').textContent) && document.querySelector('#answer-by').textContent === 'By Offline fixture' && document.querySelector('#answer-check').textContent === 'Checked: every sentence cites a source.' && sources[0] === 'deploy-checklist' && document.querySelector('#answer-box').getAttribute('aria-busy') === 'false'", expectText="a cited answer, checked"),
  dict(stage=3, name="Sources open their notes", kind="check", code="await ready; document.querySelector('#sources button').click(); return document.querySelector('#note-title').textContent === 'Deploy checklist'", expectText="the first source opens Deploy checklist"),
 ],
 stages=[
  dict(n=1, slug="links-and-backlinks", title="Links and backlinks", lessons=["lesson-129", "lesson-131"], goal="Connect notes with wiki links and show what links where.", concepts=["graphs from text", "backlinks", "missing pages"],
       steps=["Read NOTES and their [[links]].", "Implement slugify, extractLinks and buildGraph.", "Implement renderList, openNote, renderGraphInfo and bindNotes.", "Run the tests."]),
  dict(n=2, slug="search-index", title="A search index", lessons=["lesson-140", "lesson-128"], goal="Rank notes with TF-IDF and add new notes.", concepts=["tokenizing", "TF-IDF ranking", "rebuilding derived data"],
       steps=["Implement tokenize, buildIndex, search, snippet and validateNote.", "Implement bindSearch and bindNewNote.", "Search, then add the missing Testing handbook.", "Run the tests."]),
  dict(n=3, slug="answers-with-citations", title="Answers with citations", lessons=["lesson-140", "lesson-138", "lesson-135"], goal="Answer questions from the notes, cite the sources and check the citations.", concepts=["retrieval before generation", "injected answerers and fallback", "verifying AI output"],
       steps=["Implement createFixtureAnswerer, createPracticeAnswerer, verifyAnswer and askQuestion.", "Implement chooseAnswerers, renderAnswer, bindAsk and loadNotes.", "Ask a question and open a source.", "Run all the tests."]),
 ],
 troubleshooting=[("Backlinks are empty after adding a note.", "Rebuild the graph and the index after every change (refresh())."), ("Common words dominate search.", "The idf part lowers words that appear in many notes; check df and N."), ("The answer has no citations.", "verifyAnswer reports it; never show an uncited answer as fact.")],
 extensions=["Highlight the query words in snippets.", "Show a small graph of the open note and its neighbours.", "Let the answerer refuse when the best search score is too low."],
 prompts=prompts("AI-Powered Knowledge Base", "explain how TF-IDF ranks Rollback guide above other notes for 'rollback'.", "check verifyAnswer for answers it would wrongly accept.", "add tag filters to the search."),
 sampleData={"notes.json": NOTES},
 demo="document.querySelector('#ask').click();",
)

# ---------------------------------------------------------------- Project 60
SKILLS = ["DOM", "Async", "Testing", "Node.js", "Architecture", "Accessibility", "AI", "Security", "Performance"]
ENTRIES = [
  {"id": "e1", "title": "Expense Tracking Dashboard", "project": 23, "level": 3, "skills": ["DOM", "Accessibility"], "summary": "A dashboard that records expenses, filters them by month and category and draws an accessible chart.", "challenge": "Keeping the chart, the totals and the filters in sync.", "learned": "Render everything from one state object.", "repo": "https://github.com/example/expense-dashboard", "tests": 24, "a11yChecked": True},
  {"id": "e2", "title": "Weather Data Dashboard", "project": 31, "level": 4, "skills": ["Async", "DOM"], "summary": "Loads several cities in parallel, survives a failing city and remembers the user's list.", "challenge": "One failed request hid every other city.", "learned": "Promise.allSettled keeps partial results.", "repo": "https://github.com/example/weather-dashboard", "tests": 8, "a11yChecked": True},
  {"id": "e3", "title": "Professional REST API and Client", "project": 50, "level": 5, "skills": ["Node.js", "Testing", "Security", "Architecture"], "summary": "A project tracker API with roles, validation and tests, plus a browser client for it.", "challenge": "Checking permissions in one place for every route.", "learned": "Middleware keeps cross-cutting rules out of handlers.", "repo": "https://github.com/example/project-tracker", "tests": 40, "a11yChecked": False},
  {"id": "e4", "title": "Code Review Dashboard", "project": 54, "level": 6, "skills": ["Architecture", "Testing"], "summary": "Parses a diff, runs review rules, scores risk and writes the review decision as Markdown.", "challenge": "Getting the new line numbers right in every hunk.", "learned": "Small parsers are easiest to test line by line.", "repo": "", "tests": 22, "a11yChecked": True},
  {"id": "e5", "title": "AI Knowledge Base", "project": 59, "level": 6, "skills": ["AI", "Architecture", "Testing"], "summary": "Linked notes with TF-IDF search and AI answers that cite their sources and are checked.", "challenge": "Trusting AI answers without reading every note.", "learned": "Retrieval and verification matter more than the model.", "repo": "https://github.com/example/knowledge-base", "tests": 26, "a11yChecked": True},
]

P60 = dict(
 number=60, level=6, appTitle="Professional Application Engineering Portfolio", logicFile="portfolio.js",
 logicIntro="the portfolio's rules: entry validation, a readiness score with the missing evidence, a skills matrix with gaps, sorting, summaries, Markdown and case-study writing, and JSON import/export.",
 appIntro="draws the entry cards, the skills matrix, the summary, the Markdown and case-study previews, the add-entry form and import/export. You write this file.",
 summary="The academy's final project: a portfolio builder for the applications you made in this course. Each entry shows a readiness score and what evidence is missing (code link, tests, accessibility check), a skills matrix shows what your portfolio proves and where the gaps are, and the portfolio is written out as a Markdown README and case studies you can publish.",
 problem="A portfolio is judged on evidence: working code, tests, accessibility, a clear explanation of the problem and what you learned. Collecting that by hand is easy to get wrong. This project treats the portfolio as data with rules (validation, a readiness score, a skills matrix) and generates the published text from it, so the README always matches the evidence.",
 scope=SCOPE6,
 requirements=["Entries are validated: title, a 40–280 character summary, known skills, an https:// code link (optional), whole-number tests and one entry per project.", "Readiness gives 20 points each for a full summary, a code link, 10+ tests, an accessibility check and 2+ skills, and lists what is missing.", "A skills matrix lists every skill with the projects that show it, and the gaps.", "Entries sort by readiness, level or title.", "The portfolio is written as a Markdown README, and each entry as a case study.", "Portfolios export to JSON and import with validation; the portfolio is saved."],
 userStories=["As a graduate, I want to know which entries still need work before I share them.", "As a graduate, I want a README generated from my entries.", "As a reviewer, I want to see which skills each project demonstrates."],
 acceptance=["The summary reads '5 entries · 2 ready · average readiness 88% · levels 3, 4, 5, 6 · gaps: Performance'.", "Weather Data Dashboard shows 80% and 'Add at least 10 tests.'", "The matrix row for Testing lists projects 50, 54 and 59.", "Adding an entry with a 10-character summary shows 'Summary must be 40–280 characters.'"],
 layers=[{"name": "Page", "file": "index.html + style.css", "role": "Cards, matrix, summary, previews, form, import/export."}, {"name": "Portfolio rules", "file": "portfolio.js", "role": "Validation, readiness, matrix, sorting, writing, import/export. Your work."}, {"name": "View", "file": "app.js", "role": "Renders and forwards events. Your work."}],
 flow="entries → readiness + skillsMatrix + portfolioSummary → cards, matrix, summary · Add → validateEntry → save · Write → toMarkdown / caseStudy · Export ↔ importPortfolio",
 html='''
<main class="app wide">
  <h1>My Engineering Portfolio</h1>
  <p id="summary" role="status"></p>
  <div class="row"><div class="field"><label for="sort">Sort by</label><select id="sort"><option value="readiness">Readiness</option><option value="level">Level</option><option value="title">Title</option></select></div></div>
  <div id="entries" class="cards"></div>
  <h2>Skills matrix</h2>
  <table class="data"><thead><tr><th scope="col">Skill</th><th scope="col">Projects</th><th scope="col">Count</th></tr></thead><tbody id="matrix"></tbody></table>
  <h2>Case study</h2>
  <textarea id="case-study" rows="9" readonly aria-label="Case study"></textarea>
  <h2>README</h2>
  <textarea id="readme" rows="10" readonly aria-label="Portfolio README in Markdown"></textarea>
  <form id="entry-form" novalidate aria-describedby="entry-errors">
    <fieldset><legend>Add an entry</legend>
      <div class="row">
        <div class="field" style="flex:1"><label for="f-title">Title</label><input id="f-title" autocomplete="off"></div>
        <div class="field"><label for="f-project">Project number</label><input id="f-project" type="number" min="1" max="60"></div>
        <div class="field"><label for="f-level">Level</label><select id="f-level"><option>1</option><option>2</option><option>3</option><option>4</option><option>5</option><option selected>6</option></select></div>
      </div>
      <fieldset id="f-skills"><legend>Skills shown</legend></fieldset>
      <div class="field"><label for="f-summary">Summary (40–280 characters)</label><textarea id="f-summary" rows="2"></textarea></div>
      <div class="row">
        <div class="field" style="flex:1"><label for="f-repo">Code link (https://)</label><input id="f-repo" type="url" autocomplete="off"></div>
        <div class="field"><label for="f-tests">Tests</label><input id="f-tests" type="number" min="0" value="0"></div>
        <label class="check"><input type="checkbox" id="f-a11y"> Accessibility checked</label>
      </div>
      <button type="submit">Add entry</button>
    </fieldset>
    <ul id="entry-errors" class="error" aria-live="polite"></ul>
  </form>
  <h2>Import and export</h2>
  <label for="io">Portfolio as JSON</label>
  <textarea id="io" rows="5"></textarea>
  <p class="row"><button type="button" id="export">Export</button><button type="button" id="import">Import</button></p>
  <p id="io-status" role="status"></p>
</main>
''',
 css=".app.wide { max-width: 980px; }\n.error { color: #b00020; }\n.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 12px; }\n.card { border: 1px solid #dde2ea; border-radius: 12px; padding: 12px; background: #fff; }\n.card h3 { margin: 0 0 4px; font-size: 1.05rem; }\n.bar { height: 10px; background: #e7ebf3; border-radius: 99px; overflow: hidden; margin: 6px 0; }\n.bar > span { display: block; height: 100%; background: #1f7a3a; }\n.missing { color: #a04500; font-size: 0.9rem; padding-left: 18px; }\ntable.data { border-collapse: collapse; width: 100%; }\ntable.data td, table.data th { border-bottom: 1px solid #dde2ea; padding: 6px; text-align: left; }\n.gap { color: #a04500; }\ntextarea { width: 100%; font-family: ui-monospace, monospace; }\n.check { display: flex; gap: 6px; align-items: center; }\n#f-skills label { margin-right: 10px; }",
 logic=[
  sec(0, "", '''
// The skills a portfolio can show, and a fictional graduate's entries.
const SKILLS = %s;
const ENTRIES = %s;
''' % (_json.dumps(SKILLS), _json.dumps(ENTRIES, indent=2))),
  sec(1, "messages: 'Give the entry a title.', 'Project must be a number from 1 to 60.', 'Summary must be 40–280 characters.', 'Choose at least one skill.', 'Unknown skill \"x\".', 'Code link must start with https://.', 'Tests must be a whole number of 0 or more.', 'An entry for project n already exists.' (another id)", r'''
// Checks an entry. existing = the other entries.
function validateEntry(entry, existing) {
  const errors = [];
  if (!String(entry.title || "").trim()) errors.push("Give the entry a title.");
  if (!Number.isInteger(entry.project) || entry.project < 1 || entry.project > 60) errors.push("Project must be a number from 1 to 60.");
  else if (existing.some((e) => e.project === entry.project && e.id !== entry.id)) errors.push("An entry for project " + entry.project + " already exists.");
  const summary = String(entry.summary || "").trim();
  if (summary.length < 40 || summary.length > 280) errors.push("Summary must be 40–280 characters.");
  const skills = Array.isArray(entry.skills) ? entry.skills : [];
  if (!skills.length) errors.push("Choose at least one skill.");
  for (const s of skills) if (!SKILLS.includes(s)) errors.push('Unknown skill "' + s + '".');
  if (entry.repo && !/^https:\/\/\S+$/.test(entry.repo)) errors.push("Code link must start with https://.");
  if (!Number.isInteger(entry.tests) || entry.tests < 0) errors.push("Tests must be a whole number of 0 or more.");
  return errors;
}
''', ret="[]"),
  sec(1, "20 points each: summary ≥ 40 characters ('Write a longer summary.'), repo ('Add a code link.'), tests ≥ 10 ('Add at least 10 tests.'), a11yChecked ('Run an accessibility check.'), 2+ skills ('Show at least two skills.'); { score, missing }", r'''
// How ready is an entry to share?
function readiness(entry) {
  const checks = [
    [String(entry.summary || "").trim().length >= 40, "Write a longer summary."],
    [Boolean(entry.repo), "Add a code link."],
    [entry.tests >= 10, "Add at least 10 tests."],
    [entry.a11yChecked === true, "Run an accessibility check."],
    [(entry.skills || []).length >= 2, "Show at least two skills."],
  ];
  return { score: checks.filter(([ok]) => ok).length * 20, missing: checks.filter(([ok]) => !ok).map(([, m]) => m) };
}
''', ret="{ score: 0, missing: [] }"),
  sec(2, "a row per SKILLS item, in that order: { skill, projects: sorted project numbers that show it, count }", r'''
// Which projects prove which skills.
function skillsMatrix(entries) {
  return SKILLS.map((skill) => {
    const projects = entries.filter((e) => e.skills.includes(skill)).map((e) => e.project).sort((a, b) => a - b);
    return { skill, projects, count: projects.length };
  });
}
''', ret="[]"),
  sec(2, "a sorted copy: 'readiness' (score high → low, then title), 'level' (level high → low, then project), 'title' (A → Z)", r'''
// Sorted copy of the entries.
function sortEntries(entries, by) {
  const byTitle = (a, b) => a.title.localeCompare(b.title);
  const rules = {
    readiness: (a, b) => readiness(b).score - readiness(a).score || byTitle(a, b),
    level: (a, b) => b.level - a.level || a.project - b.project,
    title: byTitle,
  };
  return [...entries].sort(rules[by] || byTitle);
}
''', ret="entries"),
  sec(2, "{ entries, ready (score 100), average (rounded), levels (sorted unique), gaps (skills with count 0) }", r'''
// The portfolio at a glance.
function portfolioSummary(entries) {
  const scores = entries.map((e) => readiness(e).score);
  return {
    entries: entries.length,
    ready: scores.filter((s) => s === 100).length,
    average: entries.length ? Math.round(scores.reduce((a, b) => a + b, 0) / entries.length) : 0,
    levels: [...new Set(entries.map((e) => e.level))].sort((a, b) => a - b),
    gaps: skillsMatrix(entries).filter((r) => r.count === 0).map((r) => r.skill),
  };
}
''', ret="{ entries: entries.length, ready: 0, average: 0, levels: [], gaps: [] }"),
  sec(3, "'# Portfolio', then per entry: '## <title>', 'Project n · Level n · <skills joined with \", \">', the summary, and '- Tests: n', '- Accessibility checked: yes|no', '- Code: <repo>' (only with a repo); blocks separated by blank lines", r'''
// The portfolio README.
function toMarkdown(entries) {
  const blocks = entries.map((e) => {
    const facts = ["- Tests: " + e.tests, "- Accessibility checked: " + (e.a11yChecked ? "yes" : "no")];
    if (e.repo) facts.push("- Code: " + e.repo);
    return ["## " + e.title, "Project " + e.project + " · Level " + e.level + " · " + e.skills.join(", "), "", e.summary, "", ...facts].join("\n");
  });
  return ["# Portfolio", ...blocks].join("\n\n");
}
''', ret='""'),
  sec(3, "'## <title>: case study', then '**Challenge:** …', '**What I built:** <summary>', '**What I learned:** …', '**Evidence:** n tests, accessibility checked|not yet checked, code at <repo>|code link to add'; blank lines between", r'''
// One entry as a short case study.
function caseStudy(e) {
  const evidence = e.tests + " tests, " + (e.a11yChecked ? "accessibility checked" : "accessibility not yet checked") + ", " + (e.repo ? "code at " + e.repo : "code link to add");
  return ["## " + e.title + ": case study", "**Challenge:** " + (e.challenge || "—"), "**What I built:** " + e.summary, "**What I learned:** " + (e.learned || "—"), "**Evidence:** " + evidence].join("\n\n");
}
''', ret='""'),
  sec(3, "JSON.stringify({ version: 1, entries }, null, 2)", r'''
// The portfolio as a JSON file.
function exportPortfolio(entries) {
  return JSON.stringify({ version: 1, entries }, null, 2);
}
''', ret='""'),
  sec(3, "parse ('The file is not valid JSON.'); need version 1 and an entries array ('Not a portfolio file.'); keep valid entries (each checked against the ones kept so far), report 'Entry n (title): message' for the rest", r'''
// Reads a portfolio file. Returns { entries, errors }.
function importPortfolio(text) {
  let data;
  try {
    data = JSON.parse(text);
  } catch (e) {
    return { entries: [], errors: ["The file is not valid JSON."] };
  }
  if (!data || data.version !== 1 || !Array.isArray(data.entries)) return { entries: [], errors: ["Not a portfolio file."] };
  const entries = [], errors = [];
  data.entries.forEach((entry, i) => {
    const problems = entry && typeof entry === "object" ? validateEntry(entry, entries) : ["An entry must be an object."];
    if (problems.length) errors.push(...problems.map((p) => "Entry " + (i + 1) + " (" + (entry && entry.title ? entry.title : "no title") + "): " + p));
    else entries.push({ ...entry, id: String(entry.id || "e" + (i + 1)) });
  });
  return { entries, errors };
}
''', ret="{ entries: [], errors: [] }"),
 ],
 app=[
  sec(0, "", '''
const KEY = "jspa-portfolio";
const $ = (id) => document.querySelector("#" + id);
let entries = loadEntries();
let selectedId = entries[0] ? entries[0].id : null;
let nextId = 100;
'''),
  sec(1, "a .card per entry (in sortEntries order by #sort): title, 'Project n · Level n', skills, a role=progressbar readiness bar with aria-valuenow, 'Readiness n%', the missing list (.missing) and a 'Case study' button (data-case)", '''
// The entry cards.
function renderEntries() {
  $("entries").replaceChildren(...sortEntries(entries, $("sort").value).map((e) => {
    const r = readiness(e);
    const card = Object.assign(document.createElement("article"), { className: "card" });
    card.dataset.id = e.id;
    const bar = document.createElement("div");
    bar.className = "bar";
    bar.setAttribute("role", "progressbar");
    bar.setAttribute("aria-label", e.title + " readiness");
    bar.setAttribute("aria-valuemin", "0");
    bar.setAttribute("aria-valuemax", "100");
    bar.setAttribute("aria-valuenow", String(r.score));
    bar.append(Object.assign(document.createElement("span"), { style: "width:" + r.score + "%" }));
    const missing = Object.assign(document.createElement("ul"), { className: "missing" });
    missing.append(...r.missing.map((m) => Object.assign(document.createElement("li"), { textContent: m })));
    const b = Object.assign(document.createElement("button"), { type: "button", textContent: "Case study" });
    b.dataset.case = e.id;
    b.setAttribute("aria-label", "Case study for " + e.title);
    card.append(Object.assign(document.createElement("h3"), { textContent: e.title }), Object.assign(document.createElement("p"), { className: "small", textContent: "Project " + e.project + " · Level " + e.level + " · " + e.skills.join(", ") }), bar, Object.assign(document.createElement("p"), { className: "score", textContent: "Readiness " + r.score + "%" }), missing, b);
    return card;
  }));
}
'''),
  sec(1, "a checkbox per SKILLS item inside #f-skills (value = skill), after the legend", '''
// Skill choices for the form.
function renderSkillChoices() {
  $("f-skills").replaceChildren(Object.assign(document.createElement("legend"), { textContent: "Skills shown" }), ...SKILLS.map((s) => {
    const label = document.createElement("label");
    label.append(Object.assign(document.createElement("input"), { type: "checkbox", value: s }), " " + s);
    return label;
  }));
}
'''),
  sec(1, "build an entry from the form (project, level and tests as numbers; empty project → NaN), validateEntry against entries, show errors or add it with id 'e' + nextId, save, reset and render", '''
// The add-entry form.
function bindForm() {
  $("entry-form").addEventListener("submit", (event) => {
    event.preventDefault();
    const entry = {
      id: "e" + nextId,
      title: $("f-title").value.trim(),
      project: $("f-project").value === "" ? NaN : Number($("f-project").value),
      level: Number($("f-level").value),
      skills: [...$("f-skills").querySelectorAll("input:checked")].map((i) => i.value),
      summary: $("f-summary").value.trim(),
      challenge: "",
      learned: "",
      repo: $("f-repo").value.trim(),
      tests: Number($("f-tests").value || 0),
      a11yChecked: $("f-a11y").checked,
    };
    const errors = validateEntry(entry, entries);
    $("entry-errors").replaceChildren(...errors.map((e) => Object.assign(document.createElement("li"), { textContent: e })));
    if (errors.length) return;
    nextId += 1;
    entries = [...entries, entry];
    save();
    $("entry-form").reset();
    render();
  });
}
'''),
  sec(2, "a row per skillsMatrix row: skill, project numbers ('—' and class gap when none), count", '''
// The skills matrix.
function renderMatrix() {
  $("matrix").replaceChildren(...skillsMatrix(entries).map((r) => {
    const tr = document.createElement("tr");
    if (!r.count) tr.className = "gap";
    for (const v of [r.skill, r.projects.join(", ") || "—", String(r.count)]) tr.append(Object.assign(document.createElement("td"), { textContent: v }));
    return tr;
  }));
}
'''),
  sec(2, "'5 entries · 2 ready · average readiness 88% · levels 3, 4, 5, 6 · gaps: Performance' (or 'no gaps')", '''
// The summary line.
function renderSummary() {
  const s = portfolioSummary(entries);
  $("summary").textContent = s.entries + " entries · " + s.ready + " ready · average readiness " + s.average + "% · levels " + s.levels.join(", ") + " · " + (s.gaps.length ? "gaps: " + s.gaps.join(", ") : "no gaps");
}
'''),
  sec(2, "#sort change → renderEntries", '''
// Sorting.
function bindSort() {
  $("sort").addEventListener("change", renderEntries);
}
'''),
  sec(3, "#readme gets toMarkdown(entries in the current sort order); #case-study gets caseStudy of the selected entry", '''
// The written portfolio.
function renderWriting() {
  $("readme").value = toMarkdown(sortEntries(entries, $("sort").value));
  const e = entries.find((x) => x.id === selectedId);
  $("case-study").value = e ? caseStudy(e) : "";
}
'''),
  sec(3, "Case study buttons select an entry and render the writing; Export fills #io; Import runs importPortfolio, replaces the entries when any are valid and reports 'Imported n entries.' (or 'Nothing imported.') plus the errors", '''
// Case studies, export and import.
function bindWriting() {
  $("entries").addEventListener("click", (event) => {
    const b = event.target.closest("[data-case]");
    if (!b) return;
    selectedId = b.dataset.case;
    renderWriting();
  });
  $("export").addEventListener("click", () => {
    $("io").value = exportPortfolio(entries);
    $("io-status").textContent = "Exported " + entries.length + " entries.";
  });
  $("import").addEventListener("click", () => {
    const r = importPortfolio($("io").value);
    if (r.entries.length) {
      entries = r.entries;
      selectedId = entries[0].id;
      save();
      render();
    }
    $("io-status").textContent = [r.entries.length ? "Imported " + r.entries.length + " entries." : "Nothing imported.", ...r.errors].join(" ");
  });
  $("sort").addEventListener("change", renderWriting);
}
'''),
  sec(3, "write exportPortfolio(entries) to KEY", '''
// Saves the portfolio.
function save() {
  localStorage.setItem(KEY, exportPortfolio(entries));
}
'''),
  sec(3, "read KEY with importPortfolio; fall back to a copy of ENTRIES", '''
// Loads the portfolio.
function loadEntries() {
  const saved = localStorage.getItem(KEY);
  const r = saved ? importPortfolio(saved) : { entries: [] };
  return r.entries.length ? r.entries : structuredClone(ENTRIES);
}
''', ret="structuredClone(ENTRIES)"),
  sec(0, "", '''
function render() {
  renderEntries();
  renderMatrix();
  renderSummary();
  renderWriting();
}
renderSkillChoices();
bindForm();
bindSort();
bindWriting();
render();
'''),
 ],
 tests=[
  dict(stage=1, name="Validating entries", kind="value", expr="[validateEntry({ title: '', project: 0, summary: 'short', skills: [], repo: 'http://x', tests: -1 }, ENTRIES), validateEntry({ ...ENTRIES[0], id: 'new', skills: ['DOM', 'Magic'] }, ENTRIES), validateEntry(ENTRIES[0], ENTRIES)]", expect=[["Give the entry a title.", "Project must be a number from 1 to 60.", "Summary must be 40–280 characters.", "Choose at least one skill.", "Code link must start with https://.", "Tests must be a whole number of 0 or more."], ["An entry for project 23 already exists.", "Unknown skill \"Magic\"."], []]),
  dict(stage=1, name="Readiness", kind="value", expr="[ENTRIES.map((e) => readiness(e).score), readiness(ENTRIES[1]).missing, readiness({ summary: '', skills: [], tests: 0 })]", expect=[[100, 80, 80, 80, 100], ["Add at least 10 tests."], {"score": 0, "missing": ["Write a longer summary.", "Add a code link.", "Add at least 10 tests.", "Run an accessibility check.", "Show at least two skills."]}]),
  dict(stage=2, name="Skills matrix", kind="value", expr="skillsMatrix(ENTRIES).map((r) => r.skill + ':' + r.projects.join('/'))", expect=["DOM:23/31", "Async:31", "Testing:50/54/59", "Node.js:50", "Architecture:50/54/59", "Accessibility:23", "AI:59", "Security:50", "Performance:"]),
  dict(stage=2, name="Sorting and the summary", kind="value", expr="[sortEntries(ENTRIES, 'readiness').map((e) => e.id), sortEntries(ENTRIES, 'level').map((e) => e.id), sortEntries(ENTRIES, 'title').map((e) => e.id), ENTRIES[0].id, portfolioSummary(ENTRIES), portfolioSummary([])]", expect=[["e5", "e1", "e4", "e3", "e2"], ["e4", "e5", "e3", "e2", "e1"], ["e5", "e4", "e1", "e3", "e2"], "e1", {"entries": 5, "ready": 2, "average": 88, "levels": [3, 4, 5, 6], "gaps": ["Performance"]}, {"entries": 0, "ready": 0, "average": 0, "levels": [], "gaps": SKILLS}]),
  dict(stage=3, name="Markdown and case studies", kind="value", expr="[toMarkdown([ENTRIES[3]]), caseStudy(ENTRIES[2])]", expect=["# Portfolio\n\n## Code Review Dashboard\nProject 54 · Level 6 · Architecture, Testing\n\nParses a diff, runs review rules, scores risk and writes the review decision as Markdown.\n\n- Tests: 22\n- Accessibility checked: yes", "## Professional REST API and Client: case study\n\n**Challenge:** Checking permissions in one place for every route.\n\n**What I built:** A project tracker API with roles, validation and tests, plus a browser client for it.\n\n**What I learned:** Middleware keeps cross-cutting rules out of handlers.\n\n**Evidence:** 40 tests, accessibility not yet checked, code at https://github.com/example/project-tracker"]),
  dict(stage=3, name="Import and export", kind="value", expr="(() => { const back = importPortfolio(exportPortfolio(ENTRIES)); const dup = importPortfolio(JSON.stringify({ version: 1, entries: [ENTRIES[0], { ...ENTRIES[0], id: 'x' }] })); return [back.entries.length, back.errors, dup.entries.length, dup.errors, importPortfolio('{').errors, importPortfolio('[]').errors]; })()", expect=[5, [], 1, ["Entry 2 (Expense Tracking Dashboard): An entry for project 23 already exists."], ["The file is not valid JSON."], ["Not a portfolio file."]]),
 ],
 ui=[
  dict(stage=1, name="Cards show readiness and what is missing", kind="check", code="const card = document.querySelector('.card[data-id=e2]'); return document.querySelectorAll('.card').length === 5 && card.querySelector('.score').textContent === 'Readiness 80%' && card.querySelector('[role=progressbar]').getAttribute('aria-valuenow') === '80' && card.querySelector('.missing').textContent === 'Add at least 10 tests.' && document.querySelectorAll('#f-skills input').length === 9", expectText="5 cards; Weather 80% with 'Add at least 10 tests.'"),
  dict(stage=1, name="Adding an entry", kind="check", code="const form = document.querySelector('#entry-form'); document.querySelector('#f-title').value = 'Developer Toolkit'; document.querySelector('#f-project').value = '58'; document.querySelector('#f-summary').value = 'Too short'; form.requestSubmit(); const errors = [...document.querySelectorAll('#entry-errors li')].map((li) => li.textContent).join('|'); document.querySelector('#f-summary').value = 'A registry of developer tools with pipelines and share codes, built as plugins.'; document.querySelector('#f-skills input[value=Architecture]').checked = true; document.querySelector('#f-skills input[value=Performance]').checked = true; document.querySelector('#f-tests').value = '18'; document.querySelector('#f-a11y').checked = true; form.requestSubmit(); const card = document.querySelector('.card[data-id=e100]'); return errors === 'Summary must be 40–280 characters.|Choose at least one skill.' && card && card.querySelector('.score').textContent === 'Readiness 80%' && card.querySelector('.missing').textContent === 'Add a code link.'", expectText="two messages, then a sixth card at 80%"),
  dict(stage=2, name="Matrix, summary and sorting", kind="check", code="const rows = [...document.querySelectorAll('#matrix tr')]; const testing = rows.find((r) => r.cells[0].textContent === 'Testing'); const sort = document.querySelector('#sort'); sort.value = 'level'; sort.dispatchEvent(new Event('change')); const first = document.querySelector('.card').dataset.id; sort.value = 'readiness'; sort.dispatchEvent(new Event('change')); return testing.cells[1].textContent === '50, 54, 59' && rows.filter((r) => r.className === 'gap').length === 0 && document.querySelector('#summary').textContent === '6 entries · 2 ready · average readiness 87% · levels 3, 4, 5, 6 · no gaps' && first === 'e4' && document.querySelector('.card').dataset.id === 'e5'", expectText="'6 entries · 2 ready · average readiness 87% · levels 3, 4, 5, 6 · no gaps'"),
  dict(stage=3, name="README and case study", kind="check", code="document.querySelector('[data-case=e3]').click(); return document.querySelector('#case-study').value.startsWith('## Professional REST API and Client: case study') && document.querySelector('#readme').value.startsWith('# Portfolio\\n\\n## AI Knowledge Base') && JSON.parse(localStorage.getItem('jspa-portfolio')).entries.length === 6", expectText="case study for project 50; README starts with the readiest entry"),
  dict(stage=3, name="Export and import", kind="check", code="document.querySelector('#export').click(); const file = JSON.parse(document.querySelector('#io').value); document.querySelector('#io').value = '{'; document.querySelector('#import').click(); const bad = document.querySelector('#io-status').textContent; document.querySelector('#io').value = JSON.stringify({ version: 1, entries: file.entries.slice(0, 2) }); document.querySelector('#import').click(); return file.entries.length === 6 && bad === 'Nothing imported. The file is not valid JSON.' && document.querySelector('#io-status').textContent === 'Imported 2 entries.' && document.querySelectorAll('.card').length === 2", expectText="'Imported 2 entries.'"),
 ],
 stages=[
  dict(n=1, slug="entries-and-readiness", title="Entries and readiness", lessons=["lesson-146", "lesson-127"], goal="Validate portfolio entries and score how ready each one is to share.", concepts=["validation as acceptance criteria", "scores that explain themselves", "evidence over claims"],
       steps=["Read SKILLS and ENTRIES.", "Implement validateEntry and readiness.", "Implement renderEntries, renderSkillChoices and bindForm.", "Run the tests."]),
  dict(n=2, slug="skills-and-summary", title="Skills matrix and summary", lessons=["lesson-148", "lesson-128"], goal="Show which skills the portfolio proves, where the gaps are, and sort the entries.", concepts=["matrices from lists", "derived summaries", "comparator chains"],
       steps=["Implement skillsMatrix, sortEntries and portfolioSummary.", "Implement renderMatrix, renderSummary and bindSort.", "Add an entry that fills a gap.", "Run the tests."]),
  dict(n=3, slug="publish", title="Write and publish", lessons=["lesson-149", "lesson-150"], goal="Generate the README and case studies from the data, and move the portfolio as JSON.", concepts=["generated documentation", "telling the story of a project", "import with validation"],
       steps=["Implement toMarkdown, caseStudy, exportPortfolio and importPortfolio.", "Implement renderWriting, bindWriting, save and loadEntries.", "Read your README and a case study, then export them.", "Run all the tests. Congratulations: this is the academy's final project."]),
 ],
 troubleshooting=[("Every entry scores 100.", "readiness must check each piece of evidence separately and say what is missing."), ("The README does not match the cards.", "Generate both from the same entries and the same sort order."), ("An import adds the same project twice.", "Validate each entry against the ones already kept.")],
 extensions=["Add screenshots (as links) to each entry and the README.", "Export the case studies as a single HTML page.", "Add your own projects from outside the academy."],
 prompts=prompts("Professional Application Engineering Portfolio", "review my case study text for clarity and evidence.", "check readiness and validateEntry against the acceptance criteria.", "add a 'live demo link' field and include it in readiness and the README."),
 sampleData={"portfolio.json": {"version": 1, "entries": ENTRIES}},
 demo="document.querySelector('[data-case=e5]').click();",
)
