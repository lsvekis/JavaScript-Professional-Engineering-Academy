// contacts.js · contacts in layers: validation, a small JSON-file database, a repository that knows the queries and a service that holds the rules.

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

// A tiny database stored in one JSON file.
function createJsonDb(fs, file) {
  // TODO (stage 2): read(): JSON.parse the file, or { contacts: [], nextId: 1 } on ENOENT; write(data): pretty JSON + newline; update(change): read, let change() return the new data and a result, write, return the result
  return { read: async () => ({ contacts: [], nextId: 1 }), write: async () => {}, update: async () => null };
}

// The queries the rest of the app needs, in one place.
function createContactRepo(db) {
  // TODO (stage 2): all() sorted by name; findByEmail(email); search(text) on name or email ignoring case; insert(contact) gives it nextId; remove(id) returns the removed contact or null
  return null;
}

// The business rules.
function createContactService(repo) {
  // TODO (stage 3): add(input): validate, refuse an existing email ('A contact with that email already exists.'), insert; returns { ok, contact } or { ok: false, errors }
  return { add: async () => ({ ok: false, errors: ["Not written yet."] }) };
}

// Runs one command against contacts.json.
async function runCli(args, { fs, file = "contacts.json" }) {
  // TODO (stage 3): build db → repo → service; commands add "Name" email [phone], list, find <text>, remove <id>, help; lines look like '#1 Ada Park <ada@example.com> +1 555 0100'
  return { output: ["runCli is not written yet."], code: 1 };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { validateContact, createJsonDb, createContactRepo, createContactService, runCli };
}
