// secure.js · form security rules: validation, password strength, safe text, rate limiting, CSRF tokens and redaction for logs. No page code.

// A few of the passwords attackers try first (a real list has millions).
const COMMON_PASSWORDS = ["password", "123456", "12345678", "qwerty", "letmein", "iloveyou", "admin", "welcome"];

// Makes text safe to put inside HTML.
function escapeHtml(text) {
  return String(text).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
}

// How strong a password is: { score 0–4, label, tips }.
function passwordStrength(pw) {
  if (!pw) return { score: 0, label: "Empty", tips: ["Enter a password."] };
  if (COMMON_PASSWORDS.includes(pw.toLowerCase())) return { score: 0, label: "Too common", tips: ["Attackers try this password first."] };
  const checks = [
    [pw.length >= 12, "Use at least 12 characters."],
    [/[a-z]/.test(pw) && /[A-Z]/.test(pw), "Mix lower and upper case."],
    [/\d/.test(pw), "Add a number."],
    [/[^A-Za-z0-9]/.test(pw), "Add a symbol."],
  ];
  const score = checks.filter(([ok]) => ok).length;
  return { score, label: ["Weak", "Weak", "Fair", "Good", "Strong"][score], tips: checks.filter(([ok]) => !ok).map(([, tip]) => tip) };
}

// Validates the sign-up form. Returns { ok, errors: { field: message }, value }.
function validateSignup({ name = "", email = "", password = "", confirm = "", age = "" }) {
  const errors = {};
  const n = name.trim();
  const e = email.trim().toLowerCase();
  if (n === "") errors.name = "Enter your name.";
  else if (n.length < 2 || n.length > 60) errors.name = "Name must be 2–60 characters.";
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e)) errors.email = "Enter an email like name@example.com.";
  if (passwordStrength(password).score < 3) errors.password = "Choose a stronger password (at least Good).";
  if (confirm !== password || confirm === "") errors.confirm = "Passwords do not match.";
  const a = Number(age);
  if (!/^\d+$/.test(String(age).trim()) || a < 13 || a > 120) errors.age = "Age must be a whole number from 13 to 120.";
  return { ok: Object.keys(errors).length === 0, errors, value: { name: n, email: e, password, age: a } };
}

// Cleans a comment before it is stored or shown.
function cleanComment(text, max = 280) {
  // TODO (stage 2): remove control characters except line breaks and tabs, collapse 3+ line breaks to 2, trim, and cut to max characters ending with …
  return text;
}

// Allows at most `limit` attempts per `windowMs`. now() is passed in for testing.
function createRateLimiter({ limit, windowMs, now = () => Date.now() }) {
  // TODO (stage 2): keep timestamps of recent attempts; attempt() drops ones older than windowMs; at the limit return { allowed: false, retryInMs } (until the oldest expires), otherwise record and allow
  return { attempt: () => ({ allowed: true, retryInMs: 0 }) };
}

// A token from random bytes. The page passes crypto.getRandomValues(new Uint8Array(16)).
function makeToken(bytes) {
  // TODO (stage 3): bytes (an array of numbers 0–255) → two hex digits each
  return "";
}

// Compares tokens without stopping at the first difference.
function verifyToken(sent, expected) {
  // TODO (stage 3): false unless both are non-empty strings of the same length; compare every character (do not stop early) and return true only when none differ
  return true;
}

// A copy of form data that is safe to log.
function redact(data) {
  // TODO (stage 3): a copy where password and confirm are '[redacted]' and the email keeps its first letter and domain: d***@example.com
  return data;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { COMMON_PASSWORDS, escapeHtml, passwordStrength, validateSignup, cleanComment, createRateLimiter, makeToken, verifyToken, redact };
}
