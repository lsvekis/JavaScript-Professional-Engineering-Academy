const feedback = [
  "Couldn't find how to cancel", "Love the timetable", "Cancel button is hidden on mobile",
  "Please add a waiting list", "Booking was quick", "Where do I cancel?", "Waiting list would be great"
];
const themes = { cancel: /cancel/i, "waiting list": /waiting list/i, praise: /love|quick|great/i };
const counts = {};
for (const f of feedback) for (const [theme, re] of Object.entries(themes)) if (re.test(f)) counts[theme] = (counts[theme] || 0) + 1;
for (const [theme, n] of Object.entries(counts).sort((a, b) => b[1] - a[1])) console.log(n, theme);
console.log("Issue: Make cancelling easy to find on mobile (3 reports). Acceptance: a member can cancel in two taps from the home screen.");
