const status = document.querySelector("#status");
let controller;
async function search(term, delay) {
  controller?.abort();
  controller = new AbortController();
  try {
    const res = await fetch("https://api.example.com/products?q=" + term + "&delay=" + delay, { signal: controller.signal });
    const list = await res.json();
    status.textContent = term + ": " + list.map((p) => p.name).join(", ");
  } catch (e) {
    if (e.name !== "AbortError") throw e;
  }
}
await Promise.all([search("pen", 120), search("lamp", 20)]);
console.log(status.textContent);
