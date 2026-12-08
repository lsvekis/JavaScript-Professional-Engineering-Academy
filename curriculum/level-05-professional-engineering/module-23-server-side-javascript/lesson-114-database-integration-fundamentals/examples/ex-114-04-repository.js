function createProductRepo(db) {
  const toProduct = (row) => row && { id: row.id, name: row.name, price: row.price_cents / 100, inStock: row.stock > 0 };
  return {
    async init() { await db.exec("CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY, name TEXT NOT NULL, price_cents INTEGER NOT NULL, stock INTEGER DEFAULT 0)"); },
    async create({ name, price, stock = 0 }) { const r = await db.run("INSERT INTO products (name, price_cents, stock) VALUES (?, ?, ?)", [name, Math.round(price * 100), stock]); return this.findById(r.lastID); },
    async findById(id) { return toProduct(await db.get("SELECT * FROM products WHERE id = ?", [id])); },
    async search(text) { return (await db.all("SELECT * FROM products WHERE name LIKE ? ORDER BY name", ["%" + text + "%"])).map(toProduct); }
  };
}
const repo = createProductRepo(academy.db());
(async () => {
  await repo.init();
  console.log(await repo.create({ name: "Desk lamp", price: 34.5, stock: 3 }));
  await repo.create({ name: "Floor lamp", price: 89.99 });
  await repo.create({ name: "Notebook", price: 4.25, stock: 10 });
  console.log((await repo.search("lamp")).map((p) => p.name + (p.inStock ? "" : " (sold out)")));
  console.log(await repo.findById(99));
})();
