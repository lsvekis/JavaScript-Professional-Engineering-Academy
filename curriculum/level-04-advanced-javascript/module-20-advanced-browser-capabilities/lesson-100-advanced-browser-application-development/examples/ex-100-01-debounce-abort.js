const input = document.querySelector("#q");
const status = document.querySelector("#status");
const results = document.querySelector("#results");
let timer, controller, requests = 0;
function debounce(fn, ms) {
  return (...args) => { clearTimeout(timer); timer = setTimeout(() => fn(...args), ms); };
}
async function search(term) {
  controller?.abort();
  controller = new AbortController();
  status.textContent = "Searching…";
  requests++;
  try {
    const res = await fetch("https://api.example.com/products?q=" + encodeURIComponent(term), { signal: controller.signal });
    const list = await res.json();
    results.replaceChildren(...list.map((p) => Object.assign(document.createElement("li"), { textContent: p.name })));
    status.textContent = list.length ? list.length + " results for " + term : "No results for " + term;
  } catch (e) {
    if (e.name !== "AbortError") status.textContent = "Search failed";
  }
}
input.addEventListener("input", debounce(() => search(input.value.trim()), 100));
for (const text of ["l", "la", "lam", "lamp"]) { input.value = text; input.dispatchEvent(new Event("input")); }
await new Promise((r) => setTimeout(r, 300));
console.log("requests sent:", requests);
console.log(status.textContent, "|", [...results.children].map((li) => li.textContent).join(", "));
