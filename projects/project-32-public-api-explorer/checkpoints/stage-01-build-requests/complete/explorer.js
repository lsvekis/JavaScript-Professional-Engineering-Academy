// explorer.js · request building and response handling. Pure helpers plus one async function that takes fetchFn.

// The full request URL from a path and a query string.
function buildUrl(path, query) {
  const url = new URL(API_BASE + path);
  for (const [key, value] of new URLSearchParams(query.trim())) {
    if (key.trim() !== "") url.searchParams.set(key.trim(), value);
  }
  return url.href;
}

// A status code explained in words.
function describeStatus(status) {
  if (status === 200) return "200 OK · success";
  const kind = status === 0 ? "network error" : status < 300 ? "success" : status < 400 ? "redirect" : status < 500 ? "client error" : "server error";
  return status + " · " + kind;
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
