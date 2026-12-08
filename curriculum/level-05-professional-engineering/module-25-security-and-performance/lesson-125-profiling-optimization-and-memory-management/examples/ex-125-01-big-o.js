function dupesNested(items) {
  let ops = 0; const found = new Set();
  for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++) { ops++; if (items[i] === items[j]) found.add(items[i]); }
  return { found: found.size, ops };
}
function dupesSet(items) {
  let ops = 0; const seen = new Set(), found = new Set();
  for (const x of items) { ops++; if (seen.has(x)) found.add(x); else seen.add(x); }
  return { found: found.size, ops };
}
for (const n of [100, 1000, 1400]) {
  const items = Array.from({ length: n }, (_, i) => i % (n / 2));
  const a = dupesNested(items), b = dupesSet(items);
  console.log(String(n).padStart(4), "items: nested", String(a.ops).padStart(7), "ops | Set", String(b.ops).padStart(4), "ops | same result:", a.found === b.found);
}
