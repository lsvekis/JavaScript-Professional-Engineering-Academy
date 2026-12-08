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
  // TODO (stage 1): keep structuredClone copies in a Map; all/get return copies; add assigns prefix + next number (after the highest existing); update merges a patch and throws 'No record <id>.' for unknown ids; remove returns true/false
  return { all: () => [], get: () => undefined, add: () => null, update: () => null, remove: () => false };
}

// Checks a new contact against the existing ones.
function validateContact(data, existing) {
  // TODO (stage 1): messages: 'Name is required.', 'Enter a valid email like name@example.com.', 'That email is already a contact.' (case-insensitive)
  return [];
}

// Is this pipeline move allowed?
function canMove(from, to) {
  // TODO (stage 2): true when MOVES[from] includes to
  return false;
}

// The CRM service: owns the pipeline rules. Repositories and the clock are injected.
function createCrm({ contacts, deals, clock }) {
  // TODO (stage 2): addDeal (contact must exist: 'Choose a contact.'; title: 'Give the deal a title.'; value > 0: 'Value must be more than 0.') starts at lead with lastContact = clock(); moveDeal checks canMove ('Cannot move a deal from x to y.'), adds { from, to, on } to history and sets lastContact; logActivity sets lastContact; pipeline() groups deals by stage with their contact
  return { addDeal: () => null, moveDeal: () => null, logActivity: () => null, pipeline: () => Object.fromEntries(STAGES.map((s) => [s, []])) };
}

// What is the pipeline worth?
function forecast(deals) {
  // TODO (stage 3): { open: value of lead/qualified/proposal deals, weighted: Σ value × PROBABILITY (rounded), won }
  return { open: 0, weighted: 0, won: 0 };
}

// Deals that need a call.
function followUps(deals, todayIso, days = 14) {
  // TODO (stage 3): open deals with daysBetween(lastContact, today) >= days, as { id, title, daysSince }, most days first
  return [];
}

// Search deals by deal title, contact name or company.
function searchDeals(deals, contacts, query) {
  // TODO (stage 3): ids of deals whose title, contact name or company contains the query (case-insensitive); every id for an empty query
  return deals.map((d) => d.id);
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { CONTACTS, DEALS, STAGES, PROBABILITY, MOVES, daysBetween, createRepository, validateContact, canMove, createCrm, forecast, followUps, searchDeals };
}
