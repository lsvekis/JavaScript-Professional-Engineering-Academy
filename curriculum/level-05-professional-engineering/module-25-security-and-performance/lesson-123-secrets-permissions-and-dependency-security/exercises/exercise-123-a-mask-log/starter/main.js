function logRequest(req) {
  console.log(JSON.stringify({ method: req.method, url: req.url, headers: req.headers }));
}
logRequest({ method: "GET", url: "/orders", headers: { authorization: "Bearer demo-token-1234567890", accept: "application/json", cookie: "sid=abc123" } });
