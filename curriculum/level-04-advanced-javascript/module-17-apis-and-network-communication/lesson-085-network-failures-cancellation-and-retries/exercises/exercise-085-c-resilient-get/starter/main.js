// resilientGet(path, { retries, timeout }):
// - fetch "https://api.example.com" + path with a timeout (abort after `timeout` ms)
// - retry 503 responses and network errors up to `retries` extra times, waiting 10 ms between tries
// - return the parsed JSON on success
// - throw Error("Gave up after N attempts") when retries run out,
//   or Error("HTTP <status>") for other failed statuses.
// Print: resilientGet("/flaky?key=x&fails=1", { retries: 2, timeout: 200 }) -> attempt number
//        resilientGet("/flaky?key=y&fails=5", { retries: 2, timeout: 200 }) -> error message
//        resilientGet("/products/77", { retries: 2, timeout: 200 }) -> error message
