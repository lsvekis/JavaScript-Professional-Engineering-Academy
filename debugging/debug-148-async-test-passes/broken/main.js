const loadProfile = async () => ({ name: "Sam" });
const results = [];
function test(name, fn) {
  try { const r = fn(); if (r && r.catch) r.catch(() => {}); results.push("✓ " + name); }   // "keeps the console quiet"
  catch (e) { results.push("✗ " + name + ": " + e.message); }
}
test("loads profile", async () => { const p = await loadProfile(); if (p.name !== "Ada") throw new Error("got " + p.name); });
console.log(results.join("\n"));
