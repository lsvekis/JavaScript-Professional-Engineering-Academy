function validate(env) {
  const problems = [];
  if (!env.DATABASE_URL) problems.push("DATABASE_URL is required");
  if (env.PORT && !/^\d+$/.test(env.PORT)) problems.push("PORT must be a whole number, got \"" + env.PORT + "\"");
  if (env.NODE_ENV === "production" && env.SESSION_SECRET?.length < 32) problems.push("SESSION_SECRET must be at least 32 characters in production");
  return problems;
}
const process = academy.process({ env: { NODE_ENV: "production", PORT: "80a", SESSION_SECRET: "short" } });
const problems = validate(process.env);
if (problems.length) {
  console.error("Invalid configuration:\n- " + problems.join("\n- "));
  process.exitCode = 1;
}
console.log("exit code", process.exitCode);
