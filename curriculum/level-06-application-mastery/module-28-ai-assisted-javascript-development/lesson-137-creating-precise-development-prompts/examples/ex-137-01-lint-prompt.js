const parts = {
  goal: /\b(write|create|fix|refactor|explain|review)\b/i,
  context: /\b(context|input|data|uses|existing)\b/i,
  constraints: /\b(no |must|only|without|constraint)/i,
  examples: /->|=>|\bexample/i,
  format: /\b(output|return|format|json|table)\b/i
};
function checkPrompt(p) { return Object.keys(parts).filter((k) => !parts[k].test(p)); }
console.log("vague missing:", checkPrompt("make a validator for users"));
console.log("precise missing:", checkPrompt("Write validateUser(u). Context: input from a sign-up form. Constraints: no libraries. Example: {} -> [\"name is required\"]. Output: only the function."));
