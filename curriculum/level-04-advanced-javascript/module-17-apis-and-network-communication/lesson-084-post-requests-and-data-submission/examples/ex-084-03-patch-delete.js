const base = "https://api.example.com/todos/";
const json = { "Content-Type": "application/json" };
let res = await fetch(base + 2, { method: "PATCH", headers: json, body: JSON.stringify({ done: true }) });
const updated = await res.json();
console.log(res.status, updated.title, "done:", updated.done);
res = await fetch(base + 3, { method: "DELETE" });
console.log(res.status, "body:", JSON.stringify(await res.text()));
res = await fetch(base + 3);
console.log("after delete:", res.status);
