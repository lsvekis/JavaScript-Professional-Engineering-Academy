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
  // TODO (stage 3): a Map of key → { value, at: now() }; get returns undefined (and deletes) when now() - at > ttlMs; a size getter
  return { get: () => undefined, set: () => {}, size: 0 };
}

// The client the dashboard uses: timeouts, retries, caching and a log, in one place.
class ApiClient {
  // TODO (stage 3): private #cache, #log and #options; getJson(path): cache hit → log 'cache'; otherwise withRetry(requestJson) logging each 'retry', then cache and log 'network'; failures log 'error' and rethrow; log getter returns copies
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { sleep, HttpError, requestJson, productStats, withRetry, createCache, ApiClient };
}
