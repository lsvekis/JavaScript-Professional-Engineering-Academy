// createInventory() returns { addItem(sku, name, qty), adjust(sku, delta, reason), summary(), history(sku) }
//   addItem: sku must match /^[A-Z]{3}-\d{3}$/ else "Invalid SKU <sku>"; duplicate sku -> "Duplicate SKU <sku>";
//            qty must be a whole number >= 0 else "Invalid quantity"; on success "Added <sku>"
//   adjust: unknown sku -> "Unknown SKU <sku>"; reason required -> "Reason required";
//           result below 0 -> "Not enough stock (<current>)"; on success "<sku> now <qty>"
//   history(sku): array of "<delta with sign> <reason>" for that sku (adds count as "+<qty> initial")
//   summary(): "<n> items, <total units> units, low stock: <skus with qty < 5 joined ', ' or 'none'>"
const inv = createInventory();
console.log(inv.addItem("MAT-001", "Yoga mat", 12), inv.addItem("mat-2", "Mat", 1), inv.addItem("BLK-002", "Block", 3), inv.addItem("MAT-001", "Mat", 1));
console.log(inv.adjust("MAT-001", -9, "sold"), inv.adjust("BLK-002", -5, "sold"), inv.adjust("BLK-002", 10, ""), inv.adjust("BLK-002", 4, "delivery"));
console.log(inv.summary());
console.log(inv.history("MAT-001"));
