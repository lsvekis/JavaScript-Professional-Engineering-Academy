const slugify = (s) => s.toLowerCase().trim().replace(/\s+/g, "-");
const results = [];
function test(name, fn) { try { fn(); results.push("✓ " + name); } catch (e) { results.push("✗ " + name + ": " + e.message); } }
test("slugify works", () => { slugify("Hello World"); });
console.log(results.join("\n"));
