// quiz.js · quiz rules. Pure functions: no page access, so they can be tested.

// True when the chosen option is the correct one.
function isCorrect(choice, answer) {
  // TODO (stage 1): true when the chosen option index equals the answer index
  return false;
}

// Points for an answer. streak = correct answers in a row before this one.
function pointsFor(correct, streak) {
  // TODO (stage 1): 0 for a wrong answer; otherwise 10 plus 2 × the streak so far, with the bonus capped at 10
  return 0;
}

// The streak after an answer.
function streakAfter(streak, correct) {
  // TODO (stage 1): the streak grows by 1 after a correct answer and goes back to 0 after a wrong one
  return 0;
}

// Progress text for a question index (0-based).
function progressText(index, total) {
  // TODO (stage 2): return "Question n of total", counting from 1
  return "";
}

// The best streak so far.
function bestStreak(best, streak) {
  // TODO (stage 2): the best of the two streaks
  return 0;
}

// The next question index, or -1 at the end of the quiz.
function nextIndex(index, total) {
  // TODO (stage 2): index + 1, or -1 when there are no more questions
  return -1;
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
