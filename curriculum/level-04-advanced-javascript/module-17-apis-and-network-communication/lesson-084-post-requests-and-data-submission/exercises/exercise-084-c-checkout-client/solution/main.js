async function placeOrder(cart) {
  const res = await fetch("https://api.example.com/orders", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ items: cart })
  });
  const data = await res.json();
  if (res.status === 201) return "Order " + data.id + ": $" + data.total.toFixed(2);
  if (res.status === 422) return "Problem: " + data.error;
  return "Failed: " + res.status;
}
console.log(await placeOrder([{ id: 6, qty: 2 }]));
console.log(await placeOrder([]));
console.log(await placeOrder([{ id: 1, qty: 0 }]));
