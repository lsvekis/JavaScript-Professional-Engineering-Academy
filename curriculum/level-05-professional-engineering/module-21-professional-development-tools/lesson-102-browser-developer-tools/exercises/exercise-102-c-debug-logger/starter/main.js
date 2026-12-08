// createLogger(namespace, enabled) returns { debug, warn, error }:
//  - debug(...args) prints "[namespace] ..." with console.log, but only when enabled is true
//  - warn(...) uses console.warn and error(...) uses console.error, always, with the same prefix
//  - every call also returns the formatted message (or null when debug is disabled)
const cart = createLogger("cart", false);
const api = createLogger("api", true);
cart.debug("adding item", 3);
api.debug("GET /products", 200);
cart.warn("stock is low");
api.error("timeout after", 5000, "ms");
