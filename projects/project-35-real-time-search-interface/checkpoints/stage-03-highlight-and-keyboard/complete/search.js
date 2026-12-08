// search.js · search. Matching and ranking, a debounce helper, an asynchronous search service that can be cancelled, and highlighting.

// Fictional catalogue.
const CATALOG = [
  { id: 1, title: "JavaScript Patterns in Practice", author: "Rina Solano" },
  { id: 2, title: "Async Adventures", author: "Tomas Berg" },
  { id: 3, title: "The Java Coffee Guide", author: "Mei Ota" },
  { id: 4, title: "Practical Testing", author: "Rina Solano" },
  { id: 5, title: "Event Loops Explained", author: "Dev Kumar" },
  { id: 6, title: "Patterns for the Web", author: "Ana Lima" },
  { id: 7, title: "Learning Canvas", author: "Tomas Berg" },
  { id: 8, title: "Script and Story", author: "Ola Jansen" },
];
// Lower case, trimmed, single spaces.
const normalize = (text) => text.toLowerCase().trim().replace(/\s+/g, " ");

// Matching items, best first.
function searchCatalog(query, catalog) {
  const q = normalize(query);
  if (q === "") return [];
  const words = q.split(" ");
  const rank = (item) => (normalize(item.title).startsWith(q) ? 0 : normalize(item.title).includes(q) ? 1 : 2);
  return catalog
    .filter((item) => words.every((w) => normalize(item.title + " " + item.author).includes(w)))
    .sort((a, b) => rank(a) - rank(b) || a.title.localeCompare(b.title));
}

// Calls fn only after the calls stop for ms milliseconds.
function debounce(fn, ms) {
  let timer = null;
  const debounced = (...args) => {
    clearTimeout(timer);
    timer = setTimeout(() => fn(...args), ms);
  };
  debounced.cancel = () => clearTimeout(timer);
  return debounced;
}

// A pretend remote search: answers after delayMs and can be cancelled.
function createSearchService(catalog, delayMs) {
  return async (query, signal) => {
    await new Promise((resolve, reject) => {
      const abort = () => reject(new DOMException("Search cancelled", "AbortError"));
      if (signal && signal.aborted) return abort();
      const timer = setTimeout(resolve, delayMs);
      if (signal) signal.addEventListener("abort", () => { clearTimeout(timer); abort(); }, { once: true });
    });
    return searchCatalog(query, catalog);
  };
}

// Splits text into parts, marking the ones that match a query word.
function highlightParts(text, query) {
  const words = normalize(query).split(" ").filter(Boolean).map((w) => w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
  if (words.length === 0) return [{ text, mark: false }];
  const re = new RegExp("(" + words.join("|") + ")", "i");
  return text.split(re).filter((part) => part !== "").map((part) => ({ text: part, mark: re.test(part) }));
}

// The next active index for a key press.
function moveSelection(index, key, count) {
  if (count === 0) return -1;
  if (key === "ArrowDown") return (index + 1) % count;
  if (key === "ArrowUp") return index <= 0 ? count - 1 : index - 1;
  if (key === "Home") return 0;
  if (key === "End") return count - 1;
  return index;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { CATALOG, normalize, searchCatalog, debounce, createSearchService, highlightParts, moveSelection };
}
