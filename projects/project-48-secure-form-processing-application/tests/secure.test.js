// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/secure.js")));
const { COMMON_PASSWORDS, cleanComment, createRateLimiter, escapeHtml, makeToken, passwordStrength, redact, validateSignup, verifyToken } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Escaping HTML", () => {
  same(escapeHtml('<a href="x">Tom & Jerry\'s</a>'), "&lt;a href=&quot;x&quot;&gt;Tom &amp; Jerry&#39;s&lt;/a&gt;");
});
test("Stage 1: Password strength", () => {
  same(['', 'Password', 'longpassword12', 'Tr0ub4dor&3x!', 'short'].map((p) => passwordStrength(p).label + ':' + passwordStrength(p).score), ["Empty:0", "Too common:0", "Fair:2", "Strong:4", "Weak:0"]);
});
test("Stage 1: Validation by field", () => {
  same([validateSignup({}).errors, validateSignup({ name: ' Dana Lee ', email: 'DANA@example.com', password: 'Tr0ub4dor&3x!', confirm: 'Tr0ub4dor&3x!', age: '34' })], [{"name": "Enter your name.", "email": "Enter an email like name@example.com.", "password": "Choose a stronger password (at least Good).", "confirm": "Passwords do not match.", "age": "Age must be a whole number from 13 to 120."}, {"ok": true, "errors": {}, "value": {"name": "Dana Lee", "email": "dana@example.com", "password": "Tr0ub4dor&3x!", "age": 34}}]);
});
test("Stage 2: Cleaning comments", () => {
  same([cleanComment('  hi\u0000 there\n\n\n\nbye  '), cleanComment('x'.repeat(300)).length, cleanComment('abcdef', 4)], ["hi there\n\nbye", 280, "abc…"]);
});
test("Stage 2: Rate limiting with a fake clock", () => {
  same((() => { let t = 0; const l = createRateLimiter({ limit: 2, windowMs: 1000, now: () => t }); const a = [l.attempt().allowed, l.attempt().allowed]; t = 400; const blocked = l.attempt(); t = 1001; return [a, blocked, l.attempt().allowed]; })(), [[true, true], {"allowed": false, "retryInMs": 600}, true]);
});
test("Stage 3: Tokens", () => {
  same([makeToken([0, 15, 255]), verifyToken('abc', 'abc'), verifyToken('abd', 'abc'), verifyToken('ab', 'abc'), verifyToken('', ''), verifyToken(undefined, 'x')], ["000fff", true, false, false, false, false]);
});
test("Stage 3: Redaction for logs", () => {
  same((() => { const d = { name: 'Dana', email: 'dana@example.com', password: 'secret', confirm: 'secret' }; return [redact(d), d.password]; })(), [{"name": "Dana", "email": "d***@example.com", "password": "[redacted]", "confirm": "[redacted]"}, "secret"]);
});
