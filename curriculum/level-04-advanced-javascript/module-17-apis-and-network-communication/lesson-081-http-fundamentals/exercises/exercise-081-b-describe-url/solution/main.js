function describeRequest(method, address) {
  const url = new URL(address);
  const names = [...url.searchParams.keys()];
  const params = names.length ? "(" + names.length + " params: " + names.join(", ") + ")" : "(0 params)";
  return method + " " + url.pathname + " " + params + " on " + url.host;
}
console.log(describeRequest("GET", "https://api.example.com/products?category=home&sort=price"));
console.log(describeRequest("DELETE", "https://api.example.com/todos/3"));
