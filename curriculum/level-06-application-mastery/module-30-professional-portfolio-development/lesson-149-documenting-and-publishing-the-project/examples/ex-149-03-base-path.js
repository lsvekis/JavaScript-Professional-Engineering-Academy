const base = "/classbook/";
const pageUrl = "https://example.github.io/classbook/";
const assets = ["/app.js", "./style.css", "img/logo.svg", "/classbook/data.json"];
for (const a of assets) {
  const resolved = new URL(a, pageUrl).pathname;
  const ok = resolved.startsWith(base);
  console.log(a.padEnd(22), "->", resolved.padEnd(24), ok ? "ok" : "404 on GitHub Pages");
}
