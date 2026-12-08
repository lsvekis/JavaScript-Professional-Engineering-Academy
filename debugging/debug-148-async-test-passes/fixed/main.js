const loadProfile = async () => ({ name: "Sam" });
const results = [];
async function test(name, fn) { try { await fn(); results.push("✓ " + name); } catch (e) { results.push("✗ " + name + ": " + e.message); } }
test("loads profile", async () => { const p = await loadProfile(); if (p.name !== "Ada") throw new Error("got " + p.name); })
  .then(() => console.log(results.join("\n")));
