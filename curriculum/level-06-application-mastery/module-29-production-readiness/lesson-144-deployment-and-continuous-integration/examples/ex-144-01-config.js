function loadConfig(env) {
  const errors = [];
  const required = (k) => { if (!env[k]) errors.push(k + " is required"); return env[k]; };
  const config = {
    port: Number(env.PORT ?? 3000),
    databaseUrl: required("DATABASE_URL"),
    apiBase: required("API_BASE_URL"),
    logLevel: env.LOG_LEVEL ?? "info"
  };
  if (!Number.isInteger(config.port) || config.port < 1 || config.port > 65535) errors.push("PORT must be 1-65535");
  if (config.apiBase && !config.apiBase.startsWith("https://")) errors.push("API_BASE_URL must use https");
  if (!["debug", "info", "warn", "error"].includes(config.logLevel)) errors.push("LOG_LEVEL is invalid");
  if (errors.length) throw new Error("Invalid configuration:\n- " + errors.join("\n- "));
  return Object.freeze(config);
}
console.log(loadConfig({ DATABASE_URL: "sqlite:./app.db", API_BASE_URL: "https://api.example.com" }));
try { loadConfig({ PORT: "99999", API_BASE_URL: "http://api.example.com", LOG_LEVEL: "loud" }); }
catch (e) { console.log(e.message); }
