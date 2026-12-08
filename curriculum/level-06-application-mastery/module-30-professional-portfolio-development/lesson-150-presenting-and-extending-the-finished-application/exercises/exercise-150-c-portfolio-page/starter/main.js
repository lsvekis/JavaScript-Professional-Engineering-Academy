// portfolioCard(p) where p = { name, tagline, demoUrl, repoUrl, stack: [], metrics: { tests, a11y, bundleKB }, stories: [{ title, result }] }
// Returns lines:
//   "<name>: <tagline>"
//   "Demo: <demoUrl> | Code: <repoUrl>"
//   "Built with: <stack joined ' · '>"
//   "Quality: <tests> tests · accessibility <a11y>/100 · <bundleKB> KB JavaScript"
//   "Stories:" followed by "- <title>: <result>" for each story
//   "Warnings: <comma-separated list or 'none'>" where warnings are, in this order:
//     "demo is not https" (demoUrl not starting with https://), "few tests" (tests < 20),
//     "accessibility below 90" (a11y < 90), "large bundle" (bundleKB > 200), "no stories" (no stories)
const card = portfolioCard({
  name: "ClassBook", tagline: "Book fitness classes from your phone",
  demoUrl: "https://example.github.io/classbook/", repoUrl: "https://github.com/example/classbook",
  stack: ["JavaScript", "Node test runner", "GitHub Actions"],
  metrics: { tests: 64, a11y: 96, bundleKB: 48 },
  stories: [{ title: "Double bookings on slow Wi-Fi", result: "fixed with a pending state and a unique constraint" }]
});
console.log(card.join("\n"));
