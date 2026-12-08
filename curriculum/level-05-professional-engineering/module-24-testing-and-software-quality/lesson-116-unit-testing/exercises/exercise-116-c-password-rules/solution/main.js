const { assert } = academy;
const t = academy.tests();
function checkPassword(pw) {
  const problems = [];
  if (pw.length < 10) problems.push("at least 10 characters");
  if (!/\d/.test(pw)) problems.push("a number");
  if (!/[A-Z]/.test(pw)) problems.push("an upper-case letter");
  if (["password123", "qwertyuiop", "letmein2026"].includes(pw.toLowerCase())) problems.push("not a common password");
  return problems;
}
t.test("accepts a strong password", () => assert.deepEqual(checkPassword("Correct4Horse"), []));
t.test("reports every problem", () => assert.deepEqual(checkPassword("short"), ["at least 10 characters", "a number", "an upper-case letter"]));
t.test("rejects common passwords", () => assert.deepEqual(checkPassword("Password123"), ["not a common password"]));
t.test("exactly 10 characters is enough", () => assert.deepEqual(checkPassword("Abcdefgh12"), []));
t.run();
