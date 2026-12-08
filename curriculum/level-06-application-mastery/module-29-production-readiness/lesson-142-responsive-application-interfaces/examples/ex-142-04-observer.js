function layoutFor(width) { return width >= 400 ? "wide" : "compact"; }
function apply(el, width) {
  const layout = layoutFor(width);
  el.classList.toggle("card--wide", layout === "wide");
  el.classList.toggle("card--compact", layout === "compact");
  return layout;
}
const card = document.getElementById("card");
// In a page you would call apply from a ResizeObserver:
//   new ResizeObserver(([entry]) => apply(card, entry.contentRect.width)).observe(card);
for (const w of [320, 480, 360]) console.log(w, apply(card, w), card.className);
