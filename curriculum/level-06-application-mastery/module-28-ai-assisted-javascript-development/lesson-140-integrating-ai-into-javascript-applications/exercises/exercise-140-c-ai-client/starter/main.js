// createAiClient({ key, fallback }) returns { classify(text), stats() }.
//   classify(text):
//     - text must be a non-empty string of at most 500 characters, else resolve "invalid-input" without calling the API
//     - identical texts are answered from a cache (no second request)
//     - POST https://api.example.com/ai/chat with Bearer <key> and { prompt: "classify: " + text }
//     - if the response is not ok (401, 429, ...) or the reply is not positive/negative/neutral, resolve fallback
//   stats() returns { requests, cacheHits, fallbacks }.
(async () => {
  const client = createAiClient({ key: "demo-ai-key", fallback: "needs-review" });
  console.log(await client.classify("Love the new timetable"));
  console.log(await client.classify("Love the new timetable"));
  console.log(await client.classify(""));
  console.log(await client.classify("The door code is broken"));
  const wrongKey = createAiClient({ key: "oops", fallback: "needs-review" });
  console.log(await wrongKey.classify("Hello"));
  console.log(client.stats(), wrongKey.stats());
})().catch((e) => console.log(e.message));
