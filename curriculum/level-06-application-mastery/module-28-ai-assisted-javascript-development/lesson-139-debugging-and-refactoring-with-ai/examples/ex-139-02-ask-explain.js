async function ask(prompt) {
  const res = await fetch("https://api.example.com/ai/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json", Authorization: "Bearer demo-ai-key" },
    body: JSON.stringify({ prompt })
  });
  if (!res.ok) throw new Error("AI request failed: " + res.status);
  return (await res.json()).reply;
}
const evidence = {
  error: "TypeError: Cannot read properties of undefined (reading 'name')",
  code: "users.map((u) => u.profile.name)",
  input: "[{ id: 1, profile: { name: 'Ada' } }, { id: 2 }]",
  tried: "checked users is an array"
};
const prompt = "summarize: " + evidence.error + ". Code: " + evidence.code + ". Input: " + evidence.input + ". Tried: " + evidence.tried + ".";
(async () => {
  console.log("prompt words:", prompt.split(/\s+/).length);
  console.log("reply:", await ask(prompt));
})().catch((e) => console.log(e.message));
