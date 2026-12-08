(async () => {
  const res = await fetch("https://api.example.com/ai/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json", Authorization: "Bearer demo-ai-key" },
    body: JSON.stringify({ prompt: "classify: The new booking page is fast and I love it" })
  });
  const data = await res.json();
  console.log(res.status, data.model);
  console.log("reply:", data.reply);
  console.log("tokens:", data.usage.promptTokens, "in,", data.usage.completionTokens, "out");
})();
