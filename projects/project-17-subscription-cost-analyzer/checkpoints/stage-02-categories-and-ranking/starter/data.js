// data.js · fictional subscriptions for practice. Provided.
const SUBSCRIPTIONS = [
  { name: "Streamly", price: 12.99, cycle: "monthly", category: "entertainment", lastUsedDays: 2 },
  { name: "TuneBox", price: 10.99, cycle: "monthly", category: "entertainment", lastUsedDays: 40 },
  { name: "CloudDrive", price: 99.99, cycle: "yearly", category: "productivity", lastUsedDays: 1 },
  { name: "NewsDaily", price: 2.5, cycle: "weekly", category: "news", lastUsedDays: 75 },
  { name: "FitTrack", price: 59.88, cycle: "yearly", category: "health", lastUsedDays: 120 },
  { name: "CodeLab", price: 19, cycle: "monthly", category: "productivity", lastUsedDays: 5 },
];

if (typeof module !== "undefined" && module.exports) {
  module.exports = { SUBSCRIPTIONS };
}
