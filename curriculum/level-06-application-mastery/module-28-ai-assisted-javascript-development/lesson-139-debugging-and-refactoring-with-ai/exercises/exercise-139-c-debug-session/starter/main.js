// createSession(bug) where bug = { expected, actual }.
//   hypothesis(text) -> id (h1, h2, ...)
//   experiment(id, description, confirmed) records a result; throws Error("Unknown hypothesis <id>")
//   summary() -> lines:
//     "Bug: expected <expected>, got <actual>"
//     for each hypothesis in order: "<id> <text>: confirmed" / "ruled out" (latest experiment wins) / "untested"
//     "Next: fix <text of first confirmed>" or, if none confirmed, "Next: test <text of first untested>" or "Next: new hypotheses needed"
const s = createSession({ expected: "total 30", actual: "total 1020" });
const a = s.hypothesis("items list is empty");
const b = s.hypothesis("prices are strings");
s.hypothesis("tax applied twice");
s.experiment(a, "logged items.length", false);
s.experiment(b, "logged typeof price", true);
console.log(s.summary().join("\n"));
