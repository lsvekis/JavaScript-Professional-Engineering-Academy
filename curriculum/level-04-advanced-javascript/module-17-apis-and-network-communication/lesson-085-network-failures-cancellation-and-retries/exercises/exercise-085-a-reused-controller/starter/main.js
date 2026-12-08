const controller = new AbortController();
async function search(term) {
  controller.abort();
  try {
    const res = await fetch("https://api.example.com/products?q=" + term, { signal: controller.signal });
    return term + ": " + (await res.json()).length + " results";
  } catch (e) {
    return term + ": " + e.name;
  }
}
console.log(await search("lamp"));
console.log(await search("mug"));
