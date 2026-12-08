// crm.js · a small CRM in layers: a repository for each kind of record, a service that owns the sales pipeline rules, and reports (forecast, follow-ups, search). The clock is injected.

// Fictional customers and deals.
const CONTACTS = [
  {
    "id": "c1",
    "name": "Mira Chen",
    "company": "Northwind Studio",
    "email": "mira@example.com"
  },
  {
    "id": "c2",
    "name": "Tom Alvarez",
    "company": "Blue Harbor Cafe",
    "email": "tom@example.com"
  },
  {
    "id": "c3",
    "name": "Priya Nair",
    "company": "Greenleaf Clinic",
    "email": "priya@example.com"
  },
  {
    "id": "c4",
    "name": "Sam Okafor",
    "company": "Atlas Bikes",
    "email": "sam@example.com"
  }
];
const DEALS = [
  {
    "id": "d1",
    "contactId": "c1",
    "title": "Website redesign",
    "value": 12000,
    "stage": "proposal",
    "lastContact": "2026-06-10",
    "history": []
  },
  {
    "id": "d2",
    "contactId": "c2",
    "title": "Online ordering",
    "value": 4500,
    "stage": "qualified",
    "lastContact": "2026-05-20",
    "history": []
  },
  {
    "id": "d3",
    "contactId": "c3",
    "title": "Booking system",
    "value": 8000,
    "stage": "lead",
    "lastContact": "2026-06-01",
    "history": []
  },
  {
    "id": "d4",
    "contactId": "c4",
    "title": "Spare-parts shop",
    "value": 6000,
    "stage": "won",
    "lastContact": "2026-05-02",
    "history": []
  },
  {
    "id": "d5",
    "contactId": "c1",
    "title": "Support plan",
    "value": 2400,
    "stage": "lead",
    "lastContact": "2026-04-28",
    "history": []
  },
  {
    "id": "d6",
    "contactId": "c2",
    "title": "Loyalty app",
    "value": 3000,
    "stage": "lost",
    "lastContact": "2026-03-15",
    "history": []
  }
];
const STAGES = ["lead", "qualified", "proposal", "won", "lost"];
const PROBABILITY = { lead: 0.1, qualified: 0.3, proposal: 0.6, won: 1, lost: 0 };
const MOVES = { lead: ["qualified", "lost"], qualified: ["proposal", "lost"], proposal: ["won", "lost", "qualified"], won: [], lost: [] };
// Whole days from one ISO date to another (UTC).
const daysBetween = (fromIso, toIso) => Math.round((Date.parse(toIso + "T00:00:00Z") - Date.parse(fromIso + "T00:00:00Z")) / 86400000);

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

// Checks a new contact against the existing ones.
function validateContact(data, existing) {
  const errors = [];
  const email = String(data.email || "").trim().toLowerCase();
  if (!String(data.name || "").trim()) errors.push("Name is required.");
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) errors.push("Enter a valid email like name@example.com.");
  else if (existing.some((c) => c.email.toLowerCase() === email)) errors.push("That email is already a contact.");
  return errors;
}

// Is this pipeline move allowed?
function canMove(from, to) {
  return (MOVES[from] || []).includes(to);
}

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

// What is the pipeline worth?
function forecast(deals) {
  const open = deals.filter((d) => d.stage !== "won" && d.stage !== "lost");
  return {
    open: open.reduce((s, d) => s + d.value, 0),
    weighted: Math.round(open.reduce((s, d) => s + d.value * PROBABILITY[d.stage], 0)),
    won: deals.filter((d) => d.stage === "won").reduce((s, d) => s + d.value, 0),
  };
}

// Deals that need a call.
function followUps(deals, todayIso, days = 14) {
  return deals
    .filter((d) => d.stage !== "won" && d.stage !== "lost")
    .map((d) => ({ id: d.id, title: d.title, daysSince: daysBetween(d.lastContact, todayIso) }))
    .filter((d) => d.daysSince >= days)
    .sort((a, b) => b.daysSince - a.daysSince);
}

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

if (typeof module !== "undefined" && module.exports) {
  module.exports = { CONTACTS, DEALS, STAGES, PROBABILITY, MOVES, daysBetween, createRepository, validateContact, canMove, createCrm, forecast, followUps, searchDeals };
}
