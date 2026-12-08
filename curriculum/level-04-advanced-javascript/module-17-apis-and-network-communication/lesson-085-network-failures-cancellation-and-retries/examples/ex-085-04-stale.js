let current = null;
const shown = [];
async function search(term, delay) {
  current?.abort();
  const controller = new AbortController();
  current = controller;
  try {
    const res = await fetch("https://api.example.com/products?q=" + encodeURIComponent(term) + "&delay=" + delay, { signal: controller.signal });
    const items = await res.json();
    shown.push(term + ": " + items.map((p) => p.name).join(", "));
  } catch (e) {
    if (e.name !== "AbortError") throw e;
    shown.push(term + ": cancelled");
  }
}
await Promise.all([search("p", 60), search("pe", 40), search("pen", 10)]);
console.log(shown.join(" | "));
