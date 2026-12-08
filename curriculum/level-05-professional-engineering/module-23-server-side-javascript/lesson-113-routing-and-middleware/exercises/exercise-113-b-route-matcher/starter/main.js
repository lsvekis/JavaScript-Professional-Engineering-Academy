// matchRoute(pattern, path) returns an object of params, or null when it does not match.
//   :name matches one segment (no /), decoded with decodeURIComponent
//   a final * matches the rest of the path and is stored as params["*"]
//   a trailing slash on the path is ignored ("/a/" matches "/a")
console.log(JSON.stringify(matchRoute("/products/:id", "/products/42")));
console.log(JSON.stringify(matchRoute("/files/*", "/files/docs/2026/report.pdf")));
console.log(JSON.stringify(matchRoute("/products/:id", "/products/42/reviews")));
