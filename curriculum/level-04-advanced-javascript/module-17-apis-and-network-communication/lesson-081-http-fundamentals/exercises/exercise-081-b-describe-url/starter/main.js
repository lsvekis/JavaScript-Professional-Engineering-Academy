// describeRequest(method, address) returns a string like
// "GET /products (2 params: category, sort) on api.example.com"
// Use new URL(address) and its searchParams.
function describeRequest(method, address) {
  // TODO
}
console.log(describeRequest("GET", "https://api.example.com/products?category=home&sort=price"));
console.log(describeRequest("DELETE", "https://api.example.com/todos/3"));
