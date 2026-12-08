async function ask(prompt) {
  const res = await fetch("https://api.example.com/ai/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json", Authorization: "Bearer demo-ai-key" },
    body: JSON.stringify({ prompt })
  });
  if (!res.ok) throw new Error("AI request failed: " + res.status);
  return (await res.json()).reply;
}
(async () => {
  console.log("vague:", await ask("help me with this text about our new studio opening"));
  console.log("precise:", await ask("tags: Our new studio opening includes yoga, pilates and strength classes"));
})().catch((e) => console.log(e.message));
