// password.js · password rules. Pure functions: no page access, so they can be tested. Nothing you type leaves the page.

// Very common passwords (a short teaching list). Provided.
const COMMON = "password,123456,123456789,qwerty,letmein,welcome,admin,iloveyou,monkey,dragon,football,abc123";

// True when the text contains a lower-case letter a–z.
function hasLower(text) {
  for (const ch of text) {
    if (ch >= "a" && ch <= "z") return true;
  }
  return false;
}

// True when the text contains a capital letter A–Z.
function hasUpper(text) {
  for (const ch of text) {
    if (ch >= "A" && ch <= "Z") return true;
  }
  return false;
}

// True when the text contains a digit 0–9.
function hasDigit(text) {
  for (const ch of text) {
    if (ch >= "0" && ch <= "9") return true;
  }
  return false;
}

// True when the text contains a symbol: anything that is not a letter, a digit or a space.
function hasSymbol(text) {
  for (const ch of text) {
    const letterOrDigit = (ch >= "a" && ch <= "z") || (ch >= "A" && ch <= "Z") || (ch >= "0" && ch <= "9");
    if (!letterOrDigit && ch !== " ") return true;
  }
  return false;
}

// A score from 0 to 6.
function scorePassword(text) {
  let points = 0;
  if (text.length >= 8) points++;
  if (text.length >= 12) points++;
  if (hasLower(text)) points++;
  if (hasUpper(text)) points++;
  if (hasDigit(text)) points++;
  if (hasSymbol(text)) points++;
  return points;
}

// A label for a score.
function strengthLabel(points) {
  if (points <= 2) return "Weak";
  if (points <= 4) return "Fair";
  if (points === 5) return "Strong";
  return "Very strong";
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
