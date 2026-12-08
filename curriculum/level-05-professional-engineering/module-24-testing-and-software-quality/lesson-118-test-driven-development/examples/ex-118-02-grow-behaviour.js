const { assert } = academy;
const t = academy.tests();
function parseDuration(text) {
  const units = { h: 3600, m: 60, s: 1 };
  const parts = String(text).trim().match(/^(\d+h)?\s*(\d+m)?\s*(\d+s)?$/);
  if (!parts || !text.trim()) throw new Error("Invalid duration: " + text);
  return parts.slice(1).filter(Boolean).reduce((sum, p) => sum + parseInt(p) * units[p.slice(-1)], 0);
}
t.test("seconds", () => assert.equal(parseDuration("45s"), 45));                 // cycle 1
t.test("minutes", () => assert.equal(parseDuration("2m"), 120));                 // cycle 2
t.test("combined", () => assert.equal(parseDuration("1h 30m"), 5400));           // cycle 3
t.test("all units", () => assert.equal(parseDuration("1h2m3s"), 3723));          // cycle 4
t.test("rejects junk", () => assert.throws(() => parseDuration("soon"), /Invalid/)); // cycle 5
t.test("rejects empty", () => assert.throws(() => parseDuration(" "), /Invalid/));   // cycle 6
t.run();
