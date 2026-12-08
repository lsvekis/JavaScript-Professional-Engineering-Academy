const slugify = (s) => s.toLowerCase().trim().replace(/\s+/g, "-");
const results = [];
function test(name, fn) { try { fn(); results.push("✓ " + name); } catch (e) { results.push("✗ " + name + ": " + e.message); } }
test("slugify works", () => { const got = slugify("Hello World"); if (got !== "hello-world") throw new Error("got " + got); });
console.log(results.join("\n"));
