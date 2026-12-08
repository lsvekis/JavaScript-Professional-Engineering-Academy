const users = { "ada@example.com": "pw-hash-ada" };
const hash = (pw) => "pw-hash-" + pw;
function signIn(email, password) {
  if (!users[email]) return "No account with that email";
  if (users[email] !== hash(password)) return "Wrong password";
  return "Welcome";
}
console.log(signIn("bob@example.com", "x"));
console.log(signIn("ada@example.com", "x"));
console.log(signIn("ada@example.com", "ada"));
