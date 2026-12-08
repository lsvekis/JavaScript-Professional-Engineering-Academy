function gate(build) {
  const reasons = [];
  for (const [name, status] of Object.entries(build.checks)) if (status !== "pass") reasons.push(name + " is " + status);
  if (!(build.coverage >= 80)) reasons.push("coverage " + build.coverage + "% below 80%");
  if (build.criticalVulns !== 0) reasons.push(build.criticalVulns + " critical vulnerabilities");
  if (build.stagingSmoke !== true) reasons.push("staging smoke test not passed");
  if (typeof build.approvedBy !== "string" || !build.approvedBy) reasons.push("no approval");
  if (build.frozen === true) reasons.push("release freeze is active");
  return { allowed: reasons.length === 0, reasons };
}
const good = { checks: { lint: "pass", tests: "pass", build: "pass" }, coverage: 86, criticalVulns: 0, stagingSmoke: true, approvedBy: "sam", frozen: false };
console.log(gate(good));
console.log(gate({ ...good, checks: { ...good.checks, tests: "fail" }, coverage: 72, approvedBy: "", frozen: true }));
