const stories = [
  "As a member, I want to cancel a booking, so that someone else can take my place.",
  "As an admin, I want a CSV export.",
  "Build the bookings table"
];
const re = /^As an? (.+?), I want (.+?)(?:, so that (.+?))?\.?$/i;
for (const s of stories) {
  const m = s.match(re);
  if (!m) console.log("✗ not a user story:", s);
  else console.log(m[3] ? "✓" : "! missing why:", "who=" + m[1], "| what=" + m[2] + (m[3] ? " | why=" + m[3] : ""));
}
