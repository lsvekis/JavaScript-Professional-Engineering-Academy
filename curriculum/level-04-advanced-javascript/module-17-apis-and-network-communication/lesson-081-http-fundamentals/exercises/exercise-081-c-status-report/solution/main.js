const paths = ["/products/1", "/products/99", "/weather", "/users"];
async function checkEndpoints(list) {
  const lines = [];
  for (const path of list) {
    const res = await fetch("https://api.example.com" + path);
    lines.push({ text: path + " -> " + res.status + " " + res.statusText, ok: res.ok });
  }
  return lines;
}
const results = await checkEndpoints(paths);
for (const r of results) console.log(r.text);
console.log(results.filter((r) => r.ok).length + " of " + results.length + " succeeded");
