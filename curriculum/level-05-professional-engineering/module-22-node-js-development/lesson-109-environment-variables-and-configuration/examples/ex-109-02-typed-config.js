function loadConfig(env) {
  return Object.freeze({
    port: Number(env.PORT ?? 3000),
    debug: env.DEBUG === "true",
    origins: (env.ALLOWED_ORIGINS ?? "").split(",").map((s) => s.trim()).filter(Boolean),
    mode: env.NODE_ENV ?? "development"
  });
}
const config = loadConfig(academy.process({ env: { PORT: "8080", DEBUG: "false", ALLOWED_ORIGINS: "https://shop.example, https://admin.example" } }).env);
console.log(config.port + 1, config.debug, config.origins.length, config.mode);
console.log(Object.isFrozen(config));
