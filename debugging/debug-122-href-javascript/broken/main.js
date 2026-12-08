function addLink(parent, url) {
  if (url.startsWith("javascript:")) return;
  const a = document.createElement("a");
  a.href = url; a.textContent = url;
  parent.append(a);
}
const p = document.querySelector("#profile");
addLink(p, "https://sam.example/");
addLink(p, " JAVASCRIPT:alert(document.cookie)");
console.log("links: " + p.querySelectorAll("a").length);
for (const a of p.querySelectorAll("a")) if (a.protocol === "https:") console.log(a.href);
