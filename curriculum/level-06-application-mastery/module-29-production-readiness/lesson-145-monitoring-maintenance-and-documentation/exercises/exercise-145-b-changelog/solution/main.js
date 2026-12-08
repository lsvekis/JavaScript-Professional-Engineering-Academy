function changelog(version, date, commits) {
  const groups = { breaking: [], feat: [], fix: [] };
  for (const c of commits) {
    const m = /^(\w+)(!)?:\s*(.*)$/.exec(c);
    if (!m) continue;
    const text = m[3][0].toUpperCase() + m[3].slice(1);
    if (m[2]) groups.breaking.push(text);
    else if (m[1] === "feat") groups.feat.push(text);
    else if (m[1] === "fix") groups.fix.push(text);
  }
  const lines = ["## " + version + " · " + date];
  for (const [key, title] of [["breaking", "Breaking changes"], ["feat", "Features"], ["fix", "Fixes"]]) {
    if (groups[key].length) lines.push("### " + title, ...groups[key].map((t) => "- " + t));
  }
  return lines;
}
const commits = ["feat: waiting list for full classes", "fix: time zone in reminder emails", "chore: update deps", "feat!: bookings API v2", "fix: double booking on slow networks", "docs: readme"];
console.log(changelog("2.0.0", "2026-06-01", commits).join("\n"));
