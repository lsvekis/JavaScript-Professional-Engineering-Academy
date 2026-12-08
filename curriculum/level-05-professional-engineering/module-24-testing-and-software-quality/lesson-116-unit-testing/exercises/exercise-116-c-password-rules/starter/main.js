const { assert } = academy;
const t = academy.tests();
// checkPassword(pw) returns an array of problems (empty when the password is acceptable):
//   "at least 10 characters", "a number", "an upper-case letter", "not a common password"
// Common passwords (any case): "password123", "qwertyuiop", "letmein2026"
t.test("accepts a strong password", () => assert.deepEqual(checkPassword("Correct4Horse"), []));
t.test("reports every problem", () => assert.deepEqual(checkPassword("short"), ["at least 10 characters", "a number", "an upper-case letter"]));
t.test("rejects common passwords", () => assert.deepEqual(checkPassword("Password123"), ["not a common password"]));
t.test("exactly 10 characters is enough", () => assert.deepEqual(checkPassword("Abcdefgh12"), []));
t.run();
