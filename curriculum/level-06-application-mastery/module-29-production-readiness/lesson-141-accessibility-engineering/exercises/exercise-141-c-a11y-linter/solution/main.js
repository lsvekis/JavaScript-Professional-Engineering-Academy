function lint(root) {
  const out = [];
  root.querySelectorAll("img").forEach((img) => { if (!img.hasAttribute("alt")) out.push("img-alt: <img> missing alt"); });
  root.querySelectorAll("input").forEach((input) => {
    const label = input.id && root.querySelector('label[for="' + input.id + '"]');
    if (!label && !input.hasAttribute("aria-label") && !input.hasAttribute("aria-labelledby")) out.push("label: #" + input.id);
  });
  root.querySelectorAll("button").forEach((b, i) => { if (!b.textContent.trim() && !b.getAttribute("aria-label")) out.push("button-name: button " + (i + 1)); });
  root.querySelectorAll("a").forEach((a) => { const t = a.textContent.trim(); if (["click here", "here", "more"].includes(t.toLowerCase())) out.push("link-text: " + t); });
  let prev = null;
  root.querySelectorAll("h1,h2,h3,h4,h5,h6").forEach((h) => { const n = Number(h.tagName[1]); if (prev !== null && n > prev + 1) out.push("heading-order: h" + prev + " -> h" + n); prev = n; });
  root.querySelectorAll("[tabindex]").forEach((el) => { const n = Number(el.getAttribute("tabindex")); if (n > 0) out.push("tabindex: " + el.tagName.toLowerCase() + " tabindex=" + n); });
  return out;
}
for (const p of lint(document)) console.log(p);
