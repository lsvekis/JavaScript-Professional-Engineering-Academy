function renderCard({ name, bio, website }) {
  const card = document.createElement("article");
  card.className = "card";
  const h3 = document.createElement("h3"); h3.textContent = name;
  const p = document.createElement("p"); p.textContent = bio;
  card.append(h3, p);
  let ok = false;
  try { ok = new URL(website).protocol === "https:"; } catch {}
  if (ok) { const a = document.createElement("a"); a.href = website; a.textContent = "Website"; card.append(a); }
  return card;
}
const cards = document.querySelector("#cards");
cards.append(renderCard({ name: "Ada <b>L</b>", bio: "Writes <script>code</script>", website: "https://ada.example" }));
cards.append(renderCard({ name: "Eve", bio: "hi", website: "javascript:alert(1)" }));
console.log(cards.querySelectorAll("a").length, cards.querySelectorAll("b, script").length, cards.querySelector("h3").textContent);
