function ProductCard({ name, price, sale = false }) {
  const card = document.createElement("article");
  card.className = "card";
  const title = document.createElement("h3");
  title.textContent = name;
  const p = document.createElement("p");
  p.textContent = "$" + price + (sale ? " (sale)" : "");
  card.append(title, p);
  return card;
}
const products = [{ name: "Lamp", price: 30 }, { name: "Mug", price: 8, sale: true }];
document.querySelector("#grid").append(...products.map(ProductCard));
console.log(document.querySelectorAll(".card").length, document.querySelector("#grid").textContent);
