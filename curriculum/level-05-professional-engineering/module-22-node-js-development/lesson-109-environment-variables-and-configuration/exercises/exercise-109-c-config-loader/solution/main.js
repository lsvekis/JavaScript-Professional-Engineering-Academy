function loadConfig(schema, env) {
  const out = {}, problems = [];
  for (const [name, rule] of Object.entries(schema)) {
    const raw = env[name];
    if (raw === undefined || raw === "") {
      if (rule.required) problems.push(name + " is required");
      else out[name] = rule.default;
      continue;
    }
    if (rule.type === "number") {
      if (!/^-?\d+(\.\d+)?$/.test(raw)) problems.push(name + " must be a number"); else out[name] = Number(raw);
    } else if (rule.type === "boolean") {
      if (raw !== "true" && raw !== "false") problems.push(name + " must be true or false"); else out[name] = raw === "true";
    } else out[name] = raw;
  }
  if (problems.length) throw new Error("Invalid configuration: " + problems.join("; "));
  return Object.freeze(out);
}
const schema = { PORT: { type: "number", default: 3000 }, DEBUG: { type: "boolean", default: false }, DATABASE_URL: { type: "string", required: true } };
const config = loadConfig(schema, { PORT: "8080", DATABASE_URL: "postgres://localhost/app" });
console.log(JSON.stringify(config));
try { loadConfig(schema, { PORT: "eighty", DEBUG: "yes" }); } catch (e) { console.log(e.message); }
