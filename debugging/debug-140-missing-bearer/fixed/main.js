(async () => {
  const res = await fetch("https://api.example.com/ai/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json", Authorization: "Bearer demo-ai-key" },
    body: JSON.stringify({ prompt: "classify: Great class, thanks" })
  });
  const data = await res.json();
  console.log("status " + res.status);
  console.log("label: " + data.reply);
})();
