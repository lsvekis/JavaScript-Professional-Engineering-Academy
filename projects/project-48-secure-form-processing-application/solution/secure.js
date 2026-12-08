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
  const t = text.replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g, "").replace(/\r\n?/g, "\n").replace(/\n{3,}/g, "\n\n").trim();
  return t.length > max ? t.slice(0, max - 1) + "…" : t;
}

// Allows at most `limit` attempts per `windowMs`. now() is passed in for testing.
function createRateLimiter({ limit, windowMs, now = () => Date.now() }) {
  let hits = [];
  return {
    attempt() {
      const t = now();
      hits = hits.filter((h) => t - h < windowMs);
      if (hits.length >= limit) return { allowed: false, retryInMs: windowMs - (t - hits[0]) };
      hits.push(t);
      return { allowed: true, retryInMs: 0 };
    },
  };
}

// A token from random bytes. The page passes crypto.getRandomValues(new Uint8Array(16)).
function makeToken(bytes) {
  return Array.from(bytes, (b) => b.toString(16).padStart(2, "0")).join("");
}

// Compares tokens without stopping at the first difference.
function verifyToken(sent, expected) {
  if (typeof sent !== "string" || typeof expected !== "string" || sent.length === 0 || sent.length !== expected.length) return false;
  let diff = 0;
  for (let i = 0; i < sent.length; i++) diff |= sent.charCodeAt(i) ^ expected.charCodeAt(i);
  return diff === 0;
}

// A copy of form data that is safe to log.
function redact(data) {
  const out = { ...data };
  for (const k of ["password", "confirm"]) if (k in out) out[k] = "[redacted]";
  if (typeof out.email === "string") out.email = out.email.replace(/^(.)[^@]*@/, "$1***@");
  return out;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { COMMON_PASSWORDS, escapeHtml, passwordStrength, validateSignup, cleanComment, createRateLimiter, makeToken, verifyToken, redact };
}
