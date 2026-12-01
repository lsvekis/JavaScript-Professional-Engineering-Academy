// password.js · password rules. Pure functions: no page access, so they can be tested. Nothing you type leaves the page.

// Very common passwords (a short teaching list). Provided.
const COMMON = "password,123456,123456789,qwerty,letmein,welcome,admin,iloveyou,monkey,dragon,football,abc123";

// True when the text contains a lower-case letter a–z.
function hasLower(text) {
  // TODO (stage 1): loop over the characters; return true when one is from a to z
  return false;
}

// True when the text contains a capital letter A–Z.
function hasUpper(text) {
  // TODO (stage 1): loop over the characters; return true when one is from A to Z
  return false;
}

// True when the text contains a digit 0–9.
function hasDigit(text) {
  // TODO (stage 1): loop over the characters; return true when one is from 0 to 9
  return false;
}

// True when the text contains a symbol: anything that is not a letter, a digit or a space.
function hasSymbol(text) {
  // TODO (stage 1): true when a character is not a letter, not a digit and not a space
  return false;
}

// A score from 0 to 6.
function scorePassword(text) {
  // TODO (stage 2): 1 point for 8+ characters, 1 more for 12+, and 1 for each kind of character
  return 0;
}

// A label for a score.
function strengthLabel(points) {
  // TODO (stage 2): 0–2 Weak, 3–4 Fair, 5 Strong, 6 Very strong
  return "";
}

// True when the password is on the common list (ignoring capitals).
function isCommon(text) {
  // TODO (stage 3): compare in lower case; search ","+COMMON+"," for ","+text+"," so only whole entries match
  return false;
}

// Advice for everything that is missing.
function advice(text) {
  // TODO (stage 3): build one sentence per missing rule, separated by spaces; "Looks good." when nothing is missing
  return "";
}

// Everything the page shows: { score, label, advice }.
function assess(text) {
  // TODO (stage 3): score 0 and Weak for common passwords; otherwise use scorePassword and strengthLabel; include advice
  return { score: scorePassword(text), label: strengthLabel(scorePassword(text)), advice: "" };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { COMMON, hasLower, hasUpper, hasDigit, hasSymbol, scorePassword, strengthLabel, isCommon, advice, assess };
}
