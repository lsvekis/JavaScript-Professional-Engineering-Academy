function createMemberRepo() {
  const rows = new Map();
  let nextId = 1;
  return {
    create(data) { const m = { id: nextId++, ...data }; rows.set(m.id, m); return { ...m }; },
    findById(id) { const m = rows.get(id); return m ? { ...m } : null; },
    findByEmail(email) { for (const m of rows.values()) if (m.email === email) return { ...m }; return null; },
    count: () => rows.size
  };
}
const members = createMemberRepo();
members.create({ name: "Ada", email: "ada@example.com" });
members.create({ name: "Sam", email: "sam@example.com" });
console.log(members.findByEmail("sam@example.com"));
console.log(members.findById(9));
console.log("count", members.count());
