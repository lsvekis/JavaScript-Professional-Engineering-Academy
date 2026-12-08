const cart = { items: [{ id: 4, qty: 2 }, { id: 2, qty: 1 }] };
const payload = JSON.stringify(cart);
const res = await fetch("https://api.example.com/orders", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify(payload)
});
const data = await res.json();
console.log(res.status, data.id ?? data.error);
