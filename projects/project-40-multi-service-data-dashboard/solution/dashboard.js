// dashboard.js · a resilient API client. Requests with timeouts and typed errors, retries with backoff, a cache with a time limit, and an ApiClient class that combines them and logs every decision.

// An error that remembers the HTTP status, so callers can decide what to do.
class HttpError extends Error {
  constructor(status, message) {
    super(message);
    this.name = "HttpError";
    this.status = status;
  }
}
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

// GET JSON from the practice API with a time limit.
async function requestJson(path, { fetchFn = apiFetch, timeoutMs = 2000 } = {}) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  try {
    const res = await fetchFn(API_BASE + path, { signal: controller.signal });
    const body = await res.json().catch(() => null);
    if (!res.ok) throw new HttpError(res.status, (body && body.error) || "HTTP " + res.status);
    return body;
  } catch (e) {
    if (e.name === "AbortError") {
      const t = new Error("Timed out after " + timeoutMs + " ms");
      t.name = "TimeoutError";
      throw t;
    }
    throw e;
  } finally {
    clearTimeout(timer);
  }
}

// Statistics for the products table.
function productStats(products) {
  const byCategory = {};
  for (const p of products) byCategory[p.category] = (byCategory[p.category] || 0) + 1;
  const value = products.reduce((sum, p) => sum + p.price * p.stock, 0);
  return { count: products.length, inStock: products.filter((p) => p.stock > 0).length, stockValue: Math.round(value * 100) / 100, byCategory };
}

// Runs task, retrying timeouts and server errors with exponential backoff.
async function withRetry(task, { retries = 2, delayMs = 20, onRetry = () => {} } = {}) {
  for (let attempt = 1; ; attempt++) {
    try {
      return await task(attempt);
    } catch (e) {
      const retryable = e.name === "TimeoutError" || e.status >= 500;
      if (!retryable || attempt > retries) throw e;
      const waitMs = delayMs * 2 ** (attempt - 1);
      onRetry({ attempt, error: e.message, waitMs });
      await sleep(waitMs);
    }
  }
}

// A cache whose entries expire after ttlMs. now() is passed in so tests control time.
function createCache(ttlMs, now = () => Date.now()) {
  const entries = new Map();
  return {
    get(key) {
      const e = entries.get(key);
      if (!e) return undefined;
      if (now() - e.at > ttlMs) {
        entries.delete(key);
        return undefined;
      }
      return e.value;
    },
    set(key, value) {
      entries.set(key, { value, at: now() });
    },
    get size() {
      return entries.size;
    },
  };
}

// The client the dashboard uses: timeouts, retries, caching and a log, in one place.
class ApiClient {
  #cache;
  #log = [];
  #options;
  constructor({ fetchFn = apiFetch, ttlMs = 30000, now = () => Date.now(), retries = 2, delayMs = 20, timeoutMs = 2000 } = {}) {
    this.#cache = createCache(ttlMs, now);
    this.#options = { fetchFn, retries, delayMs, timeoutMs };
  }
  async getJson(path) {
    const cached = this.#cache.get(path);
    if (cached !== undefined) {
      this.#log.push({ path, source: "cache" });
      return cached;
    }
    const { fetchFn, retries, delayMs, timeoutMs } = this.#options;
    try {
      const data = await withRetry(() => requestJson(path, { fetchFn, timeoutMs }), {
        retries,
        delayMs,
        onRetry: (r) => this.#log.push({ path, source: "retry", detail: r.error }),
      });
      this.#cache.set(path, data);
      this.#log.push({ path, source: "network" });
      return data;
    } catch (e) {
      this.#log.push({ path, source: "error", detail: e.message });
      throw e;
    }
  }
  get log() {
    return this.#log.map((e) => ({ ...e }));
  }
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { sleep, HttpError, requestJson, productStats, withRetry, createCache, ApiClient };
}
