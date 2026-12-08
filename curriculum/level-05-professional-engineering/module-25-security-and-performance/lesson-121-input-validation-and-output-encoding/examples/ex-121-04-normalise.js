const taken = new Set(["admin", "ada@example.com", "café"]);
const naive = (s) => taken.has(s);
const careful = (s) => taken.has(s.normalize("NFC").trim().toLowerCase());
const attempts = ["Admin", " ada@example.com", "cafe\u0301", "ADA@EXAMPLE.COM"];
for (const a of attempts) console.log(JSON.stringify(a).padEnd(22), "naive taken:", naive(a), "| careful taken:", careful(a));
