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
  return {
    async add(input) {
      const v = validateContact(input);
      if (!v.ok) return v;
      if (await repo.findByEmail(v.value.email)) return { ok: false, errors: ["A contact with that email already exists."] };
      return { ok: true, contact: await repo.insert(v.value) };
    },
  };
}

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

if (typeof module !== "undefined" && module.exports) {
  module.exports = { validateContact, createJsonDb, createContactRepo, createContactService, runCli };
}
