async function ask(prompt) {
  const res = await fetch("https://api.example.com/ai/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json", Authorization: "Bearer demo-ai-key" },
    body: JSON.stringify({ prompt })
  });
  if (!res.ok) throw new Error("AI request failed: " + res.status);
  return (await res.json()).reply;
}
const LABELS = ["positive", "negative", "neutral"];
async function labelFeedback(text) {
  const reply = (await ask("classify: " + text)).trim().toLowerCase();
  return LABELS.includes(reply) ? reply : "needs-review";
}
async function labelBadly(text) { return ask("tags: " + text); }     // wrong prompt: output is not a label
(async () => {
  console.log(await labelFeedback("Great teacher, thanks!"));
  console.log(await labelFeedback("The booking page is broken"));
  const raw = await labelBadly("Great teacher, thanks!");
  console.log(JSON.stringify(raw), "->", LABELS.includes(raw) ? raw : "needs-review");
})().catch((e) => console.log(e.message));
