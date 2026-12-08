function createAiClient({ key, fallback }) {
  const cache = new Map();
  const counts = { requests: 0, cacheHits: 0, fallbacks: 0 };
  const LABELS = ["positive", "negative", "neutral"];
  return {
    async classify(text) {
      if (typeof text !== "string" || !text.trim() || text.length > 500) return "invalid-input";
      if (cache.has(text)) { counts.cacheHits++; return cache.get(text); }
      counts.requests++;
      try {
        const res = await fetch("https://api.example.com/ai/chat", {
          method: "POST",
          headers: { "Content-Type": "application/json", Authorization: "Bearer " + key },
          body: JSON.stringify({ prompt: "classify: " + text })
        });
        if (!res.ok) throw new Error("HTTP " + res.status);
        const { reply } = await res.json();
        if (!LABELS.includes(reply)) throw new Error("bad label");
        cache.set(text, reply);
        return reply;
      } catch {
        counts.fallbacks++;
        return fallback;
      }
    },
    stats: () => ({ ...counts })
  };
}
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
