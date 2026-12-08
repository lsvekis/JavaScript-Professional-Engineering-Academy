const { assert } = academy;
async function summarise(fs) {
  const lines = (await fs.readFile("sales.csv", "utf8")).trim().split("\n").slice(1);
  const byRegion = {};
  for (const line of lines) { const [region, amount] = line.split(","); byRegion[region] = (byRegion[region] || 0) + Number(amount); }
  await fs.mkdir("out", { recursive: true });
  await fs.writeFile("out/summary.json", JSON.stringify(byRegion));
  return Object.keys(byRegion).length;
}
const t = academy.tests();
t.test("writes totals per region", async () => {
  const fs = academy.fs({ "sales.csv": "region,amount\nnorth,10\nsouth,5\nnorth,2.5\n" });
  assert.equal(await summarise(fs), 2);
  assert.deepEqual(JSON.parse(await fs.readFile("out/summary.json", "utf8")), { north: 12.5, south: 5 });
});
t.test("fails clearly when the input is missing", async () => {
  await assert.rejects(summarise(academy.fs({})), { code: "ENOENT" });
});
t.run();
