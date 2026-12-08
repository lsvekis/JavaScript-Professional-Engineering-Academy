// explorer.js · request building and response handling. Pure helpers plus one async function that takes fetchFn.

// The full request URL from a path and a query string.
function buildUrl(path, query) {
  // TODO (stage 1): new URL(API_BASE + path); copy each pair from new URLSearchParams(query.trim()) whose key is not empty; return url.href
  return "";
}

// A status code explained in words.
function describeStatus(status) {
  // TODO (stage 1): 200 → '200 OK · success'; other 2xx '<code> · success', 3xx 'redirect', 4xx 'client error', 5xx 'server error', 0 'network error'
  return "";
}

// Sends a GET request and returns what came back. Never throws.
async function sendRequest(url, fetchFn = apiFetch) {
  // TODO (stage 2): await fetchFn(url); read the text; parse JSON when the content-type says json; return { status, ok, total, body } (total = X-Total-Count or null). A thrown error returns { status: 0, ok: false, total: null, body: message }
  return { status: 0, ok: false, total: null, body: "Not written yet." };
}

// Describes the shape of a response body.
function bodyShape(body) {
  // TODO (stage 3): arrays → 'Array of n items' ('1 item'), objects → 'Object with n keys', strings → 'Text (n characters)'
  return "";
}

// Adds a request to the history: newest first, no duplicate URLs, at most max entries.
function addToHistory(history, entry, max = 5) {
  // TODO (stage 3): a new array: the entry first, then the old entries with a different url, at most max
  return history;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { buildUrl, describeStatus, sendRequest, bodyShape, addToHistory };
}
