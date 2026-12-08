async function detectFlaky(tests, runs) {
  const out = {};
  for (const [name, test] of Object.entries(tests)) {
    let passes = 0;
    for (let i = 0; i < runs; i++) { try { if (await test()) passes++; } catch {} }
    out[name] = passes === runs ? "pass" : passes === 0 ? "fail" : `flaky (${passes}/${runs})`;
  }
  return out;
}
let counter = 0;
const tests = {
  stable: () => true,
  broken: () => { throw new Error("nope"); },
  timing: () => ++counter % 3 !== 0
};
detectFlaky(tests, 6).then((r) => console.log(JSON.stringify(r)));
