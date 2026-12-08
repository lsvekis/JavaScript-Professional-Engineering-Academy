// nextVersion(current, commits): commits are messages like "feat: ...", "fix: ...", "docs: ...".
//   any message containing "BREAKING CHANGE" or a type ending in "!" (e.g. "feat!: ...") -> major bump
//   else any "feat" -> minor bump; else any "fix" or "perf" -> patch bump; else unchanged
//   Bumping resets lower parts: 1.4.2 major -> 2.0.0, minor -> 1.5.0, patch -> 1.4.3
console.log(nextVersion("1.4.2", ["fix: rounding", "docs: readme"]));
console.log(nextVersion("1.4.2", ["feat: waiting list", "fix: email"]));
console.log(nextVersion("1.4.2", ["feat!: new booking API"]));
console.log(nextVersion("1.4.2", ["docs: typo", "chore: deps"]));
