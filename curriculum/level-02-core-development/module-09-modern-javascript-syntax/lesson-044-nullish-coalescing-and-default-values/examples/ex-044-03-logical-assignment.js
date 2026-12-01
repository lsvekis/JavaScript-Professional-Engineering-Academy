const config = { retries: 0, timeout: null };
config.retries ??= 3;
config.timeout ??= 5000;
config.label ||= "default";
console.log(config);
