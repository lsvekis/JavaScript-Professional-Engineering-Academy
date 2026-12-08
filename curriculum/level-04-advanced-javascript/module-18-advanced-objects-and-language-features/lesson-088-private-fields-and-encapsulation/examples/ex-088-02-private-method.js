class Inventory {
  #stock = new Map();
  #check(name, qty) {
    if (!name) throw new TypeError("A name is required");
    if (!Number.isInteger(qty) || qty < 1) throw new RangeError("Quantity must be a whole number of at least 1");
  }
  add(name, qty) { this.#check(name, qty); this.#stock.set(name, (this.#stock.get(name) ?? 0) + qty); }
  remove(name, qty) {
    this.#check(name, qty);
    const have = this.#stock.get(name) ?? 0;
    if (qty > have) throw new RangeError("Only " + have + " " + name + " left");
    this.#stock.set(name, have - qty);
  }
  count(name) { return this.#stock.get(name) ?? 0; }
}
const inv = new Inventory();
inv.add("mug", 5);
inv.remove("mug", 2);
console.log(inv.count("mug"));
for (const bad of [["", 1], ["mug", 1.5], ["mug", 9]]) {
  try { inv.remove(...bad); } catch (e) { console.log(e.name + ": " + e.message); }
}
