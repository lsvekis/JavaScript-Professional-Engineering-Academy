async function call(i) {
  const res = await fetch("https://api.example.com/ai/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json", Authorization: "Bearer demo-ai-key" },
    body: JSON.stringify({ prompt: "classify: message " + i })
  });
  return { status: res.status, retryAfter: res.headers.get("Retry-After") };
}
(async () => {
  const results = [];
  for (let i = 1; i <= 6; i++) results.push(await call(i));
  console.log(results.map((r) => r.status).join(" "));
  const limited = results.find((r) => r.status === 429);
  console.log("retry after", limited.retryAfter, "second(s); queue the request or show a message");
})();
