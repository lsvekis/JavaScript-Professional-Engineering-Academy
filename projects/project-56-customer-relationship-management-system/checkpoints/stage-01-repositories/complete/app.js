// app.js · draws the pipeline board, contacts, the forecast and the follow-up list, and handles the forms. You write this file.

const KEY = "jspa-crm";
const $ = (id) => document.querySelector("#" + id);
const money = new Intl.NumberFormat("en-US", { style: "currency", currency: "USD", maximumFractionDigits: 0 });
const saved = loadSaved();
const contacts = createRepository(saved.contacts, "c");
const deals = createRepository(saved.deals, "d");
const crm = createCrm({ contacts, deals, clock: () => $("today").value });
const LABELS = { lead: "Lead", qualified: "Qualified", proposal: "Proposal", won: "Won", lost: "Lost" };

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

// The pipeline board.
function renderBoard() {
  // TODO (stage 2): a .column per stage: h2 'Proposal (1) · $12,000', then a li.deal per deal (title, company, value) with a 'Move <title> to' select listing MOVES for its stage (data-deal); hide cards not in searchDeals
}

// Moving deals and adding new ones.
function bindDeals() {
  // TODO (stage 2): select change → crm.moveDeal in try/catch (errors in #board-error); deal form → crm.addDeal in try/catch (errors in #deal-error); save and render on success
}

// The forecast panel.
function renderForecast() {
  // TODO (stage 3): #forecast: dt/dd pairs 'Open pipeline', 'Weighted forecast', 'Won'
}

// Who needs a call.
function renderFollowUps() {
  // TODO (stage 3): li per follow-up: '<title> · <company> · n days' and a 'Log a call' button (data-log); 'Everyone is up to date.' when empty
}

// Follow-ups, today and search.
function bindReports() {
  // TODO (stage 3): Log a call → crm.logActivity, save, render; #today and #search changes re-render
}

// Saves both repositories.
function save() {
  // TODO (stage 3): write { contacts: contacts.all(), deals: deals.all() } to KEY
}

// Loads saved records.
function loadSaved() {
  // TODO (stage 3): parse KEY in try/catch; use it when contacts and deals are arrays; otherwise { contacts: CONTACTS, deals: DEALS }
  return { contacts: CONTACTS, deals: DEALS };
}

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
