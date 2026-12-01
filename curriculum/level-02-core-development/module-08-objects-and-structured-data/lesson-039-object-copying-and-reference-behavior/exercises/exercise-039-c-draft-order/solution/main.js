const saved = { id: 5, lines: [{ sku: "M1", qty: 1 }, { sku: "T2", qty: 2 }] };
const startDraft = (order) => structuredClone(order);
function setQty(draft, sku, qty) {
  const line = draft.lines.find((l) => l.sku === sku);
  if (line) line.qty = qty;
  return draft;
}
const hasChanges = (a, b) => JSON.stringify(a.lines) !== JSON.stringify(b.lines);
const draft = startDraft(saved);
setQty(draft, "M1", 3);
console.log(saved.lines[0].qty, draft.lines[0].qty, hasChanges(saved, draft));
