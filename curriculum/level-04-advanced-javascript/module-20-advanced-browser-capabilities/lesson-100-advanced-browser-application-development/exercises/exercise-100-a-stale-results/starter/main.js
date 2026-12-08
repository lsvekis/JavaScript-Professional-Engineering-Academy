const status = document.querySelector("#status");
async function search(term, delay) {
  const res = await fetch("https://api.example.com/products?q=" + term + "&delay=" + delay);
  const list = await res.json();
  status.textContent = term + ": " + list.map((p) => p.name).join(", ");
}
// The user types "pen" (slow response) and then "lamp" (fast response).
await Promise.all([search("pen", 120), search("lamp", 20)]);
console.log(status.textContent);
