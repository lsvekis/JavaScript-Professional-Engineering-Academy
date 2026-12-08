const SENSITIVE = ["authorization", "cookie", "set-cookie", "x-api-key"];
function logRequest(req) {
  const headers = Object.fromEntries(Object.entries(req.headers).map(([k, v]) => [k, SENSITIVE.includes(k.toLowerCase()) ? "[redacted]" : v]));
  console.log(JSON.stringify({ method: req.method, url: req.url, headers }));
}
logRequest({ method: "GET", url: "/orders", headers: { authorization: "Bearer demo-token-1234567890", accept: "application/json", cookie: "sid=abc123" } });
