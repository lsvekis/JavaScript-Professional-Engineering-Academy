const story = {
  situation: "Members reported double bookings when the studio Wi-Fi was slow.",
  task: "Find the cause and stop duplicates without slowing booking down.",
  action: "Reproduced it with a throttled network, found two requests from a double tap, disabled the button while pending and added a unique constraint on (member, class).",
  result: "No duplicates in 3 weeks; a regression test covers the double tap."
};
const parts = ["situation", "task", "action", "result"];
for (const p of parts) console.log((story[p] ? "✓ " : "✗ ") + p + ": " + (story[p] || "").split(" ").length + " words");
console.log("measurable result:", /\d/.test(story.result));
console.log("talk time ≈", Math.round(parts.reduce((s, p) => s + story[p].split(" ").length, 0) / 2.5), "seconds");
