const res = await fetch("https://api.example.com/todos", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ title: "Buy stamps" })
});
console.log(res.status, (await res.json()).error ?? "created");
