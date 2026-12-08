// loadProfile(token): GET https://api.example.com/profile with the header
// Authorization: Bearer <token>. Return "<name> (<plan>)" when ok,
// or "Not signed in (<status>)" otherwise.
// The practice token is "demo-token" (fictional).
async function loadProfile(token) {
  // TODO
}
console.log(await loadProfile("demo-token"));
console.log(await loadProfile("wrong"));
