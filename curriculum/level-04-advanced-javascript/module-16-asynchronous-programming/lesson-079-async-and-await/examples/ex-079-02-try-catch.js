async function getJSON(path) {
  const res = await fetch("https://api.example.com" + path);
  if (!res.ok) throw new Error("HTTP " + res.status + " for " + path);
  return res.json();
}
async function show(path) {
  try {
    const product = await getJSON(path);
    console.log("product:", product.name);
  } catch (error) {
    console.log("could not load:", error.message);
  } finally {
    console.log("done with " + path);
  }
}
await show("/products/2");
await show("/products/99");
