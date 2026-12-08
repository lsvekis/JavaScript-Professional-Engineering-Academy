function createLogger(namespace, enabled) {
  const fmt = (args) => "[" + namespace + "] " + args.join(" ");
  return {
    debug(...args) { if (!enabled) return null; const m = fmt(args); console.log(m); return m; },
    warn(...args) { const m = fmt(args); console.warn(m); return m; },
    error(...args) { const m = fmt(args); console.error(m); return m; }
  };
}
const cart = createLogger("cart", false);
const api = createLogger("api", true);
cart.debug("adding item", 3);
api.debug("GET /products", 200);
cart.warn("stock is low");
api.error("timeout after", 5000, "ms");
