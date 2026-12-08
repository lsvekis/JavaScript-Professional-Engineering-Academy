// detectFlaky(tests, runs) where tests is { name: () => boolean | Promise<boolean> } (true = pass, throw = fail).
// Run every test `runs` times. Resolve to an object mapping each name to
//   "pass" (passed every time), "fail" (failed every time) or "flaky (k/runs)" where k is the number of passes.
let counter = 0;
const tests = {
  stable: () => true,
  broken: () => { throw new Error("nope"); },
  timing: () => ++counter % 3 !== 0
};
detectFlaky(tests, 6).then((r) => console.log(JSON.stringify(r)));
