// Loads the website's canonical execution core into Node.js so the repository validates
// examples and exercises with exactly the same engine learners use in the browser.
const path = require("path");
const WEB = path.join(__dirname, "../../web");
globalThis.acorn = require(path.join(WEB, "assets/vendor/acorn.min.js"));
require(path.join(WEB, "assets/js/execution/instrument.js"));
const factory = require(path.join(WEB, "assets/js/execution/core.js"));
const core = factory(globalThis);
async function run(code, { tests = [], trace = false, settleMs = 300 } = {}) {
  const prep = globalThis.JSPAInstrument.prepare(code, { trace });
  if (!prep.ok) return { ok: false, output: [], tests: tests.map((t) => ({ name: t.name, pass: false, actual: "syntax error" })), error: prep.error };
  return core.execute({ code: prep.code, source: code, tests, traceEnabled: trace, settleMs });
}
module.exports = { run, core, prepare: (c, o) => globalThis.JSPAInstrument.prepare(c, o) };
