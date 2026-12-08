const products = ["Desk lamp", "Mug", "Chair", "Floor lamp", "Rug", "Vase", "Clock"];
const state = { q: "", page: 3, size: 3 };
function render() {
  const found = products.filter((p) => p.toLowerCase().includes(state.q.toLowerCase()));
  const shown = found.slice((state.page - 1) * state.size, state.page * state.size);
  document.getElementById("list").replaceChildren(...shown.map((p) => Object.assign(document.createElement("li"), { textContent: p })));
  document.getElementById("status").textContent = shown.length + " shown";
}
const q = document.getElementById("q");
q.addEventListener("input", () => {
  state.q = q.value;
  render();
});
q.value = "lamp";
q.dispatchEvent(new Event("input"));
console.log(document.getElementById("status").textContent);
