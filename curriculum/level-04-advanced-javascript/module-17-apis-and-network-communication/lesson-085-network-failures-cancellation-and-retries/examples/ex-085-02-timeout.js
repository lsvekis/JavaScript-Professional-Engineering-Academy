async function fetchWithTimeout(url, ms) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(new Error("Timed out after " + ms + " ms")), ms);
  try {
    return await fetch(url, { signal: controller.signal });
  } finally {
    clearTimeout(timer);
  }
}
const fast = await fetchWithTimeout("https://api.example.com/slow?ms=20", 100);
console.log("fast:", fast.status);
try {
  await fetchWithTimeout("https://api.example.com/slow?ms=500", 50);
} catch (e) {
  console.log("slow:", e.message);
}
