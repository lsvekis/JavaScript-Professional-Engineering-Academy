// getJSON(path): fetch "https://api.example.com" + path.
// If res.ok, return the parsed JSON.
// Otherwise throw new Error("HTTP <status>: <error from the body>").
async function getJSON(path) {
  // TODO
}
console.log((await getJSON("/users/2")).name);
try {
  await getJSON("/users/7");
} catch (e) {
  console.log(e.message);
}
