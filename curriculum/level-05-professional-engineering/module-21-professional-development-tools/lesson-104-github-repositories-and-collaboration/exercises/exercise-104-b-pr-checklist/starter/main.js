// reviewPR(pr) returns a list of blocking problems:
//  - "title must start with feat:, fix:, docs: or test:"
//  - "description is empty" (blank after trimming)
//  - "too large: N lines" when additions + deletions is over 400
//  - "checks failing" when any check is not "pass"
//  - "needs an approval" when approvals is 0
const prs = [
  { title: "fix: round cart totals", body: "Rounds to cents.", additions: 30, deletions: 4, checks: ["pass", "pass"], approvals: 1 },
  { title: "Update stuff", body: "  ", additions: 380, deletions: 90, checks: ["pass", "fail"], approvals: 0 }
];
for (const pr of prs) console.log(pr.title + " -> " + (reviewPR(pr).join("; ") || "ready to merge"));
