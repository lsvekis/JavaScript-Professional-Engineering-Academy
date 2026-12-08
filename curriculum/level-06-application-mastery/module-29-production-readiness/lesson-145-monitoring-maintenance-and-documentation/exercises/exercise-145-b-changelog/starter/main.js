// changelog(version, date, commits) returns Markdown lines:
//   "## <version> · <date>", then for each group that has entries, in this order:
//   "### Breaking changes" (type ending in !), "### Features" (feat), "### Fixes" (fix),
//   each entry "- <description>" with the first letter capitalised. Other types are left out.
const commits = ["feat: waiting list for full classes", "fix: time zone in reminder emails", "chore: update deps", "feat!: bookings API v2", "fix: double booking on slow networks", "docs: readme"];
console.log(changelog("2.0.0", "2026-06-01", commits).join("\n"));
