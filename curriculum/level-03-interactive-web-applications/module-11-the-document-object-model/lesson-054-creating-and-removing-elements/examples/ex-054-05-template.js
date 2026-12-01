const tpl = document.querySelector("#card-tpl");
const cards = document.querySelector("#cards");
for (const p of [{ name: "Mug", price: 8 }, { name: "Lamp", price: 30 }]) {
  const card = tpl.content.cloneNode(true);
  card.querySelector("h3").textContent = p.name;
  card.querySelector(".price").textContent = `$${p.price}`;
  cards.append(card);
}
console.log(cards.children.length, cards.querySelector("h3").textContent);
