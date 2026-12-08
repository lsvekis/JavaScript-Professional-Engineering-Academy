// checkBudgets(chunks, budgets) where chunks = [{ name, bytes, gzipBytes }] and
// budgets = { "<name or *>": maxGzipKB } ("*" applies to chunks without their own budget; no "*" means unlimited).
// Returns { ok, lines } where lines (one per chunk, sorted by gzipBytes descending) look like
//   "<name> <gzip KB with 1 decimal> KB / <budget> KB ok"   or "... over by <KB over, 1 decimal> KB"
//   or "<name> <gzip KB> KB (no budget)". 1 KB = 1024 bytes. ok is false when any chunk is over.
const chunks = [
  { name: "main", bytes: 410000, gzipBytes: 128000 },
  { name: "vendor", bytes: 900000, gzipBytes: 240000 },
  { name: "admin", bytes: 120000, gzipBytes: 30000 }
];
const result = checkBudgets(chunks, { main: 150, vendor: 200, "*": 50 });
console.log(result.ok);
console.log(result.lines.join("\n"));
