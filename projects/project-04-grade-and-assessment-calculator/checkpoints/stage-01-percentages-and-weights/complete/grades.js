// grades.js · grading logic. Pure functions: no page access, so they can be tested.

// Percentage for a score out of a maximum, to one decimal place.
function percentage(score, max) {
  return Math.round(score / max * 1000) / 10;
}

// Course points earned by an assessment: a 90% assessment worth 30% earns 27 points.
function weightedPoints(percent, weight) {
  return percent * weight / 100;
}

// The course grade so far: points earned out of the weight completed, as a percentage.
function courseSoFar(points, weightDone) {
  if (weightDone <= 0) return 0;
  return Math.round(points / weightDone * 1000) / 10;
}

// Letter grade for a percentage.
function letterGrade(percent) {
  // TODO (stage 2): A for 90 and above, B for 80+, C for 70+, D for 60+, otherwise F
  return "";
}

// Grade points for a letter.
function gradePoints(letter) {
  // TODO (stage 2): use a switch: A 4, B 3, C 2, D 1, anything else 0
  return 0;
}

// A course is passed with any letter except F.
function isPassing(percent) {
  // TODO (stage 2): true when the letter is not F
  return false;
}

// Score (as a percentage) needed on the remaining weight to reach a target course grade.
// Returns 0 if the target is already reached and -1 if it is not possible.
function neededOnRemaining(points, weightDone, target) {
  // TODO (stage 3): points still needed ÷ remaining weight × 100, rounded to one decimal; -1 when it is above 100 or nothing remains
  return 0;
}

// Checks a score typed for an assessment. Returns { ok: true, value } or { ok: false, error }.
function parseScore(text, max) {
  // TODO (stage 3): reject empty or non-numeric text, negative scores and scores above max
  return { ok: true, value: Number(text) };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { percentage, weightedPoints, courseSoFar, letterGrade, gradePoints, isPassing, neededOnRemaining, parseScore };
}
