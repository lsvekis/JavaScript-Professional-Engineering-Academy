async function readJSON(path) {
  const res = await fetch("https://api.example.com" + path);
  const text = await res.text();
  try {
    return { ok: true, data: JSON.parse(text) };
  } catch (e) {
    return { ok: false, problem: e.name + " in response from " + path, preview: text.slice(0, 18) };
  }
}
console.log(await readJSON("/products/4"));
console.log(await readJSON("/broken-json"));
console.log((await readJSON("/text")).problem);
