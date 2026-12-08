const res = await fetch("https://api.example.com/products/42");
console.log("rejected?", false, "| ok:", res.ok, "| status:", res.status);
const body = await res.json();
console.log("server says:", body.error);
