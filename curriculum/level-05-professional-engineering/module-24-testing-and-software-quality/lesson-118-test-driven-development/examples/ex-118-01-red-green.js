const { assert } = academy;
async function cycle(label, fizz) {
  const t = academy.tests({ quiet: true });
  t.test("3 gives Fizz", () => assert.equal(fizz(3), "Fizz"));
  t.test("4 gives 4", () => assert.equal(fizz(4), "4"));
  const r = await t.run();
  console.log(label.padEnd(6), r.passed + " passed, " + r.failed + " failed", r.results.filter((x) => !x.pass).map((x) => x.name).join(""));
}
(async () => {
  await cycle("red", (n) => String(n));
  await cycle("green", (n) => (n % 3 === 0 ? "Fizz" : String(n)));
})();
