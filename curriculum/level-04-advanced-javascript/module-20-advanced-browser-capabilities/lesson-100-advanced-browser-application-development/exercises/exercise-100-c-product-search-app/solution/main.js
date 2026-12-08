const input = document.querySelector("#q");
const statusEl = document.querySelector("#status");
const resultsEl = document.querySelector("#results");
let requests = 0, controller, timer;
const showStatus = (text) => { statusEl.textContent = text; };
const showResults = (list) => resultsEl.replaceChildren(...list.map((p) => Object.assign(document.createElement("li"), { textContent: p.name + " - $" + p.price.toFixed(2) })));
async function runSearch(term) {
  controller?.abort();
  if (term.length < 2) { showResults([]); return showStatus("Type at least 2 letters"); }
  controller = new AbortController();
  showStatus("Searching…");
  requests++;
  try {
    const res = await fetch("https://api.example.com/products?q=" + encodeURIComponent(term), { signal: controller.signal });
    if (!res.ok) throw new Error("HTTP " + res.status);
    const list = await res.json();
    showResults(list);
    showStatus(list.length ? list.length + " result(s)" : "No products match " + term);
  } catch (e) {
    if (e.name === "AbortError") return;
    showResults([]);
    showStatus("Search is unavailable");
  }
}
input.addEventListener("input", () => {
  clearTimeout(timer);
  timer = setTimeout(() => runSearch(input.value.trim()), 80);
});
const type = async (text) => { input.value = text; input.dispatchEvent(new Event("input")); await new Promise((r) => setTimeout(r, 200)); };
await type("p");
console.log(document.querySelector("#status").textContent);
await type("pe"); input.value = "pen"; input.dispatchEvent(new Event("input"));
await new Promise((r) => setTimeout(r, 200));
console.log(document.querySelector("#status").textContent, "|", document.querySelector("#results").textContent);
await type("zzz");
console.log(document.querySelector("#status").textContent);
console.log("requests:", requests);
