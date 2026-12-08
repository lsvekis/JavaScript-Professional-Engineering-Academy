let current = null;
async function search(term) {
  current?.abort();
  current = new AbortController();
  try {
    const res = await fetch("https://api.example.com/products?q=" + term, { signal: current.signal });
    return term + ": " + (await res.json()).length + " results";
  } catch (e) {
    return term + ": " + e.name;
  }
}
console.log(await search("lamp"));
console.log(await search("mug"));
