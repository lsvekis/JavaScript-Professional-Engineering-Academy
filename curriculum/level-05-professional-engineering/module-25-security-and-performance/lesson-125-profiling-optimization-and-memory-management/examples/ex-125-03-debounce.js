function debounce(fn, ms) {
  let id;
  return (...args) => { clearTimeout(id); id = setTimeout(() => fn(...args), ms); };
}
let searches = 0;
const search = debounce((q) => { searches++; console.log("search for", JSON.stringify(q)); }, 50);
const typed = ["l", "la", "lam", "lamp"];
typed.forEach((q, i) => setTimeout(() => search(q), i * 10));
setTimeout(() => search("lamps"), 100);
setTimeout(() => console.log("keystrokes:", typed.length + 1, "| searches:", searches), 200);
