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

// The forecast panel.
function renderForecast() {
  const f = forecast(deals.all());
  $("forecast").replaceChildren(...[["Open pipeline", f.open], ["Weighted forecast", f.weighted], ["Won", f.won]].flatMap(([k, v]) => [Object.assign(document.createElement("dt"), { textContent: k }), Object.assign(document.createElement("dd"), { textContent: money.format(v) })]));
}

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

// Saves both repositories.
function save() {
  localStorage.setItem(KEY, JSON.stringify({ contacts: contacts.all(), deals: deals.all() }));
}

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
