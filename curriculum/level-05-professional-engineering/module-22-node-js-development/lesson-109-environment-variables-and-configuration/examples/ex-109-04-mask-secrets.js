const config = { PORT: "8080", DATABASE_URL: "postgres://app:hunter2@db/shop", API_KEY: "demo-key-1234567890", LOG_LEVEL: "info" };
const secretName = /KEY|SECRET|TOKEN|PASSWORD/i;
function mask(name, value) {
  if (secretName.test(name)) return value.slice(0, 4) + "…(" + value.length + " chars)";
  return value.replace(/\/\/([^:]+):[^@]+@/, "//$1:****@");
}
for (const [k, v] of Object.entries(config)) console.log(k.padEnd(12), mask(k, v));
