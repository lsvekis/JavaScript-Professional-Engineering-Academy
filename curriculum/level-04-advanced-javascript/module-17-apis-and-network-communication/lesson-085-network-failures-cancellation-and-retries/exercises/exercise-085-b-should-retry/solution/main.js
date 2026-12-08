function shouldRetry(outcome, method) {
  const idempotent = ["GET", "PUT", "DELETE"].includes(method.toUpperCase());
  const temporary = outcome.networkError === true || [408, 429].includes(outcome.status) || outcome.status >= 500;
  return idempotent && temporary;
}
console.log(shouldRetry({ status: 503 }, "GET"), shouldRetry({ status: 404 }, "GET"), shouldRetry({ networkError: true }, "POST"));
