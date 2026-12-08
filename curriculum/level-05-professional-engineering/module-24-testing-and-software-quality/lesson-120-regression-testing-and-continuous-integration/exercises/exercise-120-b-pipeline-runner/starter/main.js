// runPipeline(steps) where steps is [{ name, run }] and run() resolves to true (pass) or false (fail), or rejects.
// Run steps in order; stop at the first failure (false or rejection).
// Resolve to { ok, ran: [names that ran], failed: name or null }
const steps = [
  { name: "install", run: async () => true },
  { name: "lint", run: async () => true },
  { name: "test", run: async () => { throw new Error("2 tests failed"); } },
  { name: "build", run: async () => true }
];
runPipeline(steps).then((r) => console.log(JSON.stringify(r)));
