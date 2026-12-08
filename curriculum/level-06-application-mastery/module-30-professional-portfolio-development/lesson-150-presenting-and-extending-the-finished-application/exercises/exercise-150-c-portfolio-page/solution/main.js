function portfolioCard(p) {
  const m = p.metrics;
  const warnings = [];
  if (!String(p.demoUrl).startsWith("https://")) warnings.push("demo is not https");
  if (m.tests < 20) warnings.push("few tests");
  if (m.a11y < 90) warnings.push("accessibility below 90");
  if (m.bundleKB > 200) warnings.push("large bundle");
  if (!p.stories.length) warnings.push("no stories");
  return [
    p.name + ": " + p.tagline,
    "Demo: " + p.demoUrl + " | Code: " + p.repoUrl,
    "Built with: " + p.stack.join(" · "),
    "Quality: " + m.tests + " tests · accessibility " + m.a11y + "/100 · " + m.bundleKB + " KB JavaScript",
    "Stories:", ...p.stories.map((s) => "- " + s.title + ": " + s.result),
    "Warnings: " + (warnings.join(", ") || "none")
  ];
}
const card = portfolioCard({
  name: "ClassBook", tagline: "Book fitness classes from your phone",
  demoUrl: "https://example.github.io/classbook/", repoUrl: "https://github.com/example/classbook",
  stack: ["JavaScript", "Node test runner", "GitHub Actions"],
  metrics: { tests: 64, a11y: 96, bundleKB: 48 },
  stories: [{ title: "Double bookings on slow Wi-Fi", result: "fixed with a pending state and a unique constraint" }]
});
console.log(card.join("\n"));
