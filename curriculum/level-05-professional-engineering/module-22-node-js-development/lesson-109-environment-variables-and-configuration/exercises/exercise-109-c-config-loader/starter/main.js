// loadConfig(schema, env) returns a frozen object or throws Error("Invalid configuration: <problems joined with '; '>")
// schema entries: { type: "string" | "number" | "boolean", required?: true, default?: value }
//  - number: must match /^-?\d+(\.\d+)?$/   - boolean: only "true" or "false"
//  - missing (undefined or "") and not required -> default (or undefined)
const schema = { PORT: { type: "number", default: 3000 }, DEBUG: { type: "boolean", default: false }, DATABASE_URL: { type: "string", required: true } };
const config = loadConfig(schema, { PORT: "8080", DATABASE_URL: "postgres://localhost/app" });
console.log(JSON.stringify(config));
try { loadConfig(schema, { PORT: "eighty", DEBUG: "yes" }); } catch (e) { console.log(e.message); }
