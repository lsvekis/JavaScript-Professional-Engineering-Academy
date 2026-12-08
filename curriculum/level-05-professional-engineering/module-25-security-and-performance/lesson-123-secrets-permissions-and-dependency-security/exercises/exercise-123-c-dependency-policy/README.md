# exercise-123-c: A dependency policy check

Type C (build independently) · Lesson 123: Secrets, permissions and dependency security

## Objective

Check a package.json and lock data against a team's dependency policy.

## Instructions

1. Write `checkPolicy(pkg, lock)`.
2. Keep the order of the rules.
3. Press **Run Tests**.

## Sample input

package.json and lock data

## Expected output

```text
leftpad: unpinned range *
chalk: unpinned range latest
leftpad: license WTFPL needs review
sharp: runs an install script
missing audit script
```

## Hints

1. Object.entries(pkg.dependencies || {})
2. const OK = ["MIT", "ISC", "Apache-2.0", "BSD-3-Clause"];
3. if (!(pkg.scripts && pkg.scripts.audit)) problems.push("missing audit script");

## Files

- `starter/main.js`: where you start
- `solution/main.js`: one correct solution (try first!)
- `tests/tests.json`: the automated checks the website runs

Run locally: `node starter/main.js` and compare with the expected output. The tests run in the browser on the lesson page.
