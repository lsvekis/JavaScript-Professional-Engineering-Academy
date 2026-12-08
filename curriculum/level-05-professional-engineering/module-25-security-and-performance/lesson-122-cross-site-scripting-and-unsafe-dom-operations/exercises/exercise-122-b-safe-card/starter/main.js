// renderCard(profile) returns an <article class="card"> containing:
//   <h3> with the name as text, <p> with the bio as text,
//   an <a> with the website ONLY if it is a valid https: URL (text "Website"), otherwise no link at all.
// Use createElement and textContent only.
const cards = document.querySelector("#cards");
cards.append(renderCard({ name: "Ada <b>L</b>", bio: "Writes <script>code</script>", website: "https://ada.example" }));
cards.append(renderCard({ name: "Eve", bio: "hi", website: "javascript:alert(1)" }));
console.log(cards.querySelectorAll("a").length, cards.querySelectorAll("b, script").length, cards.querySelector("h3").textContent);
