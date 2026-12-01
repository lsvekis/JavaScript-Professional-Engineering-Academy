// questions.js · the quiz questions (fictional practice set). Provided: you will build data like this in Level 2.
const QUESTIONS = [
  { text: "Which keyword declares a variable that cannot be reassigned?", options: ["let", "const", "var", "static"], answer: 1 },
  { text: "What does typeof 42 return?", options: ["\"number\"", "\"integer\"", "\"digit\"", "\"float\""], answer: 0 },
  { text: "Which operator checks equality without type conversion?", options: ["=", "==", "===", "=>"], answer: 2 },
  { text: "How many times does for (let i = 0; i < 3; i++) run its body?", options: ["2", "3", "4", "Forever"], answer: 1 },
  { text: "What does a function return when it has no return statement?", options: ["0", "null", "\"\"", "undefined"], answer: 3 },
];

if (typeof module !== "undefined" && module.exports) {
  module.exports = { QUESTIONS };
}
