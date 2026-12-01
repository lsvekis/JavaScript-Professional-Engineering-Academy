// quiz.js · quiz rules. Pure functions: no page access, so they can be tested.

// True when the chosen option is the correct one.
function isCorrect(choice, answer) {
  return choice === answer;
}

// Points for an answer. streak = correct answers in a row before this one.
function pointsFor(correct, streak) {
  if (!correct) return 0;
  return 10 + Math.min(streak * 2, 10);
}

// The streak after an answer.
function streakAfter(streak, correct) {
  return correct ? streak + 1 : 0;
}

// Progress text for a question index (0-based).
function progressText(index, total) {
  return "Question " + (index + 1) + " of " + total;
}

// The best streak so far.
function bestStreak(best, streak) {
  return Math.max(best, streak);
}

// The next question index, or -1 at the end of the quiz.
function nextIndex(index, total) {
  return index + 1 < total ? index + 1 : -1;
}

// The highest score possible for a number of questions (every answer correct).
function maxScore(total) {
  // TODO (stage 3): the highest score possible: add pointsFor(true, streak) for every question with a loop
  return 0;
}

// Percentage of the maximum score.
function percentScore(score, max) {
  // TODO (stage 3): score ÷ max × 100, rounded to a whole number; 0 when max is 0
  return 0;
}

// A message for a final percentage.
function resultMessage(percent) {
  // TODO (stage 3): 90+ "Outstanding!", 70+ "Great job!", 50+ "Good effort.", otherwise "Keep practising."
  return "";
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { isCorrect, pointsFor, streakAfter, progressText, bestStreak, nextIndex, maxScore, percentScore, resultMessage };
}
