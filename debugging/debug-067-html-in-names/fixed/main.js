const state = { products: ["Desk", "<b>Bold</b> lamp", "<img src=x alt=x>"] };
const list = document.getElementById("products");
function render() {
  list.replaceChildren(...state.products.map((p) => {
    const li = document.createElement("li");
    li.textContent = p;
    return li;
  }));
}
render();
console.log(list.querySelectorAll("b, img").length + " elements from names");
