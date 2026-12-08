const { assert, fn } = academy;
async function withRetry(task, attempts = 3) {
  let lastError;
  for (let i = 0; i < attempts; i++) {
    try { return await task(); } catch (e) { lastError = e; }
  }
  throw lastError;
}
const t = academy.tests();
t.test("retries until success", async () => {
  let n = 0;
  const task = fn(async () => { n++; if (n < 3) throw new Error("busy"); return "ok"; });
  assert.equal(await withRetry(task), "ok");
  assert.equal(task.callCount, 3);
});
t.test("gives up after 3 attempts", async () => {
  const task = fn().mockRejectedValue(new Error("down"));
  await assert.rejects(withRetry(task), /down/);
  assert.equal(task.callCount, 3);
});
t.run();
