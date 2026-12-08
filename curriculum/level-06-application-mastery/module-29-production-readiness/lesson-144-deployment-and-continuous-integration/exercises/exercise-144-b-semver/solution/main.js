function nextVersion(current, commits) {
  let level = 0;
  for (const msg of commits) {
    const m = /^(\w+)(!)?:/.exec(msg) || [];
    if (msg.includes("BREAKING CHANGE") || m[2]) level = Math.max(level, 3);
    else if (m[1] === "feat") level = Math.max(level, 2);
    else if (m[1] === "fix" || m[1] === "perf") level = Math.max(level, 1);
  }
  const [ma, mi, pa] = current.split(".").map(Number);
  if (level === 3) return (ma + 1) + ".0.0";
  if (level === 2) return ma + "." + (mi + 1) + ".0";
  if (level === 1) return ma + "." + mi + "." + (pa + 1);
  return current;
}
console.log(nextVersion("1.4.2", ["fix: rounding", "docs: readme"]));
console.log(nextVersion("1.4.2", ["feat: waiting list", "fix: email"]));
console.log(nextVersion("1.4.2", ["feat!: new booking API"]));
console.log(nextVersion("1.4.2", ["docs: typo", "chore: deps"]));
