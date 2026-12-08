function createLogger(base = {}, { level = "info", out = (line) => console.log(line) } = {}) {
  const order = ["debug", "info", "warn", "error"];
  const SECRET = /pass(word)?|token|secret|card/i;
  const clean = (fields) => Object.fromEntries(Object.entries(fields).map(([k, v]) => [k, SECRET.test(k) ? "[redacted]" : v]));
  const log = (lvl) => (message, fields = {}) => {
    if (order.indexOf(lvl) < order.indexOf(level)) return;
    out(JSON.stringify({ level: lvl, message, ...base, ...clean(fields) }));
  };
  return { debug: log("debug"), info: log("info"), warn: log("warn"), error: log("error"), child: (more) => createLogger({ ...base, ...more }, { level, out }) };
}
const logger = createLogger({ service: "bookings" });
const reqLog = logger.child({ requestId: "req-7f3a" });
reqLog.debug("parsing body");
reqLog.info("login", { user: "ada", password: "hunter2" });
reqLog.error("payment failed", { cardNumber: "4111111111111111", reason: "declined" });
