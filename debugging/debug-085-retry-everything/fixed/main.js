let attempts = 0;
async function get(path, retries = 3) {
  for (let i = 0; i <= retries; i++) {
    attempts++;
    const res = await fetch("https://api.example.com" + path);
    if (res.ok) return res.json();
    const temporary = res.status === 503 || res.status === 429 || res.status >= 500;
    if (!temporary) throw new Error("HTTP " + res.status);
  }
  throw new Error("Gave up");
}
try {
  await get("/products/404");
} catch (e) {
  console.log("attempts: " + attempts + ", error: " + e.message);
}
