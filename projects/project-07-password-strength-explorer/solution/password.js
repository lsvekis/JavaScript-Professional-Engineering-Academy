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
  if (text === "") return false;
  return ("," + COMMON + ",").includes("," + text.toLowerCase() + ",");
}

// Advice for everything that is missing.
function advice(text) {
  if (isCommon(text)) return "This password is on a list of very common passwords. Choose something else.";
  let tips = "";
  if (text.length < 12) tips += "Use at least 12 characters. ";
  if (!hasUpper(text)) tips += "Add a capital letter. ";
  if (!hasDigit(text)) tips += "Add a digit. ";
  if (!hasSymbol(text)) tips += "Add a symbol such as - or !. ";
  return tips === "" ? "Looks good." : tips.trim();
}

// Everything the page shows: { score, label, advice }.
function assess(text) {
  const score = isCommon(text) ? 0 : scorePassword(text);
  return { score, label: strengthLabel(score), advice: advice(text) };
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { COMMON, hasLower, hasUpper, hasDigit, hasSymbol, scorePassword, strengthLabel, isCommon, advice, assess };
}
