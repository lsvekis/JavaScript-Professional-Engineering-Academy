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
  // TODO (stage 1): abort after timeoutMs; fetch API_BASE + path; !res.ok → throw new HttpError(status, body.error or 'HTTP <status>'); an AbortError becomes an Error named 'TimeoutError' with 'Timed out after <ms> ms'
  return null;
}

// Statistics for the products table.
function productStats(products) {
  // TODO (stage 1): { count, inStock (stock > 0), stockValue (sum of price × stock, rounded to cents), byCategory: { category: count } }
  return { count: 0, inStock: 0, stockValue: 0, byCategory: {} };
}

// Runs task, retrying timeouts and server errors with exponential backoff.
async function withRetry(task, { retries = 2, delayMs = 20, onRetry = () => {} } = {}) {
  // TODO (stage 2): loop: return await task(attempt); on error rethrow unless it is a TimeoutError or status >= 500 and attempts remain; call onRetry({ attempt, error: message, waitMs }) and sleep waitMs = delayMs * 2 ** (attempt - 1)
  return task(1);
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
