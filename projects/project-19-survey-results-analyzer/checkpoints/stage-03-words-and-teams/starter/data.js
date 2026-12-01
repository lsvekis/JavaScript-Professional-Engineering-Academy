// data.js · fictional survey responses for practice. Provided.
const RESPONSES = [
  { id: 1, team: "Sales", satisfaction: 4, recommend: 9, features: ["search", "reports"], comment: "Search is fast and the reports help" },
  { id: 2, team: "Support", satisfaction: 2, recommend: 5, features: ["reports"], comment: "Reports are slow to load" },
  { id: 3, team: "Sales", satisfaction: 5, recommend: 10, features: ["search", "export"], comment: "Love the search" },
  { id: 4, team: "Support", satisfaction: 3, recommend: 7, features: [], comment: "Export would help" },
  { id: 5, team: "Ops", satisfaction: 4, recommend: 8, features: ["export", "reports"], comment: "Reports are useful but slow" },
  { id: 6, team: "Ops", satisfaction: 1, recommend: 3, features: ["search"], comment: "Search results are confusing" },
  { id: 7, team: "Sales", satisfaction: 5, recommend: 9, features: ["reports"], comment: "Great reports" },
  { id: 8, team: "Support", satisfaction: 4, recommend: 8, features: ["search", "reports"], comment: "Search works well" },
];
const STOPWORDS = ["is", "and", "the", "are", "to", "but", "would"];

if (typeof module !== "undefined" && module.exports) {
  module.exports = { RESPONSES, STOPWORDS };
}
