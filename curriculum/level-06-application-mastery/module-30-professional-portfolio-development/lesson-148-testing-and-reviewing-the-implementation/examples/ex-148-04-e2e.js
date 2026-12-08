(async () => {
  const base = "https://api.example.com/todos";
  const steps = [];
  const post = await fetch(base, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ title: "Review the README" }) });
  const created = await post.json();
  steps.push(["create", post.status === 201]);
  const get = await fetch(base + "/" + created.id);
  steps.push(["read back", get.ok && (await get.json()).title === "Review the README"]);
  const patch = await fetch(base + "/" + created.id, { method: "PATCH", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ done: true }) });
  steps.push(["complete", (await patch.json()).done === true]);
  const bad = await fetch(base, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ title: "  " }) });
  steps.push(["reject empty title", bad.status === 422]);
  for (const [name, ok] of steps) console.log(ok ? "✓" : "✗", name);
})();
