function addLink(parent, url) {
  let parsed;
  try { parsed = new URL(url.trim()); } catch { return; }
  if (parsed.protocol !== "https:") return;
  const a = document.createElement("a");
  a.href = parsed.href; a.textContent = parsed.href;
  parent.append(a);
}
const p = document.querySelector("#profile");
addLink(p, "https://sam.example/");
addLink(p, " JAVASCRIPT:alert(document.cookie)");
console.log("links: " + p.querySelectorAll("a").length);
for (const a of p.querySelectorAll("a")) if (a.protocol === "https:") console.log(a.href);
