// checkEndpoints(paths): request each path on https://api.example.com (in order)
// and return lines like "/products/1 -> 200 OK".
// Then print the lines and a final "2 of 4 succeeded".
const paths = ["/products/1", "/products/99", "/weather", "/users"];
