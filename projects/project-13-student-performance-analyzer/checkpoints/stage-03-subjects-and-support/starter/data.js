// data.js · fictional class results for practice. Provided.
const STUDENTS = [
  { name: "Ana", scores: { math: 92, science: 88, english: 79 } },
  { name: "Bilal", scores: { math: 67, science: 72, english: 81 } },
  { name: "Chen", scores: { math: 85, science: 95, english: 90 } },
  { name: "Dara", scores: { math: 54, science: 61, english: 58 } },
  { name: "Eli", scores: { math: 78, science: 70, english: 88 } },
  { name: "Femi", scores: { math: 98, science: 91, english: 94 } },
];

if (typeof module !== "undefined" && module.exports) {
  module.exports = { STUDENTS };
}
