const items = Array.from({ length: 23 }, (_, i) => "Item " + (i + 1));
const state = { q: "", page: 3, size: 10 };
const visible = (s) => {
  const found = items.filter((x) => x.includes(s.q));
  const pages = Math.max(1, Math.ceil(found.length / s.size));
  const page = Math.min(s.page, pages);
  return { found: found.length, pages, page, shown: found.slice((page - 1) * s.size, page * s.size) };
};
console.log(JSON.stringify(visible(state)).length > 0, visible(state).shown.length);
const setQuery = (q) => { state.q = q; state.page = 1; };
setQuery("2");
const v = visible(state);
console.log(v.found, v.pages, v.page, v.shown.slice(0, 3).join(", "));
