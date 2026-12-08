function createInventory() {
  const items = new Map(), log = [];
  return {
    addItem(sku, name, qty) {
      if (!/^[A-Z]{3}-\d{3}$/.test(sku)) return "Invalid SKU " + sku;
      if (items.has(sku)) return "Duplicate SKU " + sku;
      if (!Number.isInteger(qty) || qty < 0) return "Invalid quantity";
      items.set(sku, { sku, name, qty });
      log.push({ sku, delta: qty, reason: "initial" });
      return "Added " + sku;
    },
    adjust(sku, delta, reason) {
      const item = items.get(sku);
      if (!item) return "Unknown SKU " + sku;
      if (!reason) return "Reason required";
      if (item.qty + delta < 0) return "Not enough stock (" + item.qty + ")";
      item.qty += delta;
      log.push({ sku, delta, reason });
      return sku + " now " + item.qty;
    },
    history: (sku) => log.filter((e) => e.sku === sku).map((e) => (e.delta > 0 ? "+" : "") + e.delta + " " + e.reason),
    summary() {
      const all = [...items.values()];
      const low = all.filter((i) => i.qty < 5).map((i) => i.sku);
      return all.length + " items, " + all.reduce((s, i) => s + i.qty, 0) + " units, low stock: " + (low.length ? low.join(", ") : "none");
    }
  };
}
const inv = createInventory();
console.log(inv.addItem("MAT-001", "Yoga mat", 12), inv.addItem("mat-2", "Mat", 1), inv.addItem("BLK-002", "Block", 3), inv.addItem("MAT-001", "Mat", 1));
console.log(inv.adjust("MAT-001", -9, "sold"), inv.adjust("BLK-002", -5, "sold"), inv.adjust("BLK-002", 10, ""), inv.adjust("BLK-002", 4, "delivery"));
console.log(inv.summary());
console.log(inv.history("MAT-001"));
