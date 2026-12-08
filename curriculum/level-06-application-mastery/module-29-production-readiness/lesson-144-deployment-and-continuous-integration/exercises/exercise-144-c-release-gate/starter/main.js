// gate(build) returns { allowed, reasons } for a build object:
//   { checks: { lint, tests, build }, coverage, criticalVulns, stagingSmoke, approvedBy, frozen }
// Rules, in this order (each failing rule adds one reason):
//   every check must be "pass" -> reason "<check> is <status>" for each that is not
//   coverage must be at least 80 -> "coverage <n>% below 80%"
//   criticalVulns must be 0 -> "<n> critical vulnerabilities"
//   stagingSmoke must be true -> "staging smoke test not passed"
//   approvedBy must be a non-empty string -> "no approval"
//   frozen must not be true -> "release freeze is active"
// allowed is true only when there are no reasons.
const good = { checks: { lint: "pass", tests: "pass", build: "pass" }, coverage: 86, criticalVulns: 0, stagingSmoke: true, approvedBy: "sam", frozen: false };
console.log(gate(good));
console.log(gate({ ...good, checks: { ...good.checks, tests: "fail" }, coverage: 72, approvedBy: "", frozen: true }));
