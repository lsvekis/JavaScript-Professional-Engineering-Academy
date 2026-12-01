const products = ["Tea", "Cake", "Juice"];
const list = document.querySelector("#products");
const items = products.map((name) => {
  const li = document.createElement("li");
  li.textContent = name;
  return li;
});
list.replaceChildren(...items);
console.log([...list.children].map((li) => li.textContent).join(", "));
