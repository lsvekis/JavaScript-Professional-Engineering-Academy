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
