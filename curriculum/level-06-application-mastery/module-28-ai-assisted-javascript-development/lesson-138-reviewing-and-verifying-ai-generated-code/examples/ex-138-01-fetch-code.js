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
  const code = await ask("code: a function sum(list) that adds all numbers in a list");
  const sum = new Function(code + "\nreturn sum;")();         // only for this sandboxed lesson
  const cases = [[[2, 3, 4], 9], [[], 0], [[5], 5]];
  for (const [input, want] of cases) {
    const got = sum(input);
    console.log(got === want ? "✓" : "✗", "sum(" + JSON.stringify(input) + ") =", got, "expected", want);
  }
})().catch((e) => console.log(e.message));
