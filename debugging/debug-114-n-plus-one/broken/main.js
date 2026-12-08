const db = academy.db();
let queries = 0;
const all = (sql, p) => { queries++; return db.all(sql, p); };
const get = (sql, p) => { queries++; return db.get(sql, p); };
(async () => {
  await db.exec("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT); CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER)");
  for (const n of ["Ada", "Sam"]) await db.run("INSERT INTO customers (name) VALUES (?)", [n]);
  for (const c of [1, 2, 1]) await db.run("INSERT INTO orders (customer_id) VALUES (?)", [c]);
  const counts = {};
  for (const order of await all("SELECT * FROM orders")) {
    const customer = await get("SELECT name FROM customers WHERE id = ?", [order.customer_id]);
    counts[customer.name] = (counts[customer.name] || 0) + 1;
  }
  console.log(Object.entries(counts).map(([n, c]) => n + ": " + c + " orders").join(", "));
  console.log("queries: " + queries);
})();
