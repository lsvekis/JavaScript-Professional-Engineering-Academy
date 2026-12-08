const commits = [
  { msg: "feat: list classes from repository", files: 3, lines: 80 },
  { msg: "wip", files: 14, lines: 1200 },
  { msg: "test: booking service rules", files: 1, lines: 60 },
  { msg: "fix stuff", files: 6, lines: 300 },
  { msg: "feat: book a class end to end", files: 4, lines: 140 }
];
for (const c of commits) {
  const issues = [];
  if (!/^(feat|fix|test|docs|refactor|chore)(\(.+\))?: .{8,}/.test(c.msg)) issues.push("unclear message");
  if (c.lines > 400) issues.push("too large to review");
  console.log((issues.length ? "✗ " : "✓ ") + c.msg + (issues.length ? " (" + issues.join(", ") + ")" : ""));
}
