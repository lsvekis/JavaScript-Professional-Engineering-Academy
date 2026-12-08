async function runPipeline(steps) {
  const ran = [];
  for (const step of steps) {
    ran.push(step.name);
    let passed;
    try { passed = await step.run(); } catch { passed = false; }
    if (!passed) return { ok: false, ran, failed: step.name };
  }
  return { ok: true, ran, failed: null };
}
const steps = [
  { name: "install", run: async () => true },
  { name: "lint", run: async () => true },
  { name: "test", run: async () => { throw new Error("2 tests failed"); } },
  { name: "build", run: async () => true }
];
runPipeline(steps).then((r) => console.log(JSON.stringify(r)));
