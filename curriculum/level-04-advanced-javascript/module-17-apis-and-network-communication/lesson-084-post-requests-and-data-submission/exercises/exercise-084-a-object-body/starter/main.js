const res = await fetch("https://api.example.com/todos", {
  method: "POST",
  body: { title: "Buy stamps" }
});
console.log(res.status, (await res.json()).error ?? "created");
