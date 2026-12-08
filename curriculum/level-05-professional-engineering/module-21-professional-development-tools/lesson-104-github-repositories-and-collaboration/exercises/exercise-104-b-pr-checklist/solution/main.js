function reviewPR(pr) {
  const problems = [];
  if (!/^(feat|fix|docs|test):/.test(pr.title)) problems.push("title must start with feat:, fix:, docs: or test:");
  if (!pr.body.trim()) problems.push("description is empty");
  const size = pr.additions + pr.deletions;
  if (size > 400) problems.push("too large: " + size + " lines");
  if (pr.checks.some((c) => c !== "pass")) problems.push("checks failing");
  if (pr.approvals === 0) problems.push("needs an approval");
  return problems;
}
const prs = [
  { title: "fix: round cart totals", body: "Rounds to cents.", additions: 30, deletions: 4, checks: ["pass", "pass"], approvals: 1 },
  { title: "Update stuff", body: "  ", additions: 380, deletions: 90, checks: ["pass", "fail"], approvals: 0 }
];
for (const pr of prs) console.log(pr.title + " -> " + (reviewPR(pr).join("; ") || "ready to merge"));
