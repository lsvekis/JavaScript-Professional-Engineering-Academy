const stories = [
  { id: "S1", text: "As a member, I want to cancel a booking, so that I am not charged", points: 3, criteria: 3, dependsOn: [] },
  { id: "S2", text: "As a member, I want the whole member area", points: 40, criteria: 0, dependsOn: [] },
  { id: "S3", text: "As an admin, I want reports, so that I can see attendance", points: 5, criteria: 2, dependsOn: ["S9"] }
];
for (const s of stories) {
  const problems = [];
  if (!/so that/.test(s.text)) problems.push("Valuable: no why");
  if (s.points > 13) problems.push("Small: split it");
  if (s.criteria === 0) problems.push("Testable: no acceptance criteria");
  if (s.dependsOn.length) problems.push("Independent: depends on " + s.dependsOn.join(", "));
  console.log(s.id, problems.length ? problems.join("; ") : "ready");
}
