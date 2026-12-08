const state = { products: ["Desk", "<b>Bold</b> lamp", "<img src=x alt=x>"] };
const list = document.getElementById("products");
function render() {
  list.innerHTML = state.products.map((p) => "<li>" + p + "</li>").join("");
}
render();
console.log(list.querySelectorAll("b, img").length + " elements from names");
