# Web Performance Diagnostics Toolkit: requirements

## Problem

'The site feels slow' is not something you can fix. Numbers are: which files are biggest, which block rendering, how long the slowest requests take, and whether the page fits the budget the team agreed. Averages hide problems, so the toolkit reports the median and the 95th percentile, and its advice names the exact file to fix.

## User stories

- As a developer, I want to know which file to fix first.
- As a team, we want a budget that fails loudly when the page grows.
- As a learner, I want to measure code instead of guessing.

## Functional requirements

1. Statistics for a list of timings: count, min, max, mean, median and 95th percentile (nearest rank).
2. Format times as 0.42 ms, 195.0 ms or 1.24 s.
3. Audit resources: total size, size by type, the 3 slowest, and advice for render-blocking scripts, scripts over 250 KB, images over 200 KB and requests over 1 s.
4. Check a budget (total KB, JavaScript KB, image KB, requests) and show pass or fail per row.
5. Benchmark two functions with an injected clock and say which is faster by how much (medians).

## Acceptance criteria

- [ ] The timing line reads '8 requests · median 195.0 ms · p95 1.24 s'.
- [ ] The issues include 'Compress hero.jpg (480 KB).'
- [ ] The budget shows Total size 1,063 KB over 800 KB as failing.
- [ ] The benchmark prints which method is faster.
