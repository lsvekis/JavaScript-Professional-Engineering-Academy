async function createOrder(items) {
  const res = await fetch("https://api.example.com/orders", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ items })
  });
  const data = await res.json();
  if (!res.ok) throw new Error(data.error);
  return { id: data.id, total: data.total, location: res.headers.get("Location") };
}
console.log(await createOrder([{ id: 1, qty: 1 }, { id: 2, qty: 2 }]));
