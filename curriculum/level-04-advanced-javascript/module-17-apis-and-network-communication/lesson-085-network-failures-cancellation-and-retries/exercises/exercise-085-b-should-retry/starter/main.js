// shouldRetry(outcome, method): outcome is { status } for a response
// or { networkError: true } when fetch rejected.
// Retry network errors, 408, 429 and 5xx, but only for GET, PUT and DELETE.
function shouldRetry(outcome, method) {
  // TODO
}
console.log(shouldRetry({ status: 503 }, "GET"), shouldRetry({ status: 404 }, "GET"), shouldRetry({ networkError: true }, "POST"));
